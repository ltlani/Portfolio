// Illustration colours are not UI roles (Design.how token-mapping's graphic
// category). Scope this exception to explicitly reviewed illustration files
// AND literal SVG paint attributes. Surrounding UI styles remain checked.
export function graphicPaintRanges(source, file, files = []) {
  if (!files.includes(file.replaceAll('\\', '/'))) return [];
  const ranges = [];
  for (const svg of source.matchAll(/<svg\b[\s\S]*?<\/svg>/g)) {
    for (const attr of svg[0].matchAll(/\b(?:fill|stroke|stopColor|stop-color|floodColor|flood-color)\s*=\s*(["'])(.*?)\1/g)) {
      const start = svg.index + attr.index;
      ranges.push([start, start + attr[0].length]);
    }
  }
  return ranges;
}

export const isGraphicPaint = (position, ranges) => ranges.some(([start, end]) => position >= start && position < end);
