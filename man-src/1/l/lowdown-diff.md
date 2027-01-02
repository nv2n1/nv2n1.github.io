---
title: "lowdown-diff(1)"
name: "lowdown-diff"
section: "1"
letter: "l"
url: "/docs/linux/man/1-lowdown-diff/"
description: "lowdown-diff – view differences in markdown files"
---

<p><code>lowdown-diff</code> – view differences in markdown files</p> <h2>SYNOPSIS</h2>
<table> <tr> <td><code>lowdown-diff</code></td> <td>[input_options] [output_options] [<code>-s</code>] [<code>-M</code> <var>metadata</var>] [<code>-m</code> <var>metadata</var>] [<code>-o</code> <var>file</var>] [<code>-t</code> <var>mode</var>] <var>oldfile</var> [<var>newfile</var>]</td> </tr>
</table><h2>DESCRIPTION</h2>
<p>Shows differences between lowdown(5) documents as formatted output. Results are written to standard output.</p>
<p>The short arguments are as follows:</p>
<dl> 
<dt><code>-s</code></dt> 
<dd>Produce a standalone document (e.g., a valid HTML document including document type, head, etc.) around the formatted content. See Standalone documents for details.</dd> 
<dt><code>-M</code> <var>metadata</var></dt> 
<dd>Provide a single metadata key-value pair. This may be in the normal syntax or as pairs separated by an equal sign, depending upon which character (a colon or equal sign) comes first. Exits with an error if given neither. This overrides <code>-m</code> and what's parsed from the document. See Metadata.</dd> 
<dt><code>-m</code> <var>metadata</var></dt> 
<dd>Like <code>-M</code>, but overridden by what's parsed the document, then <code>-M</code>.</dd> 
<dt><code>-o</code> <var>file</var></dt> 
<dd>Send output to <var>file</var> unless it's “-”, in which case fall back to the default of standard output.</dd> 
<dt><code>-t</code> <var>mode</var>, <code>-T</code> <var>mode</var></dt> 
<dd>The output mode. This may be <var>html</var> for HTML5 output, <var>latex</var> for LaTeX, <var>gemini</var> for the Gemini “gemtext” format, <var>ms</var> for roff output using the <code>-mspdf</code> package and needing table support, <var>term</var> for ANSI-compatible UTF-8 terminal output, <var>man</var> for roff output using the <code>-man</code> package, <var>mdoc</var> for roff output using the <code>-mdoc</code> package, <var>tree</var>, to show the parse tree of the input document, and <var>null</var> to parse the document but do no rendering. See Output media. The <code>-T</code> <var>mode</var> form is retained for backward compatibility.</dd> 
<dt><var>oldfile</var>, <var>newfile</var></dt> 
<dd>Markdown documents used for comparison. If <var>newfile</var> is not given or “-”, it is read from standard input.</dd>
</dl>
<p>The following are long options for input parsing. These affect the parse tree passed to all outputs.</p>
<dl> 
<dt><code>--parse-hilite</code></dt> 
<dd>Enable highlight span support. This are disabled by default because it may be erroneously interpreted as section headers.</dd> 
<dt><code>--parse-math</code></dt> 
<dd>Recognise mathematics equations.</dd> 
<dt><code>--parse-maxdepth=depth</code></dt> 
<dd>The maximum depth of nested elements. This defaults to 128, which is probably more than enough for any real-world document. If the maximum is hit, the system exits as if memory were exhausted. Set to zero for no maximum.</dd> 
<dt><code>--parse-no-autolink</code></dt> 
<dd>Do not parse <code>http</code>, <code>https</code>, <code>ftp</code>, <code>mailto</code>, and relative links or link fragments.</dd> 
<dt><code>--parse-no-cmark</code></dt> 
<dd>Do not parse with CommonMark constraints. This also disables using the first ordered list value instead of starting all lists at one.</dd> 
<dt><code>--parse-no-codeindent</code></dt> 
<dd>Do not parse indented content as code blocks.</dd> 
<dt><code>--parse-no-callouts</code></dt> 
<dd>Do not parse GFM/MDN callouts (“admonitions”).</dd> 
<dt><code>--parse-no-deflists</code></dt> 
<dd>Do not parse PHP extra definition lists.</dd> 
<dt><code>--parse-no-ext-attrs</code></dt> 
<dd>Do not parse PHP extra extended attributes.</dd> 
<dt><code>--parse-no-fenced</code></dt> 
<dd>Do not parse GFM fenced (language-specific) code blocks.</dd> 
<dt><code>--parse-no-footnotes</code></dt> 
<dd>Do not parse MMD footnotes.</dd> 
<dt><code>--parse-no-img-ext</code></dt> 
<dd>Deprecated. See <code>--parse-no-ext-attrs</code>.</dd> 
<dt><code>--parse-no-intraemph</code></dt> 
<dd>Do not parse emphasis within words and links.</dd> 
<dt><code>--parse-no-mantitle</code></dt> 
<dd>Do not parse manpage title, section, source, and volume from Pandoc title metadata. Manpages titles are indicated by a title then an open parenthesis, digit followed by optional characters, then a closed parenthesis.</dd> 
<dt><code>--parse-no-metadata</code></dt> 
<dd>Do not parse metadata. This does not affect metadata given on <code>-m</code> or <code>-M</code>.</dd> 
<dt><code>--parse-no-strike</code></dt> 
<dd>Do not parse strikethroughs.</dd> 
<dt><code>--parse-no-super</code></dt> 
<dd>Do not parse super-scripts or sub-scripts at all.</dd> 
<dt><code>--parse-no-tables</code></dt> 
<dd>Do not parse GFM tables.</dd> 
<dt><code>--parse-no-tasklists</code></dt> 
<dd>Do not parse GFM task lists.</dd> 
<dt><code>--parse-super-short</code></dt> 
<dd>If super-script parsing is enabled, use the traditional non-GFM “short” syntax.</dd>
</dl>
<p>There are many output long options. The following are shared by all output media:</p>
<dl> 
<dt><code>--out-standalone</code></dt> 
<dd>Alias for <code>-s</code>.</dd> 
<dt><code>--out-no-smarty</code></dt> 
<dd>Do not use the smart typography filter. By default, certain character sequences are translated into output-specific glyphs.</dd> 
<dt><code>--template</code> <var>template</var></dt> 
<dd>When producing standalone <code>-s</code> output, use a template file. See Templates. Currently only for <code>-t</code><var>gemini</var>, <code>-t</code><var>html</var>, <code>-t</code><var>latex</var>, <code>-t</code><var>man</var>, <code>-t</code><var>ms</var>, and <code>-t</code><var>tree</var>.</dd>
</dl>
<p>What follows are per-output long options. For HTML with <code>-t</code><var>html</var>, these are as follows:</p>
<dl> 
<dt><code>--html-callout-mdn</code>, <code>--html-callout-gfm</code></dt> 
<dd>Output either or both MDN or GFM callout syntaxes.</dd> 
<dt><code>--html-hardwrap</code></dt> 
<dd>Hard-wrap paragraph content by outputting line breaks where applicable.</dd> 
<dt><code>--html-no-escapehtml</code></dt> 
<dd>If <code>--html-no-skiphtml</code> has been specified, this causes embedded HTML not to be escaped, and is instead output verbatim. This has no effect if <code>--html-no-skiphtml</code> has not been specified.</dd> 
<dt><code>--html-no-head-ids</code></dt> 
<dd>Do not output <code>id</code> attributes for headers.</dd> 
<dt><code>--html-no-num-ent</code></dt> 
<dd>Don't normalise HTML entities (when possible) as numeric ones and instead use the entities as given on input.</dd> 
<dt><code>--html-no-owasp</code></dt> 
<dd>Don't follow the OWASP recommendations for escaping text, and do only the minimal escaping to make sure that regular content isn't interpreted as HTML.</dd> 
<dt><code>--html-no-skiphtml</code></dt> 
<dd>Output embedded HTML. By default, embedded HTML is not output at all. See <code>--html-no-escapehtml</code>.</dd> 
<dt><code>--html-titleblock</code></dt> 
<dd>If any were parsed, format the title information (title, author, date) into a header element appearing first in the document.</dd>
</dl>
<p>For roff formats <code>-t</code><var>man</var>, <code>-t</code><var>mdoc</var>, and <code>-t</code><var>ms</var> (unless as noted), the following apply:</p>
<dl> 
<dt><code>--roff-code-font</code>=<var>fonts</var></dt> 
<dd>Override the default constant-width fonts with a tuple of regular, bold, italic, and bold-italic variants in that order. For example, <code>B,B,BI,BI</code> uses bold (“B”) instead of a constant-width. Not specifying a font will use the default, as will specifying a zero-length font name. Aliases <code>none</code>, <code>bold</code>, and <code>code</code> set no special fonts, bold, and the default constant-width.</dd> 
<dt><code>--roff-endnotes</code></dt> 
<dd>Delay printing of footnotes until the end of the document. Only applies to <code>-t</code><var>ms</var>, as <code>-t</code><var>man</var> and <code>-t</code><var>mdoc</var> only support endnotes.</dd> 
<dt><code>--roff-manpage</code></dt> 
<dd>Format output as a manpage. This re-formats paragraphs under the <code>NAME</code>, <code>SYNOPSIS</code>, and <code>SEE ALSO</code> sections in the canonical form used by manpages. The way the document is formatted depends upon the section metadata: 1, 6, and 8 for program-style; 2, 3, and 9 for function-style. Program style re-formats flags and arguments, while function style re-formats function names, variables, arguments. Any content in font spans (e.g., emphasis or double emphasis) in other sections is stripped of the font and re-formatted in the same way. Only applies to <code>-t</code><var>man</var> and <code>-t</code><var>mdoc</var>.</dd> 
<dt><code>--roff-no-numbered</code></dt> 
<dd>Don't output numbered headings (<code>.NH NN</code>). Only applies to <code>-t</code><var>ms</var>.</dd> 
<dt><code>--roff-no-skiphtml</code></dt> 
<dd>Output embedded HTML. This usually doesn't make sense because the HTML won't be interpreted by the output reader. By default, HTML is omitted.</dd> 
<dt><code>--roff-no-links</code></dt> 
<dd>When possible, don't show URLs for images and links. Link content is always shown. Overrides <code>--roff-short-links</code> and <code>--roff-no-rellinks</code>.</dd> 
<dt><code>--roff-no-rellinks</code></dt> 
<dd>When possible, don't show URLs for relative links. Link content is always shown. Overrides <code>--roff-short-links</code>.</dd> 
<dt><code>--roff-short-links</code></dt> 
<dd>When possible, shorten URLs for images, links, and autolinks to only the domain name and final path.</dd> 
<dt><code>--roff-traditional</code></dt> 
<dd>Output traditional <code>-ms</code> (not <code>-mspdf</code>) and <code>-man</code> without extensions. Specifically, don't use hyperlink macros (<code>.pdfhref</code>, <code>.UR</code>, <code>.MT</code>), multi-page tables (<code>.TS H</code>, <code>.TH</code>), Unicode sequence syntax (<code>\[uNNNN]</code>), example block macros (<code>.EX</code>), modern section headings (<code>.NH NN</code>, <code>.SH NN</code>, <code>.pdfhref O NN</code>), or intra-document links (<code>.pdfhref L</code>). The output is compatible with traditional <a href="/docs/linux/man/1-troff/">troff</a>(1).</dd>
</dl>
<p>The argument prefix <code>--nroff</code>, such as in <code>--nroff-traditional</code>, is deprecated in favour of <code>--roff</code>.</p>
<p>The <code>-t</code><var>term</var> output has the following:</p>
<dl> 
<dt><code>--term-all-metadata</code></dt> 
<dd>If <code>-s</code> is specified, output all metadata instead of just the title, author, and date.</dd> 
<dt><code>--term-columns=columns</code></dt> 
<dd>The number of columns in the terminal. Useful for when running in a pipe. Defaults to what the terminal reports or 72 if not in a terminal.</dd> 
<dt><code>--term-hmargin=margin</code></dt> 
<dd>The number of left margin characters. Defaults to zero. Can also be <var>auto</var> to set the left margin to half the remaining <code>--term-columns</code> after subtracting <code>--term-width</code>.</dd> 
<dt><code>--term-hpadding=padding</code></dt> 
<dd>The number of left padding characters. Defaults to four. Padding eats into <code>--term-width</code>.</dd> 
<dt><code>--term-no-ansi</code></dt> 
<dd>Don't show ANSI styles at all. This implies <code>--term-no-colour</code>.</dd> 
<dt><code>--term-no-colour</code></dt> 
<dd>Don't show ANSI colours. This will still decorate text with underlines, bolds, and italics, but not emit any colour codes.</dd> 
<dt><code>--term-no-links</code></dt> 
<dd>When possible, don't show URLs for images and links. Link content is always shown. Overrides <code>--term-short-links</code> and <code>--term-no-rellinks</code>.</dd> 
<dt><code>--term-no-rellinks</code></dt> 
<dd>When possible, don't show URLs for relative links. Link content is always shown. Overrides <code>--term-short-links</code>.</dd> 
<dt><code>--term-short-links</code></dt> 
<dd>When possible, shorten URLs for images, links, and autolinks to only the domain name and final path.</dd> 
<dt><code>--term-vmargin=margin</code></dt> 
<dd>The number of top and bottom margin newlines. Defaults to zero.</dd> 
<dt><code>--term-width=width</code></dt> 
<dd>Soft limit on the number of characters per line including (<code>--term-hpadding</code>). This may be exceeded by literal text. If zero or unset, defaults to <code>--term-columns</code> or 80 at most. Truncates to <code>--term-columns</code>.</dd>
</dl>
<p>The <code>-t</code><var>gemini</var> output has several flags that control the placement of links. By default, links (images, autolinks, and links) are queued when specified in-line then emitted in a block sequence after the nearest block element.</p>
<dl> 
<dt><code>--gemini-link-end</code></dt> 
<dd>Emit the queue of links at the end of the document instead of after the nearest block element.</dd> 
<dt><code>--gemini-link-inline</code></dt> 
<dd>Render all links within the flow of text. This will cause breakage when nested links, such as images within links, links in blockquotes, etc. It should not be used unless in carefully crafted documents.</dd> 
<dt><code>--gemini-link-noref</code></dt> 
<dd>Do not format link labels. Takes precedence over <code>--gemini-link-roman</code>.</dd> 
<dt><code>--gemini-link-roman</code></dt> 
<dd>When formatting link labels, use lower-case Roman numerals instead of the default lower-case hexavigesimal (i.e., “a”, “b”, ..., “aa”, “ab”, ...).</dd> 
<dt><code>--gemini-metadata</code></dt> 
<dd>Print metadata as the canonicalised key followed by a colon then the value, each on one line (newlines replaced by spaces). The metadata block is terminated by a double newline. If there is no metadata, this does nothing.</dd>
</dl>
<p>The <code>-t</code><var>latex</var> output has the following options:</p>
<dl> 
<dt><code>--latex-no-numbered</code></dt> 
<dd>Don't number sections (and subsections, etc.).</dd> 
<dt><code>--latex-no-skiphtml</code></dt> 
<dd>Output embedded HTML. This usually doesn't make sense because the HTML won't be interpreted by the output reader. By default, HTML is omitted.</dd>
</dl>
<p>The <code>-t</code><var>fodt</var> output has the following options:</p>
<dl> 
<dt><code>--odt-no-skiphtml</code></dt> 
<dd>Output embedded HTML. This usually doesn't make sense because the HTML won't be interpreted by the output reader. By default, HTML is omitted.</dd> 
<dt><code>--odt-style</code>=<var>file</var></dt> 
<dd>Specify an OpenDocument style file, which must consist of at least <code>&lt;office:font-face-decls&gt;</code>, <code>&lt;office:scripts&gt;</code>, and <code>&lt;office:styles&gt;</code> XML elements in the root of the document. This is not syntax-checked in any way.</dd>
</dl> <h3>Output media</h3>
<p>The output media is specified by <code>-t</code>, which defaults to <code>-t</code><var>html</var>.</p>
<dl> 
<dt><code>-t</code><var>fodt</var></dt> 
<dd>“Flat” OpenDocument output. Automatic styles (those conditional upon document state) are generated with output. Classes specified by PHP extended attributes are not checked for existence.</dd> 
<dt><code>-t</code><var>gemini</var></dt> 
<dd>Gemini “gemtext” format.</dd> 
<dt><code>-t</code><var>html</var></dt> 
<dd>HTML5 output with UTF-8 encoding.</dd> 
<dt><code>-t</code><var>latex</var></dt> 
<dd>Simple LaTeX output. The following packages are required: <code>amsmath</code> and <code>amssymb</code> for maths, <code>graphicx</code> for images, <code>inputenc</code> (utf8) for UTF-8 input, <code>frontend</code> (T1) and <code>textcomp</code> for output glyphs, <code>lmodern</code> for Latin modern font, <code>xcolor</code> for the difference engine output, and <code>hyperref</code> for links.</dd> 
<dt><code>-t</code><var>man</var></dt> 
<dd>The <var>man</var> macro package suitable for reading by <a href="/docs/linux/man/1-groff/">groff</a>(1), <a href="/docs/linux/man/1-mandoc/">mandoc</a>(1), Heirloom <a href="/docs/linux/man/1-troff/">troff</a>(1), or traditional <a href="/docs/linux/man/1-troff/">troff</a>(1). Does not support equations and images. Table support is provided by <a href="/docs/linux/man/1-tbl/">tbl</a>(1). Since UTF-8 may be passed as input values, <a href="/docs/linux/man/1-preconv/">preconv</a>(1) may need to be used.</dd> 
<dt><code>-t</code><var>mdoc</var></dt> 
<dd>The <var>mdoc</var> macro package suitable for reading by <a href="/docs/linux/man/1-groff/">groff</a>(1), <a href="/docs/linux/man/1-mandoc/">mandoc</a>(1), Heirloom <a href="/docs/linux/man/1-troff/">troff</a>(1), or (possibly?) traditional <a href="/docs/linux/man/1-troff/">troff</a>(1). Does not support equations and images. Table support is provided by <a href="/docs/linux/man/1-tbl/">tbl</a>(1). Since UTF-8 may be passed as input values, <a href="/docs/linux/man/1-preconv/">preconv</a>(1) may need to be used.</dd> 
<dt><code>-t</code><var>ms</var></dt> 
<dd>The <var>ms</var> macro package suitable for reading by <a href="/docs/linux/man/1-groff/">groff</a>(1) or traditional <a href="/docs/linux/man/1-troff/">troff</a>(1). Does not support equations and limited image support for encapsulated postscript (PS and EPS suffix) images. Images are always block-formatted. Image dimensions and extended attributes are ignored, though images are downsized if larger than the current text width. Table support is provided by <a href="/docs/linux/man/1-tbl/">tbl</a>(1). Since UTF-8 may be passed as input values, <a href="/docs/linux/man/1-preconv/">preconv</a>(1) may need to be used.</dd> 
<dt><code>-t</code><var>term</var></dt> 
<dd>ANSI-escaped UTF-8 output suitable for reading on the terminal. Images and equations not supported.</dd> 
<dt><code>-t</code><var>tree</var></dt> 
<dd>Debugging output. Not for programmatic use, as the format may change between versions.</dd>
</dl> <h3>Differences</h3>
<p>The differences between old and new document are illustrated in the following ways:</p>
<dl> 
<dt><code>-t</code><var>fodt</var></dt> 
<dd>“Flat” Differences are rendered using document tracking.</dd> 
<dt><code>-t</code><var>gemini</var></dt> 
<dd>Differences are not rendered.</dd> 
<dt><code>-t</code><var>latex</var></dt> 
<dd>Differences are rendered by colouring in blue (insert) and red (delete) (this format is not fixed).</dd> 
<dt><code>-t</code><var>man</var>, <code>-t</code><var>mdoc</var>, <code>-t</code><var>ms</var></dt> 
<dd>Differences are rendered by colouring in blue (insert) and red (delete) (this format is not fixed).</dd> 
<dt><code>-t</code><var>term</var></dt> 
<dd>Differences are rendered by background-colouring in blue (insert) and red (delete) (this format is not fixed).</dd> 
<dt><code>-t</code><var>tree</var></dt> 
<dd>Differences are manually in the tree output.</dd>
</dl>
<p>Differences in content metadata use the following rule: deleted metadata key-value pairs are not processed in the output, so only inserted or retained metadata are processed.</p> <h3>Standalone documents</h3>
<p>When <code>-s</code> is specified, the formatted content is serialised into a self-contained document template as defined by the output type.</p>
<p>If not explicitly set with <code>--template</code>, a default template is produced as follows:</p>
<dl> 
<dt><code>-t</code><var>fodt</var></dt> 
<dd>Envelope <code>&lt;office:document&gt;</code> and prologue <code>&lt;office:automatic-styles&gt;</code>, <code>&lt;office:master-styles&gt;</code>, and <code>&lt;office:body&gt;</code>.</dd> 
<dt><code>-t</code><var>html</var></dt> 
<dd>HTML5 doctype declaration followed by envelope <code>&lt;html&gt;</code> with optional language, then <code>&lt;head&gt;</code>. In order, the <code>&lt;head&gt;</code> consists of charset and viewport <code>&lt;meta&gt;</code> elements; optional <code>&lt;meta&gt;</code> elements from metadata affiliation (creator), author, copyright, and date; optional CSS sources from metadata; optional JavaScript sources from metadata; the possibly-empty <code>&lt;title&gt;</code>; then optional arbitrary content from metadata HTML header.</dd> 
<dt><code>-t</code><var>latex</var></dt> 
<dd>Prologue <code>documentclass</code> and <code>usepackage</code> statements, optional arbitrary content from metadata LaTeX header, then surrounding <code>begin{document}</code> statements.</dd> 
<dt><code>-t</code><var>man</var>, <code>-t</code><var>mdoc</var>, <code>-t</code><var>ms</var></dt> 
<dd>Prologue macros.</dd> 
<dt><code>-t</code><var>term</var></dt> 
<dd>Prologue lines.</dd> 
<dt><code>-t</code><var>tree</var></dt> 
<dd>Metadata and parsed template.</dd>
</dl>
<p>See Metadata for metadata values used by the default template.</p> <h3>Metadata</h3>
<p>Metadata keys are canonicalised and de-deduplicated in the following order: <code>-m</code> (overridden by document content and <code>-M</code>), the prologue of the document itself, then <code>-M</code> (overriding document content and <code>-m</code>).</p>
<p>After de-duplication, metadata is serialised into document variables and/or standalone <code>-s</code> output.</p>
<p>When not using <code>--template</code>, the following metadata keys are used in the default <code>-s</code> template:</p>
<dl> 
<dt><code>affiliation</code></dt> 
<dd>Author affiliation (organisation or institution). Multiple affiliations may be separated by two or more spaces (including newlines). Used in <code>-t</code><var>html</var>, <code>-t</code><var>latex</var>, and <code>-t</code><var>ms</var>.</dd> 
<dt><code>author</code></dt> 
<dd>Document author. Multiple authors may be separated by two or more spaces (including newlines). Overridden by <code>rcsauthor</code>. Used in <code>-t</code><var>fodt</var>, <code>-t</code><var>html</var>, <code>-t</code><var>latex</var>, <code>-t</code><var>ms</var>, and <code>-t</code><var>term</var>.</dd> 
<dt><code>baseheaderlevel</code></dt> 
<dd>Added to each header level. Deprecated in favour of <code>shiftheadinglevelby</code>.</dd> 
<dt><code>copyright</code></dt> 
<dd>A document copyright (without the word “Copyright”), for example, “2017, Kristaps Dzonsons”. Used in <code>-t</code><var>ms</var> and <code>-t</code><var>html</var>.</dd> 
<dt><code>css</code></dt> 
<dd>A CSS file output in the HTML document head as a <code>&lt;link rel=&quot;stylesheet&quot; href=&quot;...&quot; /&gt;</code> statement. Multiple CSS files (in order) may be separated by two or more spaces (including newlines) and are output in the given order. Only used in <code>-t</code><var>html</var>.</dd> 
<dt><code>date</code></dt> 
<dd>Document date in ISO-8601 YYYY-MM-DD format. Overridden by <code>rcsdate</code>. Used in <code>-t</code><var>fodt</var>, <code>-t</code><var>html</var>, <code>-t</code><var>latex</var>, <code>-t</code><var>man</var>, <code>-t</code><var>mdoc</var>, <code>-t</code><var>ms</var>, and <code>-t</code><var>term</var>.</dd> 
<dt><code>htmlheader</code></dt> 
<dd>Arbitrary HTML content output in the HTML document head immediately prior to closing the head element. Only used in <code>-t</code><var>html</var> and with <code>-s</code>. This metadata is not processed: it's passed unchanged into the output.</dd> 
<dt><code>javascript</code></dt> 
<dd>A JavaScript file output in the HTML document head as a <code>&lt;script src=&quot;...&quot;&gt;&lt;/script&gt;</code> statement. Multiple script files (in order) may be separated by two or more spaces (including newlines) and are output in the given order. Only used in <code>-t</code><var>html</var>.</dd> 
<dt><code>lang</code></dt> 
<dd>Document language in RFC 5646 format. Only used in <code>-t</code><var>html</var>.</dd> 
<dt><code>latexheader</code></dt> 
<dd>Arbitrary LaTeX content output in the document prologue immediately prior to the <code>begin{document}</code>. Only used in <code>-t</code><var>latex</var> and with <code>-s</code>. This metadata is not processed: it's passed unchanged into the output.</dd> 
<dt><code>manheader</code></dt> 
<dd>Arbitrary roff content output immediately prior to the <code>.TH</code> macro. Only used in <code>-t</code><var>man</var> and with <code>-s</code>. This metadata is not processed: it's passed unchanged into the output.</dd> 
<dt><code>msheader</code></dt> 
<dd>Arbitrary roff content output immediately prior to the <code>.TL</code> macro. Only used in <code>-t</code><var>ms</var> and with <code>-s</code>. This metadata is not processed: it's passed unchanged into the output.</dd> 
<dt><code>rcsauthor</code></dt> 
<dd>Like <code>author</code>, but in RCS author format. Overrides <code>author</code>.</dd> 
<dt><code>rcsdate</code></dt> 
<dd>Like <code>date</code>, but in RCS date format. Overrides <code>date</code>.</dd> 
<dt><code>section</code></dt> 
<dd>Man page section, defaulting to “7”. Only used in <code>-t</code><var>man</var> and <code>-t</code><var>mdoc</var>.</dd> 
<dt><code>shiftheadinglevelby</code></dt> 
<dd>Shift all headers by the given number. For example, a value of 1 causes headers originally at level 1 (“&lt;h1&gt;”) to be level 2 (“&lt;h2&gt;”), while a value of -1 moves level 2 to 1. Levels will not move to less than 1. Takes precedence over <code>baseheaderlevel</code>. If unset or not a valid number, defaults to zero. Used in <code>-t</code><var>fodt</var>, <code>-t</code><var>html</var>, <code>-t</code><var>latex</var>, <code>-t</code><var>man</var>, <code>-t</code><var>mdoc</var>, and <code>-t</code><var>ms</var>.</dd> 
<dt><code>source</code></dt> 
<dd>Man page source (organisation providing the manual). Only used in <code>-t</code><var>man</var> and <code>-t</code><var>mdoc</var>.</dd> 
<dt><code>volume</code></dt> 
<dd>Man page volume (describes the manual page section). Only used in <code>-t</code><var>man</var> and <code>-t</code><var>mdoc</var>.</dd> 
<dt><code>title</code></dt> 
<dd>Document title. Used in <code>-t</code><var>fodt</var>, <code>-t</code><var>html</var>, <code>-t</code><var>latex</var>, <code>-t</code><var>man</var>, <code>-t</code><var>mdoc</var>, <code>-t</code><var>ms</var>, and <code>-t</code><var>term</var>.</dd>
</dl>
<p>Default values, such “7” for the <code>section</code>, are not set as metadata values, and will not appear if the metadata key is used as a variable.</p> <h3>Templates</h3>
<p>Some output media accept a template (<code>--template</code>) to customise standalone (<code>-s</code>) output. Parsed input content is filled into templates through control statements that support conditionals, loops, and variable transformation sequences.</p>
<p>Control statements are delimited as <code>$statement$</code> or <code>${statement}</code>. Arbitrary white-space may surround the case-insensitive statement between matching delimiters. Statements without a closing delimiter are considered opaque text.</p>
<p>The following statements are available:</p>
<dl> 
<dt><code>$$</code>, <code>${}</code></dt> 
<dd>Output a literal <code>$</code>. This may contain arbitrary white-space.</dd> 
<dt><code>$ifdef(expression)$</code></dt> 
<dd>Conditional statement. There may not be any white-space between the <code>ifdef</code> and the opening parenthesis. Begins a block that is ended by a <code>else</code>, <code>endif</code>, or the end of file. Its contents are output only if <code>expression</code> evaluates to a non-empty string.</dd> 
<dt><code>$else$</code></dt> 
<dd>Begins a block that is ended by a <code>endif</code> or end of file. Its contents are output only if the condition of a preceding <code>ifdef</code> evaluates to an empty string. An <code>else</code> without a preceding <code>ifdef</code> is not output.</dd> 
<dt><code>$endif$</code></dt> 
<dd>Closes a block begin with <code>ifdef</code> or <code>else</code>. If not preceded by one of those statements, is silently ignored.</dd> 
<dt><code>$for(expression)$</code></dt> 
<dd>Looping statement. There may not be any white-space between the <code>for</code> and the opening parenthesis. Begins a block that is ended by an <code>endfor</code> or the end of file. Block contents contents are repeatedly output for each list item evaluated from <code>expression</code>. The anaphoric keyword <code>this</code> may be used to access the current loop expression within the block.</dd> 
<dt><code>$expression$</code></dt> 
<dd>Replaced by the result of evaluating a template expression.</dd>
</dl>
<p>If a control statement ends with two consecutive hyphens before the closing delimiter, input is consumed up to and including the next newline or until end of file. This allows for line-sensitive output media to use control statements without superfluous blank lines.</p>
<p>Expressions consist of</p>

<p><code>initial[([arg]*)]?[.transform[([arg]*)]?]*</code></p><p>,</p><p>or an initial value accepting optional arguments followed by an optional series of transforms accepting optional arguments. If an argument list is empty or not provided, it evaluates to an empty list.</p>
<p>The <code>initial</code> value is one of the following:</p>
<dl> 
<dt><code>and(expression[,expression]*)</code></dt> 
<dd>A non-empty list containing the value <code>true</code> if all expressions evaluate to non-empty lists, otherwise an empty list. An empty expression evaluates to an empty list.</dd> 
<dt><code>&quot;literal string&quot;</code></dt> 
<dd>Evaluates to a singleton list containing the string. An empty string evaluates to an empty list. The double quote character may be escaped, such as <code>&quot;foo\&quot;bar&quot;</code>.</dd> 
<dt><code>body</code></dt> 
<dd>The parsed input document body.</dd> 
<dt>canonicalised metadata key</dt> 
<dd>The value for the given metadata key, if found, otherwise an empty list.</dd> 
<dt><code>body</code></dt> 
<dd>The parsed input document body.</dd> 
<dt><code>meta(key)</code></dt> 
<dd>Produce the metadata value for the canonicalised metadata <code>key</code>. Allows for keys that are also keywords like <code>body</code> or <code>endif</code>.</dd> 
<dt><code>not(expression)</code></dt> 
<dd>A non-empty list containing the value <code>true</code> if the expression evaluates as an empty list, otherwise an empty list.</dd> 
<dt><code>or(expression[,expression]*)</code></dt> 
<dd>A non-empty list containing the value <code>true</code> if one expression evaluates to non-empty lists, otherwise an empty list. An empty expression evaluates to an empty list.</dd> 
<dt><code>this</code></dt> 
<dd>The value of a current loop context or an empty list.</dd>
</dl>
<p>If a metadata key is not specified in the input, or if the anaphoric <code>this</code> has not initialised by a looping context, the initial value evaluates to an empty list. Otherwise, the value is a singleton list.</p>
<p>If transforms are invalid, they will transform into an empty list.</p>
<p>The following transformations are available:</p>
<dl> 
<dt><code>escapegemini</code>, <code>escapegeminiline</code></dt> 
<dd>Escape list items for gemini (<code>-t</code><var>gemini</var>), either for multiple lines or compressed to a single line.</dd> 
<dt><code>escapehtml</code>, <code>escapehtmlattr</code>, <code>escapehtmlurl</code></dt> 
<dd>Escape list items for HTML (<code>-t</code><var>html</var>) body content, attributes, and URL attributes, respectively.</dd> 
<dt><code>escapelatex</code></dt> 
<dd>Escape list items for LaTeX (<code>-t</code><var>latex</var>) body content.</dd> 
<dt><code>escaperoff</code>, <code>escaperoffline</code></dt> 
<dd>Escape list items for roff (<code>-t</code><var>ms</var>, <code>-t</code><var>man</var>, <code>-t</code><var>mdoc</var>), either for multiple lines or compressed to a single line. <code>escaperoff</code> also escapes initial roff delimiters and those after newlines.</dd> 
<dt><code>join</code></dt> 
<dd>Join a list into a singleton list using two spaces as a join delimiter.</dd> 
<dt><code>lowercase</code></dt> 
<dd>Lowercase all list items.</dd> 
<dt><code>split</code></dt> 
<dd>Split list items on sequences of two or more white-space tokens (space, newline, tab). This is usually invoked on a singleton, but may be repeatedly invoked on a pre-split list. Invokes <code>trim</code> prior to the first split. The resulting list has no items that are only white-space.</dd> 
<dt><code>trim</code></dt> 
<dd>Trim white-space from the beginning and end of all list items. If an item has no non-white-space, it is discarded.</dd> 
<dt><code>uppercase</code></dt> 
<dd>Uppercase all list items.</dd>
</dl> <h2>ENVIRONMENT</h2>
<dl> 
<dt><code>NO_COLOR</code></dt> 
<dd>Do not emit colours when in <code>-t</code><var>term</var> mode. Synonym for <code>NO_COLOUR</code>. Same as <code>--term-nocolour</code>.</dd>
</dl> <h2>FILES</h2>
<dl> 
<dt>share/html/default.html</dt> 
<dd>The default template used if <code>--template</code> is not provided to <code>-t</code><var>html</var>.</dd> 
<dt>share/latex/default.latex</dt> 
<dd>The default template used if <code>--template</code> is not provided to <code>-t</code><var>latex</var>.</dd> 
<dt>share/man/default.man</dt> 
<dd>The default template used if <code>--template</code> is not provided to <code>-t</code><var>man</var>.</dd> 
<dt>share/man/default.ms</dt> 
<dd>The default template used if <code>--template</code> is not provided to <code>-t</code><var>ms</var>.</dd> 
<dt>share/odt/styles.xml</dt> 
<dd>Default styles used when generating standalone <code>-t</code><var>fodt</var> documents. Template for <code>--odt-style</code> styles.</dd>
</dl> <h2>EXIT STATUS</h2>
<p>The <code>lowdown-diff</code> utility exits 0 on success, and &gt;0 if an error occurs.</p> <h2>EXAMPLES</h2>
<p>To view Markdown differences on an ANSI-compatible, UTF-8 terminal:</p>

<p><code>lowdown-diff -tterm old.md new.md | less -R</code></p>
<p>To emit a standalone HTML5 document:</p>

<p><code>lowdown-diff -s old.md new.md &gt; foo.html</code></p>
<p>To use <a href="/docs/linux/man/1-groff/">groff</a>(1) to format as a PS file:</p> <pre>lowdown-diff -stms old.md new.md | \
  groff -itk -mspdf &gt; foo.ps</pre> <p>Or with LaTeX:</p> <pre>lowdown-diff -stlatex old.md new.md &gt; foo.latex
pslatex foo.latex</pre> <p>PDF generation follows similar logic:</p> <pre>lowdown-diff -stms old.md new.md | \
  pdfroff -itk -mspdf &gt; foo.pdf
lowdown-diff -stlatex old.md new.md &gt; foo.latex
pdflatex foo.latex</pre> <p>UTF-8 support for <a href="/docs/linux/man/1-groff/">groff</a>(1) PDF or PS output requires appropriate fonts, such as the Unicode Times font. This and other Unicode fonts are not always installed by default. They may be found, for PDF output, in the devpdf set of the <a href="/docs/linux/man/1-groff/">groff</a>(1) font directory and are prefixed with ‘U’.</p> <pre>lowdown-diff -stms old.md new.md | \
  pdfroff -itk -mspdf -FU-T &gt; foo.pdf</pre> <h2>SEE ALSO</h2>
<p>lowdown(1), lowdown(3), lowdown(5)</p> <h2>AUTHORS</h2>
<p><code>lowdown-diff</code> was written by Kristaps Dzonsons, <a href="mailto:kristaps@bsd.lv">kristaps@bsd.lv</a>.</p> <h2>CAVEATS</h2>
<p>When viewing <code>-t</code><var>man</var> or <code>-t</code><var>mdoc</var> differences with <a href="/docs/linux/man/1-mandoc/">mandoc</a>(1), the marker colours are not rendered. The <code>-t</code><var>gemini</var> output also currently has no way of encoding differences.</p>
