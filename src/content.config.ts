import { defineCollection } from "astro:content";
import { glob } from "astro/loaders";
import { z } from "astro/zod";
import { categories } from "@/config/categories";

// Convertit les chaînes vides ("") ou null générés par Sveltia CMS en undefined
const blankAsUndefined = <S extends z.ZodType>(rule: S) =>
  z.preprocess((v) => (v === "" || v === null ? undefined : v), rule.optional());

const posts = defineCollection({
  loader: glob({
    pattern: "**/index.{md,mdx}",
    base: "./src/content/posts",
    generateId: ({ entry }) => entry.replace(/\/index\.(md|mdx)$/, ""),
  }),
  schema: ({ image }) =>
    z.object({
      title: z.string(),
      excerpt: z.string(),
      category: z.enum(categories),
      date: z.coerce.date(),
      updatedDate: blankAsUndefined(z.coerce.date()),
      author: z.object({
        name: z.string(),
        role: z.string(),
      }),
      cover: z
        .object({
          src: image(),
          alt: z.string(),
          creditName: blankAsUndefined(z.string()),
          creditUrl: blankAsUndefined(z.url()),
        })
        .nullable()
        .optional()
        .transform((c) => (c && c.src ? c : undefined)),
      featured: z.boolean().default(false),
      draft: z.boolean().default(false),
    }),
});

export const collections = { posts };
