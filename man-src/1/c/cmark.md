---

title: "cmark(1)"
name: "cmark"
section: "1"
letter: "c"
url: "/docs/linux/man/1-cmark/"
description: "cmark – convert CommonMark formatted text to HTML"
---

<p><b>cmark</b> - convert CommonMark formatted text to HTML</p> <h2>SYNOPSIS</h2>
<pre><code>cmark [options] file*</code></pre><h2>DESCRIPTION</h2>
<p><b>cmark</b> converts Markdown formatted plain text to either HTML, groff man, CommonMark XML, LaTeX, or CommonMark, using the conventions described in the CommonMark spec. It reads input from <i>stdin</i> or the specified files (concatenating their contents) and writes output to <i>stdout</i>.</p> <h2>OPTIONS</h2>
<dl> 
<dt><b>--to, -t <i>FORMAT</i></b></dt> 
<dd>Specify output format (html<i>, man</i>, xml<i>,</i> <i>latex</i>, commonmark<i>).</i></dd> 
<dt><b>--width <i>WIDTH</i></b></dt> 
<dd>Specify a column width to which to wrap the output. For no wrapping, use the value 0 (the default). This option currently only affects the commonmark, latex, and man renderers.</dd> 
<dt><b>--hardbreaks</b></dt> 
<dd>Render soft breaks (newlines inside paragraphs in the CommonMark source) as hard line breaks in the target format. If this option is specified, hard wrapping is disabled for CommonMark output, regardless of the value given with --width.</dd> 
<dt><b>--nobreaks</b></dt> 
<dd>Render soft breaks as spaces. If this option is specified, hard wrapping is disabled for all output formats, regardless of the value given with --width.</dd> 
<dt><b>--sourcepos</b></dt> 
<dd>Include source position attribute.</dd> 
<dt><b>--validate-utf8</b></dt> 
<dd>Validate UTF-8, replacing illegal sequences with U+FFFD.</dd> 
<dt><b>--smart</b></dt> 
<dd>Use smart punctuation. Straight double and single quotes will be rendered as curly quotes, depending on their position. --<i> will be rendered as an en-dash.</i> <i>---</i> will be rendered as an em-dash. ...<i> will be rendered as ellipses.</i></dd> 
<dt><b>--safe</b></dt> 
<dd>Omit raw HTML and potentially dangerous URLs (default). Raw HTML is replaced by a placeholder comment and potentially dangerous URLs are replaced by empty strings. Potentially dangerous URLs are those that begin with `javascript:`, `vbscript:`, `file:`, or `data:` (except for `image/png`, `image/gif`, `image/jpeg`, or `image/webp` mime types).</dd> 
<dt><b>--unsafe</b></dt> 
<dd>Render raw HTML or potentially dangerous URLs, overriding the default (--safe) behavior.</dd> 
<dt><b>--help</b></dt> 
<dd>Print usage information.</dd> 
<dt><b>--version</b></dt> 
<dd>Print version.</dd>
</dl> <h2>AUTHORS</h2>
<p>John MacFarlane, Vicent Marti, Kārlis Gaņģis, Nick Wellnhofer.</p> <h2>SEE ALSO</h2>
<p>CommonMark spec: https://spec.commonmark.org<i>.</i></p>
