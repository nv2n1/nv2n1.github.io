---

title: "paps(1)"
name: "paps"
section: "1"
letter: "p"
url: "/docs/linux/man/1-paps/"
description: "paps – text to PostScript converter using Pango"
---

<p>paps – text to PostScript converter using Pango</p>
 <h2>SYNOPSIS</h2>
<pre><code>paps [options] files...</code></pre><h2>DESCRIPTION</h2>
<p><b>paps</b> reads an input file and writes a PostScript language or user specified format rendering of the file to standard output. paps accepts international text in any locale and provides internationalized text layout including text shaping and bidirectional text rendering.</p>
<p>If no filename argument is provided, paps reads the standard input. If the standard input is a terminal, input is terminated by an EOF signal, usually Control-d.</p>
 <h2>OPTIONS</h2>
<p><b>paps</b> follows the usual GNU command line syntax, with long options starting with two dashes (`-'). A summary of options is included below.</p>
<dl> 
<dt><b>-h, --help</b></dt> 
<dd>Show summary of options.</dd> 
<dt><b>--landscape</b></dt> 
<dd>Landscape output. Default is portrait.</dd> 
<dt><b>--columns=cl</b></dt> 
<dd>Format output into <i>cl</i> columns. Default is 1. <br/> Please notice this option isn't related to the terminal length as in a &quot;80 columns terminal&quot;.</dd> 
<dt><b>--font=desc</b></dt> 
<dd>Use font based on description <i>desc</i>. Default is <b>&quot;Monospace 12&quot;</b>. The format of the string representation is:</dd>
<dd>&quot;[family-list] [style-options] [size]&quot;</dd> 
 
<dd>where <i>family-list</i> is a comma separated list of families optionally terminated by a comma, <i>style-options</i> is a whitespace separated list of words where each <i>word</i> describes one of style, variant, weight, or stretch, and <i>size</i> is a decimal number for size in points, e.g. &quot;Courier,Monospace Bold Italic 10&quot;.</dd></dl>
<dl> 
<dt><b>-o, --output=file</b></dt> 
<dd>Output file. Default is <b>stdout</b>. Output format is set based on <i>file</i>'s extension when --format is not provided.</dd> 
<dt><b>--rtl</b></dt> 
<dd>Do right-to-left (RTL) text layout and align text to the right. Text direction is detected automatically. Use this option for explicit RTL layout and right alignment.</dd> 
<dt><b>--justify</b></dt> 
<dd>Justify the layout. Stretch complete lines to fill the entire width.</dd> 
<dt><b>--wrap=wm</b></dt> 
<dd>Use line wrapping mode <i>wm</i>. Default is <b>word-char</b>.</dd>
<dd> <p><b>word</b></p> </dd></dl>
<p>Wrap lines at word boundaries</p>
<dl> 
 
<dd> <p><b>char</b></p> </dd>
</dl>
<p>Wrap lines at character boundaries</p>
<dl> 
 
<dd> <p><b>word-char</b></p> </dd>
</dl>
<p>Wrap lines at word boundaries, but fall back to character boundaries if there is not enough space for a full word</p>
<dl> 
<dt><b>--show-wrap</b></dt> 
<dd>Mark wrapped lines with special characters.</dd> 
<dt><b>--paper=ps</b></dt> 
<dd>Choose paper size. Accepted paper sizes are 'legal', 'letter', 'A3' and 'A4'. Default is <b>A4</b>.</dd> 
<dt><b>--gravity=gr</b></dt> 
<dd>Set base glyph orientation. Default is <b>auto</b>.</dd>
<dd> <p><b>south</b></p> </dd></dl>
<p>Glyphs stand upright</p>
<dl> 
 
<dd> <p><b>east</b></p> </dd>
</dl>
<p>Glyphs are rotated 90 degrees clockwise</p>
<dl> 
 
<dd> <p><b>north</b></p> </dd>
</dl>
<p>Glyphs are upside-down</p>
<dl> 
 
<dd> <p><b>west</b></p> </dd>
</dl>
<p>Glyphs are rotated 90 degrees counter-clockwise</p>
<dl> 
 
<dd> <p><b>auto</b></p> </dd>
</dl>
<p>Gravity is resolved from the context</p>

<dl> 
<dt><b>--gravity-hint=gh</b></dt> 
<dd>Set how horizontal scripts behave in a vertical context. Default is <b>natural</b>.</dd>
<dd> <p><b>natural</b></p> </dd></dl>
<p>Scripts will take their natural gravity based on the base gravity and the script</p>
<dl> 
 
<dd> <p><b>strong</b></p> </dd>
</dl>
<p>Always use the base gravity, regardless of the script</p>
<dl> 
 
<dd> <p><b>line</b></p> </dd>
</dl>
<p>For scripts not in their natural direction (e.g. Latin in East gravity), choose per-script gravity such that every script respects the line progression. This means, Latin and Arabic will take opposite gravities and both flow top-to-bottom for example.</p>
<dl> 
<dt><b>--format=fmt</b></dt> 
<dd>Choose output format. Default is <b>ps</b>.</dd>
<dd> <p><b>ps</b></p> </dd></dl>
<p>PostScript</p>
<dl> 
 
<dd> <p><b>pdf</b></p> </dd>
</dl>
<p>Portable Document Format</p>
<dl> 
 
<dd> <p><b>svg</b></p> </dd>
</dl>
<p>Scalable Vector Graphics</p>
<dl> 
<dt><b>Postscript points</b></dt> 
<dd>Each postscript point equals to 1/72 of an inch. 36 points are 1/2 of an inch.</dd> 
<dt><b>--bottom-margin=bm</b></dt> 
<dd>Set bottom margin. Default is 36 postscript points.</dd> 
<dt><b>--top-margin=tm</b></dt> 
<dd>Set top margin. Default is 36 postscript points.</dd> 
<dt><b>--left-margin=lm</b></dt> 
<dd>Set left margin. Default is 36 postscript points.</dd> 
<dt><b>--right-margin=rm</b></dt> 
<dd>Set right margin. Default is 36 postscript points.</dd> 
<dt><b>--gutter-width=gw</b></dt> 
<dd>Set gutter width. Default is 40 postscript points.</dd> 
<dt><b>--header</b></dt> 
<dd>Draw page header with document name, date and page number for each page. Header is not printed by default.</dd> 
<dt><b>--header-left=fmt</b></dt> 
<dd>Sets the formatting for the left side of the header. See FORMAT for an explanation of the header and footer formatting. Default is the current localized date.</dd> 
<dt><b>--header-center=fmt</b></dt> 
<dd>Sets the formatting for the center of the header. See FORMAT for an explanation of the header and footer formatting. Default is the filename.</dd> 
<dt><b>--header-right=fmt</b></dt> 
<dd>Sets the formatting for the center of the header. See FORMAT for an explanation of the header and footer formatting. Default is the Page number.</dd> 
<dt><b>--footer</b></dt> 
<dd>Draw page footer with document name, date and page number for each page. Footer is not printed by default.</dd> 
<dt><b>--footer-left=fmt</b></dt> 
<dd>Sets the formatting for the left side of the footer. See FORMAT for an explanation of the footer and footer formatting. The default formatting is an empty string.</dd> 
<dt><b>--footer-center=fmt</b></dt> 
<dd>Sets the formatting for the center of the footer. See FORMAT for an explanation of the footer and footer formatting. The default formatting is an empty string.</dd> 
<dt><b>--footer-right=fmt</b></dt> 
<dd>Sets the formatting for the center of the footer. See FORMAT for an explanation of the footer and footer formatting. The default formatting is an empty string.</dd> 
<dt><b>--title=&quot;text&quot;</b></dt> 
<dd>Use <i>text</i> as the title string for page header. By default the input filename or &quot;stdin&quot; is used.</dd> 
<dt><b>--markup</b></dt> 
<dd>Interpret input as pango markup. Pango Text Attribute Markup Language allows marking parts of the text with tags defining additional attributes such as font face, size, weight, colors or text decoration such as underline or strikethrough.</dd> 
<dt><b>--encoding=enc</b></dt> 
<dd>Assume encoding of the input text is <i>enc</i>. By default the encoding of the current locale is used (e.g. UTF-8).</dd> 
<dt><b>--lpi=lines</b></dt> 
<dd>Set number of lines per inch. This determines the line spacing.</dd> 
<dt><b>--cpi=chars</b></dt> 
<dd>Set number of characters per inch. This is an alternative method of specifying the font size.</dd> 
<dt><b>--g-fatal-warnings</b></dt> 
<dd>Make all glib warnings fatal.  </dd>
</dl> <h2>EXIT STATUS</h2>
<p>The following exit values are returned:</p>
<p><b>0</b></p>
<p>Successful completion.</p>
<p><b>1</b></p>
<p>An error occurred.</p>
 <h2>HEADER AND FOOTER FORMATTING</h2>
<p>The header and footers may be formatted by a mini language based on the python f-strings. Text outside of squiggly brackets are entered literally in the output. Text inside squiggly brackets contain one of the following predefined list of variables:</p>

<dl> 
 
<dd> <p><b>now</b></p> </dd>
</dl>
<p>The current time</p>
<dl> 
 
<dd> <p><b>mtime</b></p> </dd>
</dl>
<p>The modification time of the file being printed</p>
<dl> 
 
<dd> <p><b>page_idx</b></p> </dd>
</dl>
<p>The page index of the page</p>
<dl> 
 
<dd> <p><b>num_pages</b></p> </dd>
</dl>
<p>The total number of pages in the document</p>
<dl> 
 
<dd> <p><b>filename</b></p> </dd>
</dl>
<p>The filename (basename) of the document</p>
<dl> 
 
<dd> <p><b>path</b></p> </dd>
</dl>
<p>The full path of the document</p>
 <h2>EXAMPLES</h2>
<p><b>Example 1</b> Printing UTF-8 text file</p>
<p>The following command can be used to print a file in any of the UTF-8 based locales if the file is in UTF-8 or compatible codeset.</p>

<pre>$ <b>paps en_US_UTF-8.txt</b></pre><p>By default paps will print PostScript rendering to standard output. Send the output to a printer using <b>lp</b></p>

<pre>$ <b>paps en_US_UTF-8.txt | lp</b></pre><p>or to a file using redirection or the <b>-o</b> option</p>

<pre>$ <b>paps en_US_UTF-8.txt &gt; out.ps</b>
$ <b>paps -o out.ps en_US_UTF-8.txt</b></pre>

<p><b>Example 2</b> Specify encoding</p>
<p>To print a file in specific encoding regardless of the current locale setting use the --encoding option. An example for Japanese EUC encoded input file:</p>

<pre>$ <b>paps --encoding eucjp ja_JP_eucjp.txt &gt; out.ps</b></pre><p>paps will still use current locale setting to prioritize the available fonts for current language.</p>

<p><b>Example 3</b> Specify locale</p>
<p>Override the <b>LC_ALL</b> environment variable to run paps in a different locale.</p>

<pre>$ <b>LC_ALL=ja_JP.eucjp paps ja_JP_eucjp.txt &gt; out.ps</b></pre><p>Here paps will assume the input is in Japanese EUC encoding and will use Japanese eucjp locale to render the output. If --header is added, the date is printed in Japanese.</p>

<p><b>Example 4</b> Change the header and footer</p>
<p>Override the header and the footer to show only the page in the middle of the footer.</p>

<pre>$ <b>paps --separation-lines -o /tmp/foo.pdf --header --header-left='' \</b>
<b> --header-center='{path}' --header-right='' --footer \</b>
<b> --footer-left='Printed {now:%c}' \</b>
<b> --footer-right='Page {page_idx}/{num_pages}' \</b>
<b> `pwd`/paps.ccx</b></pre><p>Here paps will assume the input is in Japanese EUC encoding and will use Japanese eucjp locale to render the output. If --header is added, the date is printed in Japanese.</p>
 <h2>ENVIRONMENT VARIABLES</h2>
<p><b>paps</b> uses locale environment variables to determine its behavior. The following categories are used:</p>
<p><b>LC_CTYPE</b></p>
<p>to assume the encoding of the input. This can be overridden by --encoding.</p>
<p><b>LC_TIME</b></p>
<p>to format the date for header.</p>
<p>Font selection is also affected by current locale. Example 3 describes how to run paps in a different locale.</p>
 <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/1-fc-match/">fc-match</a></b>(1), <b>setlocale</b>(3C)</p>
 <h2>AUTHOR</h2>
<p>paps was written by Dov Grobgeld &lt;dov.grobgeld@gmail.com&gt;.</p>
<p>This manual page was written by Lior Kaplan &lt;kaplan@debian.org&gt;, for the Debian project (but may be used by others).</p>
