---
title: "cha-css(7)"
name: "cha-css"
section: "7"
letter: "c"
url: "/docs/linux/man/7-cha-css/"
description: "cha-css"
---

<h2>CSS in Chawan</h2>
<p>This document describes CSS features supported by Chawan, as well as its proprietary extensions and deviations from standards.</p>
<p>If you discover a deviation that is not covered by this document, please open a ticket at <a href="https://todo.sr.ht/~bptato/chawan">https://todo.sr.ht/~bptato/chawan</a>.</p> <h3>Standard properties</h3>
<p>A list of supported standard properties, with notes on unimplemented values:</p>
<ul> <li>background-color (see color)</li> <li>background-image (displays placeholders only)</li> <li>border-collapse</li> <li>border-*-style, border-*-color, border-*-width (but see borders)</li> <li>border-spacing</li> <li>bottom</li> <li>box-sizing</li> <li>caption-side</li> <li>clear</li> <li>color (hex values and functions rgb, rgba, hsl, hsla)</li> <li>content (string, (no-)open/close-quote, counter())</li> <li>counter-increment</li> <li>counter-reset</li> <li>counter-set</li> <li>display (block, inline-block, list-item, table, inline-table, table-*, flex, inline-flex, flow-root)</li> <li>flex-basis (but content not supported)</li> <li>flex-direction</li> <li>flex-grow</li> <li>flex-shrink</li> <li>flex-wrap</li> <li>float</li> <li>font-size (ignored; only for JS compatibility)</li> <li>font-style (oblique interpreted as italic)</li> <li>font-weight (numeric properties &gt; 500 interpreted as bold, others as regular)</li> <li>height</li> <li>left</li> <li>list-style-position</li> <li>list-style-type (but no custom list styles)</li> <li>margin-bottom</li> <li>margin-left</li> <li>margin-right</li> <li>margin-top</li> <li>max-height</li> <li>max-width</li> <li>min-height</li> <li>min-width</li> <li>opacity (hacky; only works with opacity: 0)</li> <li>overflow-x (see below on scrollbars)</li> <li>overflow-y (see below on scrollbars)</li> <li>padding-bottom</li> <li>padding-left</li> <li>padding-right</li> <li>padding-top</li> <li>position (see below for sticky and fixed)</li> <li>quotes</li> <li>right</li> <li>text-align</li> <li>text-decoration (none, underline, overline, line-through)</li> <li>text-transform</li> <li>top</li> <li>vertical-align</li> <li>visibility</li> <li>white-space</li> <li>width</li> <li>word-break</li> <li>z-index</li>
</ul>
<p>Shorthands:</p>
<ul> <li>all</li> <li>margin</li> <li>padding</li> <li>border, border-style, border-color, border-width (but see borders)</li> <li>background (only color and url; other components are skipped)</li> <li>list-style (list-style-image is skipped)</li> <li>flex</li> <li>flex-flow</li> <li>overflow</li>
</ul>
<p>Variables (the var() function) are fully supported.</p>
<p>Values of &lt;length&gt; or &lt;color&gt; types fully support calc() expressions.</p> <h3>Selectors</h3>
<p>All selector types from CSS 2.1 are supported, except for namespaces.</p>
<p>Following standard pseudo-classes are supported: :first-child, :last-child, :only-child, :hover, :root, :nth-child(), :nth-last-child(), :checked, :focus, :is(), :not(), :where(), :lang(), :link, :target, :disabled.</p>
<p>:visited is parsed, but for now it is not matched.</p>
<p>:defined, :host, and :host() are matched for compatibility; however, custom elements and shadow DOM are not supported yet.</p>
<p>The standard pseudo-elements ::before, ::after, and ::marker are supported. ::backdrop is parsed for compatibility, but is not supported yet.</p> <h3>At-rules</h3>
<p>Following rules starting with an @ sign are supported.</p> <h3>@media</h3>
<p>The grid, hover, prefers-color-scheme, scripting, width, and height media features are fully supported.</p>
<p>The color, color-index, and monochrome features are supported, but only consider the number of supported text colors (which can differ from the number of colors in Sixel/Kitty images).</p> <h3>@import</h3>
<p>Importing to layers is supported.</p>
<p>@import combined with media queries is not yet supported.</p> <h3>@layer</h3>
<p>@layer is fully supported. (I think.)</p> <h3>Proprietary extensions</h3>
<ul> <li>text-align accepts the values -cha-center, -cha-left, and -cha-right to support the HTML &lt;center&gt;, &lt;div align=left&gt; and &lt;div align=right&gt; elements. (Analogous to -moz-center etc.)</li> <li>Properties with a &lt;color&gt; value accept the function -cha-ansi(), mapping to terminal-specific (“ANSI”) colors. The function takes one of</li>
</ul> <ul> <li>An 8-bit integer, indicating a color value as set by XTerm’s indexed color feature.</li> <li>One of the strings “black”, “red”, “green”, “yellow”, “blue”, “magenta”, “cyan”, “white” for an ANSI color, possibly prefixed by the string “bright-” to indicate an aixterm 16-color value.</li>
</ul> <ul> <li>text-decoration accepts the keyword -cha-reverse, which sets the <i>reverse video</i> parameter on the text. (This is used by the UA style sheet to highlight text in &lt;code&gt; tags.)</li> <li>text-transform accepts the keyword -cha-half-width, which has the opposite effect as full-width.</li>
</ul> <p>This can be used in user style sheets to compress distracting ruby text: rt{text-transform: -cha-half-width}. Characters without half-width counterparts are left intact, except hiragana is treated as katakana.</p> <ul> <li>The -cha-colspan and -cha-rowspan properties have the same effect as the colspan and rowspan attributes on tables.</li> <li>The :-cha-first-node and :-cha-last-node pseudo-classes apply to elements that have no preceding/subsequent sibling node that is either an element node or a text node with non-whitespace contents. (Modeled after :-moz-first-node and :-moz-last-node.)</li> <li>If buffer.mark-links is set, the ::-cha-link-marker pseudo-element will be generated on all anchor elements.</li> <li>In hints mode (by default, the f key) the markers are implemented by generating ::-cha-link-hint on all applicable elements. So you can change the marker background in your user-style ([buffer] section in config.toml):</li>
</ul> <dl> 
 
<dd> <pre><b><i>::-cha-link-hint</i></b> { <b>background</b>: gainsboro }
    </pre> </dd>
</dl> <dl> 
<dt>•</dt> 
<dd>The -cha-content-type media feature can be used to filter documents for their content type. For example, you can add</dd>
<dd> <pre><b>@media</b> (-cha-content-type: &quot;text/markdown&quot;) { body { <b>width</b>: 80ch } }
    </pre> </dd></dl>
<p>to your user-style to set the body width of all markdown documents to 80 characters. (The string is matched case-insensitively.)</p> <h3>Rendering quirks</h3>
<p>These are willful violations of the standard, usually made to better fit the display model inherent to projecting the web to a cell-based screen.</p> <h3>User agent style sheet</h3>
<p>The user agent style sheet is a combination of the styles suggested by the HTML standard and a CSS port of w3m’s rendering. In general, faithfulness to w3m is preferred over the standard’s suggestions, unless w3m’s rendering breaks on existing websites.</p>
<p>Link colors differ depending on the terminal’s color scheme.</p> <h3>Sizing and positioning</h3>
<p>Layout is performed on a finite canvas of coordinates represented by a 32-bit fixed-point number with 6 bits of precision. After layout, these positions are divided by the cell width and/or height, with the fractional part truncated. (This is subject to change.)</p>
<p>In case of Kitty images, the fractional part is preserved, and is used as an in-cell offset.</p>
<p>The lengths 1em and 1ch compute to the cell height and cell width respectively.</p>
<p>In outer inline boxes (inline-block, inline-flex) and list-item boxes, margins and padding that are smaller than one cell (on the respective axis) are ignored. This does not apply to blockified inline boxes.</p>
<p>When calculating clip boxes (overflow: hidden or clip), the clip box’s offset is floored, and its size is ceiled to the nearest cell’s boundaries. This means that “width: 1px; overflow: hidden” will still display the first character of a text box.</p> <h3>Scroll bars</h3>
<p>Chawan does not have scroll bars, as they would complicate on-page navigation and would not work in dump mode. Instead, the “overflow-x/y” properties are handled as follows.</p>
<dl> 
<dt>1.</dt> 
<dd>If overflow is auto or scroll, and the intrinsic minimum size of the box is greater than its specified size, then the former overrides the latter.</dd> 
<dt>2.</dt> 
<dd>Content that spills out of a scroll container on the X axis is displayed, while content that spills out of a scroll container on the Y axis is clipped.</dd>
</dl> <h3>position: fixed, position: sticky</h3>
<p>To keep the document model static, these do not change their position based on the viewport’s scroll status. Instead:</p>
<ul> <li>position: sticky is treated as position: static, except it also behaves as an absolute position container.</li> <li>position: fixed is placed at the bottom of the document.</li>
</ul>
<p>Right now, position: fixed is always positioned at the bottom of the root element’s margin box. This breaks on pages that overflow it (e.g. by setting height: 100% on the root element), so it will be moved to the bottom of its overflow box in the future.</p> <h3>Color correction</h3>
<p>Some authors only specify one of the foreground or the background color, assuming a black-on-white canvas. The display.minimum-contrast option adjusts the foreground color so that text remains readable even if the terminal background does not match this expectation. (The exact algorithm is unspecified and subject to change.)</p>
<p>To avoid breaking spoiler mechanisms that rely on “black on black” text, color correction is not invoked on cells that have an RGB color (typically specified by the author.)</p> <h3>Borders</h3>
<p>CSS borders are difficult to accurately display on a cell-based display. So while the functionality exists, it has some limitations:</p>
<ul> <li>On tables, borders are always collapsed, even when border-collapse is set to separate.</li> <li>With border-collapse: separate, the spacing between cells is the largest of border-spacing times two and the cell width.</li> <li>border-*-width is interpreted as a binary value: a width of 0 results in no border, while any other width results in a border of a single type. If the width is smaller than one cell (in the respective direction), the rest is subtracted from the margin (if there is any margin).</li> <li>box-sizing: border-box actually sets the padding box size, so that borders rounded up to the cell size do not accidentally take all space from the actual content. (That in turn would cause problems if a child box set overflow: hidden, etc.)</li>
</ul> <h3>See also</h3>
<p><b>cha</b>(1)</p>
