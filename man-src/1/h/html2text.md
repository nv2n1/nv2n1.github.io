---

title: "html2text(1)"
name: "html2text"
section: "1"
letter: "h"
url: "/docs/linux/man/1-html2text/"
description: "html2text – an advanced HTML-to-text converter"
---

<p>html2text – an advanced HTML-to-text converter</p> <h2>SYNOPSIS</h2>
<pre><code>html2text -help
html2text -version
html2text [ -check ] [ -debug-scanner ] [ -debug-parser ] [ -rcfile path ] [ -width width ] [ -o output-file ] [ -nobs ] [ -from_encoding encoding ] [ -to_encoding encoding ] [ -ascii ] [ -utf8 ] [ input-file ... ]</code></pre><h2>DESCRIPTION</h2>
<p><b>html2text</b> reads HTML documents from the <i>input-file</i>s, formats each of them into a stream of UTF-8 encoded characters, and writes the result to standard output (or into <i>output-file</i>, if the <b>-o</b> command line option is used).</p>
<p>If no <i>input-file</i>s are specified on the command line, <b>html2text</b> reads from standard input. A dash as the <i>input-file</i> is an alternate way to specify standard input.</p>
<p><b>html2text</b> understands all HTML 3.2 constructs, but can render only part of them due to the limitations of the text output format. However, the program attempts to provide good substitutes for the elements it cannot render. <b>html2text</b> parses HTML 4 input, too, but not always as successful as other HTML processors. It also accepts syntactically incorrect input, and attempts to interpret it &quot;reasonably&quot;.</p>
<p>The way <b>html2text</b> formats the HTML documents is controlled by formatting properties read from an RC file. <b>html2text</b> attempts to read <i>$HOME/.html2textrc</i> (or the file specified by the <b>-rcfile</b> command line option); if that file cannot be read, <b>html2text</b> attempts to read <i>/etc/html2textrc</i>. If no RC file can be read (or if the RC file does not override all formatting properties), then &quot;reasonable&quot; defaults are assumed. The RC file format is described in the <b><a href="/docs/linux/man/5-html2textrc/">html2textrc</a></b>(5) manual page.</p> <h2>OPTIONS</h2>
<dl> 
<dt><b>-ascii</b></dt> 
<dd>By default, <b>html2text</b> uses <b>UTF-8</b> for its output. Specifying this option, plain <b>ASCII</b> is used instead. Non-ASCII characters are rendered via iconv's transliteration feature. As such this option is an alias for <b>-to_encoding</b> <i>ASCII//TRANSLIT</i>.</dd> 
<dt><b>-utf8</b></dt> 
<dd>Assume both terminal and input stream are in <b>UTF-8</b> mode. This is an alias for <b>-from_encoding</b> <i>UTF-8</i> <b>-to_encoding</b> <i>UTF-8</i>.</dd> 
<dt><b>-from_encoding </b><i>encoding</i></dt> 
<dd>Sets the encoding of the input file or stream to the given encoding. By default, <b>html2text</b> tries to obtain the encoding from the input file and uses ISO-8859-1 encoding as fallback. You might want to override the detection or fallback using this option. See <b>iconv -l</b> for a list of supported encodings.</dd> 
<dt><b>-to_encoding </b><i>encoding</i></dt> 
<dd>Use the given encoding while writing output, instead of UTF-8. The same set of encodings as for the <b>-from_encoding</b> option can be used.</dd> 
<dt><b>-check</b></dt> 
<dd>This option is for diagnostic purposes: The HTML document is only parsed and not processed otherwise. In this mode of operation, <b>html2text</b> will report on parse errors and scan errors, which it does not in other modes of operation. Note that parse and scan errors are not fatal for <b>html2text</b>, but may cause mis-interpretation of the HTML code and/or portions of the document being swallowed.</dd> 
<dt><b>-debug-parser</b></dt> 
<dd>Let <b>html2text</b> report on the tokens being shifted, rules being applied, etc., while scanning the HTML document. This option is for diagnostic purposes.</dd> 
<dt><b>-debug-scanner</b></dt> 
<dd>Let <b>html2text</b> report on each lexical token scanned, while scanning the HTML document. This option is for diagnostic purposes.</dd> 
<dt><b>-help</b></dt> 
<dd>Print command line summary and exit.</dd> 
<dt><b>-nobs</b></dt> 
<dd>By default, <b>html2text</b> renders underlined letters with sequences like &quot;underscore-backspace-character&quot; and boldface letters like &quot;character-backspace-character&quot;, which works fine when the output is piped into <b><a href="/docs/linux/man/1-more/">more</a></b>(1), <b><a href="/docs/linux/man/1-less/">less</a></b>(1), or similar. For other applications, or when redirecting the output into a file, it may be desirable not to render character attributes with such backspace sequences, which can be accomplished with this command line option.</dd> 
<dt><b>-o</b><i> output-file</i></dt> 
<dd>Write the output to <i>output-file</i> instead of standard output. A dash as the <i>output-file</i> is an alternate way to specify the standard output.</dd> 
<dt><b>-rcfile</b><i> path</i></dt> 
<dd>Attempt to read the file specified in <i>path</i> as RC file.</dd> 
<dt><b>-links</b></dt> 
<dd>Tags all external links with a number between brackets ([<i>num</i>]), and produces a numbered list at the end of the document with all link targets.</dd> 
<dt><b>-version</b></dt> 
<dd>Print program version and exit.</dd> 
<dt><b>-width</b><i> width</i></dt> 
<dd>By default, <b>html2text</b> formats the HTML documents for a screen width of 79 characters. If redirecting the output into a file, or if your terminal has a width other than 80 characters, or if you just want to get an idea how <b>html2text</b> deals with large tables and different terminal widths, you may want to specify a different <i>width</i>.</dd>
</dl> <h2>FILES</h2>
<dl> 
<dt><i>/etc/html2textrc</i></dt> 
<dd>System wide parser configuration file.</dd> 
<dt><i>$HOME/.html2textrc</i></dt> 
<dd>Personal parser configuration file, overrides the system wide values.</dd>
</dl> <h2>CONFORMING TO</h2>
<p><b>HTML 3.2</b> (HTML 3.2 Reference Specification - http://www.w3.org/TR/REC-html32).</p> <h2>RESTRICTIONS</h2>
<p><b>html2text</b> was written to convert HTML 3.2 documents. When using it with HTML 4 or even XHTML 1 documents, some constructs present only in these HTML versions might not be rendered.</p> <h2>AUTHOR</h2>
<p><b>html2text</b> was written up to version 1.2.2 by Arno Unkrig &lt;arno@unkrig.de&gt; for GMRS Software GmbH, Unterschleissheim.</p>
<p>Up to version 1.3.2a, the maintainer was Martin Bayer &lt;mbayer@zedat.fu-berlin.de&gt;. <br/>
</p>
<p>This version of <b>html2text</b> comes from https://gitlab.com/grobian/html2text. Please use the GitLab page to file issues and improvements.</p> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/5-html2textrc/">html2textrc</a></b>(5), <b><a href="/docs/linux/man/1-less/">less</a></b>(1), <b><a href="/docs/linux/man/1-more/">more</a></b>(1)</p>
