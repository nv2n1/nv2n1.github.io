---

title: "html2markdown(1)"
name: "html2markdown"
section: "1"
letter: "h"
url: "/docs/linux/man/1-html2markdown/"
description: "html2markdown – converts a page of HTML into markdown."
---

<p>html2markdown – converts a page of HTML into markdown.</p> <h2>SYNOPSIS</h2>
<pre><code>html2markdown [options...] [(filename|url) [encoding]]</code></pre><h2>DESCRIPTION</h2>
<p><b>html2markdown</b> downloads the specified HTML page, and converts it to text marked up with markdown. The source HTML page may be a local file or remote URL. If not specified, it will be read from standard input. The output is printed to standard output.</p>
<p>If an <i>encoding</i> is specified, it will override any encoding information provided by the HTTP Server. When not specified, <b>python-feedparser</b> (if available) will be used to determine the source encoding. If not available, or when reading local files, the encoding is assumed to be UTF-8.</p> <h2>OPTIONS</h2>
<dl> 
<dt><b>--default-image-alt</b>=<i>TEXT</i></dt> 
<dd>The default alt string for images with missing ones.</dd> 
<dt><b>--pad-tables</b></dt> 
<dd>Pad the cells to equal column width in tables.</dd> 
<dt><b>--no-wrap-links</b></dt> 
<dd>Don't wrap long links.</dd> 
<dt><b>--wrap-list-items</b></dt> 
<dd>Wrap long list items.</dd> 
<dt><b>--wrap-tables</b></dt> 
<dd>Wrap long table rows.</dd> 
<dt><b>--ignore-emphasis</b></dt> 
<dd>Don't include any formatting for emphasis.</dd> 
<dt><b>--reference-links</b></dt> 
<dd>Use reference style links instead of in-line links.</dd> 
<dt><b>--ignore-links</b></dt> 
<dd>Don't include any formatting for links.</dd> 
<dt><b>--ignore-mailto-links</b></dt> 
<dd>Don't include any formatting for mailto: links.</dd> 
<dt><b>--protect-links</b></dt> 
<dd>Protect links from line breaks surrounding them with angle brackets.</dd> 
<dt><b>--ignore-images</b></dt> 
<dd>Don't include any formatting for images.</dd> 
<dt><b>--images-as-html</b></dt> 
<dd>Always write image tags as row html; preserves <i>height</i>, <i>width</i> and <i>alt</i> if possible.</dd> 
<dt><b>--images-to-alt</b></dt> 
<dd>Discard image data, only keep alt text.</dd> 
<dt><b>--images-with-size</b></dt> 
<dd>Write image tags with height and width attrs as raw html to retain dimensions.</dd> 
<dt><b>-g</b>, <b>--google-doc</b></dt> 
<dd>Convert an html-exported Google Document.</dd> 
<dt><b>-d</b>, <b>--dash-unordered-list</b></dt> 
<dd>Use a dash rather than a star for unordered list items.</dd> 
<dt><b>-e</b>, <b>--asterisk-emphasis</b></dt> 
<dd>Use an asterisk rather than an underscore for emphasized text.</dd> 
<dt><b>-b</b> <i>BODY_WIDTH</i>, <b>--body-width</b>=<i>BODY_WIDTH</i></dt> 
<dd>Number of characters per output line, <b>0</b> for no wrap.</dd> 
<dt><b>-i</b> <i>LIST_INDENT</i>, <b>--google-list-indent</b>=<i>LIST_INDENT</i></dt> 
<dd>Number of pixels Google indents nested lists.</dd> 
<dt><b>-s</b>, <b>--hide-strikethrough</b></dt> 
<dd>Hide strike-through text. Only relevant when <b>-g</b> is specified as well.</dd> 
<dt><b>--escape-all</b></dt> 
<dd>Escape all special characters. Output is less readable, but avoids corner case formatting issues.</dd> 
<dt><b>--bypass-tables</b></dt> 
<dd>Format tables in HTML rather than Markdown syntax.</dd> 
<dt><b>--ignore-tables</b></dt> 
<dd>Ignore table-related tags (table, th, td, tr) while keeping rows.</dd> 
<dt><b>--single-line-break</b></dt> 
<dd>Use a single line break after a block element rather than two line breaks. <b>NOTE:</b> Requires <b>--body-width</b>=<b>0</b>.</dd> 
<dt><b>--unicode-snob</b></dt> 
<dd>Use unicode throughout document.</dd> 
<dt><b>--no-automatic-links</b></dt> 
<dd>Do not use automatic links wherever applicable.</dd> 
<dt><b>--no-skip-internal-links</b></dt> 
<dd>Do not skip internal links.</dd> 
<dt><b>--links-after-para</b></dt> 
<dd>Put links after each paragraph instead of document.</dd> 
<dt><b>--mark-code</b></dt> 
<dd>Mark program code blocks with <b>[code]</b><i>...</i><b>[/code]</b>.</dd> 
<dt><b>--decode-errors</b>=<i>DECODE_ERRORS</i></dt> 
<dd>What to do in case of decode errors. <b>ignore</b>, <b>strict</b>, and <b>replace</b> are acceptable values.</dd> 
<dt><b>--open-quote</b>=<i>CHAR</i></dt> 
<dd>The character used to open quotes.</dd> 
<dt><b>--close-quote</b>=<i>CHAR</i></dt> 
<dd>The character used to clone quotes.</dd> 
<dt><b>--include-sup-sub</b></dt> 
<dd>Include the sup and sub tags.</dd> 
<dt><b>--version</b></dt> 
<dd>Show program's version number and exit.</dd> 
<dt><b>-h</b>, <b>--help</b></dt> 
<dd>Show a help message and exit.  </dd>
</dl> <h2>AUTHOR</h2>
<p>This manpage was written for Debian, by Stefano Rivera &lt;stefanor@debian.org&gt;.</p>
