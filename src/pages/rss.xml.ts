import { getCollection, render } from "astro:content";
import { experimental_AstroContainer as AstroContainer } from "astro/container";
import { loadRenderers } from "astro:container";
import { getContainerRenderer as getMDXRenderer } from "@astrojs/mdx/container-renderer";
import { siteConfig } from "@/config/site";
import { postHref, visiblePosts } from "@/lib/posts";

const escapeXml = (value: unknown): string =>
  String(value ?? "")
    .replace(/&/g, "&amp;")
    .replace(/</g, "&lt;")
    .replace(/>/g, "&gt;")
    .replace(/"/g, "&quot;")
    .replace(/'/g, "&apos;");

function makeUrlsAbsolute(html: string, siteUrl: string) {
  const base = siteUrl.replace(/\/$/, "");
  return html.replace(
    /(href|src)=["'](\/[^"']*)["']/g,
    (_, attr, path) => `${attr}="${base}${path}"`
  );
}

export async function GET() {
  const container = await AstroContainer.create({
    renderers: await loadRenderers([getMDXRenderer()]),
  });

  const posts = visiblePosts(await getCollection("posts")).slice(0, 20);
  const feedUrl = escapeXml(new URL("/rss.xml", siteConfig.siteUrl).toString());

  const items = (
    await Promise.all(
      posts.map(async (post) => {
        const { Content, remarkPluginFrontmatter } = await render(post);
        const rawHtml = await container.renderToString(Content);

        const cleanHtml = makeUrlsAbsolute(rawHtml, siteConfig.siteUrl).replace(
          /\]\]>/g,
          "]]]]><![CDATA[>"
        );

        const title = remarkPluginFrontmatter?.title ?? post.data.title;
        const excerpt = remarkPluginFrontmatter?.excerpt ?? post.data.excerpt;
        const author = post.data.author?.name ?? siteConfig.name;
        const updatedXml = post.data.updatedDate
          ? `\n  <dcterms:modified>${post.data.updatedDate.toISOString()}</dcterms:modified>`
          : "";
        const categoryXml = post.data.category
          ? `\n  <category>${escapeXml(post.data.category)}</category>`
          : "";
        const url = escapeXml(new URL(postHref(post), siteConfig.siteUrl).toString());

        return `<item>
  <title>${escapeXml(title)}</title>
  <link>${url}</link>
  <guid>${url}</guid>
  <pubDate>${post.data.date.toUTCString()}</pubDate>
  <dc:date>${post.data.date.toISOString()}</dc:date>${updatedXml}
  <dc:creator>${escapeXml(author)}</dc:creator>${categoryXml}
  <description>${escapeXml(excerpt)}</description>
  <content:encoded><![CDATA[${cleanHtml}]]></content:encoded>
</item>`;
      })
    )
  ).join("\n");

  const xml = `<?xml version="1.0" encoding="UTF-8"?>
<rss version="2.0"
  xmlns:dc="http://purl.org"
  xmlns:dcterms="http://purl.org"
  xmlns:atom="http://w3.org"
  xmlns:content="http://purl.org">
<channel>
  <title>${escapeXml(siteConfig.name)}</title>
  <link>${escapeXml(siteConfig.siteUrl)}</link>
  <description>${escapeXml(siteConfig.description)}</description>
  <language>${escapeXml(siteConfig.language)}</language>
  <atom:link href="${feedUrl}" rel="self" type="application/rss+xml" />
${items}
</channel>
</rss>`;

  return new Response(xml, {
    headers: {
      "Content-Type": "application/rss+xml; charset=utf-8",
    },
  });
}
