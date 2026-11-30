import { getCollection, render } from "astro:content";
import { experimental_AstroContainer as AstroContainer } from "astro/container";
import { loadRenderers } from "astro:container";
import { getContainerRenderer as getMDXRenderer } from "@astrojs/mdx";
import { siteConfig } from "@/config/site";
import { postHref, visiblePosts } from "@/lib/posts";

const escapeXml = (value: string) =>
  value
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
        const author = post.data.author ?? siteConfig.name;
        const url = escapeXml(new URL(postHref(post), siteConfig.siteUrl).toString());

        // Normalisation de post.data.category (chaîne unique, tableau ou vide)
        const rawCategories = post.data.category
          ? Array.isArray(post.data.category)
            ? post.data.category
            : [post.data.category]
          : [];

        const categoriesXml = rawCategories
          .map((cat) => `\n  <category>${escapeXml(String(cat))}</category>`)
          .join("");

        return `<item>
  <title>${escapeXml(title)}</title>
  <link>${url}</link>
  <guid>${url}</guid>
  <pubDate>${post.data.date.toUTCString()}</pubDate>
  <dc:date>${post.data.date.toISOString()}</dc:date>
  <dc:creator>${escapeXml(author)}</dc:creator>${categoriesXml}
  <description>${escapeXml(excerpt)}</description>
  <content:encoded><![CDATA[${cleanHtml}]]></content:encoded>
</item>`;
      })
    )
  ).join("\n");

  const xml = `<?xml version="1.0" encoding="UTF-8"?>
<rss version="2.0"
  xmlns:dc="http://purl.org"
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
