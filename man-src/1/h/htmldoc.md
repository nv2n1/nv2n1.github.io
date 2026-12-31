---

title: "htmldoc(1)"
name: "htmldoc"
section: "1"
letter: "h"
url: "/docs/linux/man/1-htmldoc/"
description: "htmldoc – convert html source files into html, postscript, or pdf."
---

<p>htmldoc – convert html source files into html, postscript, or pdf.</p> <h2>SYNOPSIS</h2>
<p>htmldoc [options] filename1.{html,md} [ ... filenameN.{html,md} ]</p><p>htmldoc [options] -</p><p>htmldoc [filename.book]</p><h2>DESCRIPTION</h2>
<p><b><a href="/docs/linux/man/1-htmldoc/">Htmldoc</a></b>(1) converts HTML and Markdown source files into indexed HTML, PostScript, or Portable Document Format (PDF) files that can be viewed online or printed. With no options a HTML document is produced on stdout.</p>
<p>The second form of <b>htmldoc</b> reads HTML source from stdin, which allows you to use <b>htmldoc</b> as a filter.</p>
<p>The third form of <b>htmldoc</b> launches a graphical interface that allows you to change options and generate documents interactively.</p> <h2>COMMON MISTAKES</h2>
<p>There are two types of HTML files - structured documents using headings (H1, H2, etc.) which <b>htmldoc</b> calls &quot;books&quot;, and unstructured documents that do not use headings which <b>htmldoc</b> calls &quot;web pages&quot;.</p>
<p>A very common mistake is to try converting a web page using:</p>
<pre>    htmldoc -f filename.pdf filename.html</pre><p>which will likely produce a PDF file with no pages. To convert web page files you <b>must</b> use the <i>--webpage</i> or <i>--continuous</i> options at the command-line or choose <i>Web Page</i> or <i>Continuous</i> in the input tab of the GUI.</p><h2>OPTIONS</h2>
<p>The following command-line options are supported by <b>htmldoc</b>:</p>
<dl> 
<dt><b>--batch</b><i> filename.book</i></dt> 
<dd>Generates the specified book file without opening the GUI.</dd> 
<dt><b>--bodycolor</b><i> color</i></dt> 
<dd>Specifies the background color for all pages.</dd> 
<dt><b>--bodyfont</b><i> {courier,helvetica,monospace,sans,serif,times}</i></dt> 
 
<dt><b>--textfont</b><i> {courier,helvetica,monospace,sans,serif,times}</i></dt> 
<dd>Specifies the default typeface for all normal text.</dd> 
<dt><b>--bodyimage</b><i> filename</i></dt> 
<dd>Specifies the background image that is tiled on all pages.</dd> 
<dt><b>--book</b></dt> 
<dd>Specifies that the HTML sources are structured (headings, chapters, etc.)</dd> 
<dt><b>--bottom</b><i> margin</i></dt> 
<dd>Specifies the bottom margin in points (no suffix or ##pt), inches (##in), centimeters (##cm), or millimeters (##mm).</dd> 
<dt><b>--charset</b><i> {cp-nnnn,iso-8859-1,...,iso-8859-15,utf-8}</i></dt> 
<dd>Specifies the character set to use for the output. Note: UTF-8 support is limited to the first 128 Unicode characters that are found in the input.</dd> 
<dt><b>--color</b></dt> 
<dd>Specifies that PostScript or PDF output should be in color.</dd> 
<dt><b>--continuous</b></dt> 
<dd>Specifies that the HTML sources are unstructured (plain web pages.) No page breaks are inserted between each file or URL in the output.</dd> 
<dt><b>--datadir</b><i> directory</i></dt> 
<dd>Specifies the location of the <b>htmldoc</b> data files, usually <i>/usr/share/htmldoc</i> or <i>C:/Program Files/HTMLDOC.</i></dd> 
<dt><b>--duplex</b></dt> 
<dd>Specifies that the output should be formatted for double-sided printing.</dd> 
<dt><b>--effectduration</b><i> {0.1...10.0}</i></dt> 
<dd>Specifies the duration in seconds of PDF page transition effects.</dd> 
<dt><b>--embedfonts</b></dt> 
<dd>Specifies that fonts should be embedded in PDF and PostScript output.</dd> 
<dt><b>--encryption</b></dt> 
<dd>Enables encryption of PDF files.</dd> 
<dt><b>--fontsize</b><i> size</i></dt> 
<dd>Specifies the default font size for body text.</dd> 
<dt><b>--fontspacing</b><i> spacing</i></dt> 
<dd>Specifies the default line spacing for body text. The line spacing is a multiplier for the font size, so a value of 1.2 will provide an additional 20% of space between the lines.</dd> 
<dt><b>--footer</b><i> fff</i></dt> 
<dd>Sets the page footer to use on body pages. See the <b>HEADERS/FOOTERS FORMATS</b> section below.</dd> 
<dt><b>--format</b><i> format</i></dt> 
 
<dt><b>-t</b><i> format</i></dt> 
<dd>Specifies the output format: epub, html, htmlsep (separate HTML files for each heading in the table-of-contents), ps or ps2 (PostScript Level 2), ps1 (PostScript Level 1), ps3 (PostScript Level 3), pdf11 (PDF 1.1/Acrobat 2.0), pdf12 (PDF 1.2/Acrobat 3.0), pdf or pdf13 (PDF 1.3/Acrobat 4.0), or pdf14 (PDF 1.4/Acrobat 5.0).</dd> 
<dt><b>--gray</b></dt> 
<dd>Specifies that PostScript or PDF output should be grayscale.</dd> 
<dt><b>--header</b><i> fff</i></dt> 
<dd>Sets the page header to use on body pages. See the <b>HEADERS/FOOTERS FORMATS</b> section below.</dd> 
<dt><b>--header1</b><i> fff</i></dt> 
<dd>Sets the page header to use on the first body/chapter page. See the <b>HEADERS/FOOTERS FORMATS</b> section below.</dd> 
<dt><b>--headfootfont</b><i> font</i></dt> 
<dd>Sets the font to use on headers and footers.</dd> 
<dt><b>--headfootsize</b><i> size</i></dt> 
<dd>Sets the size of the font to use on headers and footers.</dd> 
<dt><b>--headingfont</b><i> typeface</i></dt> 
<dd>Sets the typeface to use for headings.</dd> 
<dt><b>--help</b></dt> 
<dd>Displays a summary of command-line options.</dd> 
<dt><b>--helpdir</b><i> directory</i></dt> 
<dd>Specifies the location of the <b>htmldoc</b> online help files, usually <i>/usr/share/doc/htmldoc</i> or <i>C:/Program Files/HTMLDOC/DOC.</i></dd> 
<dt><b>--hfimageN</b><i> filename</i></dt> 
<dd>Specifies an image (numbered from 1 to 10) to be used in the header or footer in a PostScript or PDF document.</dd> 
<dt><b>--jpeg</b><i>[=quality]</i></dt> 
<dd>Sets the JPEG compression level to use for large images. A value of 0 disables JPEG compression.</dd> 
<dt><b>--left</b><i> margin</i></dt> 
<dd>Specifies the left margin in points (no suffix or ##pt), inches (##in), centimeters (##cm), or millimeters (##mm).</dd> 
<dt><b>--letterhead</b><i> filename</i></dt> 
<dd>Specifies an image to be used as a letterhead in the header or footer in a PostScript or PDF document. Note that you need to use the <i>--header, --header1,</i> and/or <i>--footer</i> options with the <i>L</i> parameter or use the corresponding HTML page comments to display the letterhead image in the header or footer.</dd> 
<dt><b>--linkcolor</b><i> color</i></dt> 
<dd>Sets the color of links.</dd> 
<dt><b>--links</b></dt> 
<dd>Enables generation of links in PDF files (default).</dd> 
<dt><b>--linkstyle</b><i> {plain,underline}</i></dt> 
<dd>Sets the style of links.</dd> 
<dt><b>--logoimage</b><i> filename</i></dt> 
<dd>Specifies an image to be used as a logo in the header or footer in a PostScript or PDF document, and in the navigation bar of a HTML document. Note that you need to use the <i>--header, --header1,</i> and/or <i>--footer</i> options with the <i>l</i> parameter or use the corresponding HTML page comments to display the logo image in the header or footer.</dd> 
<dt><b>--no-compression</b></dt> 
<dd>Disables compression of PostScript or PDF files.</dd> 
<dt><b>--no-duplex</b></dt> 
<dd>Disables double-sided printing.</dd> 
<dt><b>--no-embedfonts</b></dt> 
<dd>Specifies that fonts should not be embedded in PDF and PostScript output.</dd> 
<dt><b>--no-encryption</b></dt> 
<dd>Disables document encryption.</dd> 
<dt><b>--no-jpeg</b></dt> 
<dd>Disables JPEG compression of large images.</dd> 
<dt><b>--no-links</b></dt> 
<dd>Disables generation of links in a PDF document.</dd> 
<dt><b>--no-numbered</b></dt> 
<dd>Disables automatic heading numbering.</dd> 
<dt><b>--no-pscommands</b></dt> 
<dd>Disables generation of PostScript setpagedevice commands.</dd> 
<dt><b>--no-strict</b></dt> 
<dd>Disables strict HTML input checking.</dd> 
<dt><b>--no-title</b></dt> 
<dd>Disables generation of a title page.</dd> 
<dt><b>--no-toc</b></dt> 
<dd>Disables generation of a table of contents.</dd> 
<dt><b>--numbered</b></dt> 
<dd>Numbers all headings in a document.</dd> 
<dt><b>--nup</b><i> pages</i></dt> 
<dd>Sets the number of pages that are placed on each output page. Valid values are 1, 2, 4, 6, 9, and 16.</dd> 
<dt><b>--outdir</b><i> directory</i></dt> 
 
<dt><b>-d</b><i> directory</i></dt> 
<dd>Specifies that output should be sent to a directory in multiple files. (Not compatible with PDF output)</dd> 
<dt><b>--outfile</b><i> filename</i></dt> 
 
<dt><b>-f</b><i> filename</i></dt> 
<dd>Specifies that output should be sent to a single file.</dd> 
<dt><b>--owner-password</b><i> password</i></dt> 
<dd>Sets the owner password for encrypted PDF files.</dd> 
<dt><b>--pageduration</b><i> I{1.0...60.0}</i></dt> 
<dd>Sets the view duration of a page in a PDF document.</dd> 
<dt><b>--pageeffect</b><i> effect</i></dt> 
<dd>Specifies the page transition effect for all pages; this attribute is ignored by all Adobe PDF viewers.</dd> 
<dt><b>--pagelayout</b><i> {single,one,twoleft,tworight}</i></dt> 
<dd>Specifies the initial layout of pages for a PDF file.</dd> 
<dt><b>--pagemode</b><i> {document,outlines,fullscreen}</i></dt> 
<dd>Specifies the initial viewing mode for a PDF file.</dd> 
<dt><b>--path</b><i></i></dt> 
<dd>Specifies a search path for files in a document.</dd> 
<dt><b>--permissions</b><i> permission[,permission,...]</i></dt> 
<dd>Specifies document permissions for encrypted PDF files. The following permissions are understood: all, none, annotate, no-annotate, copy, no-copy, modify, no-modify, print, and no-print. Separate multiple permissions with commas.</dd> 
<dt><b>--pre-indent</b><i> distance</i></dt> 
<dd>Specifies the indentation of pre-formatted text in points (no suffix or ##pt), inches (##in), centimeters (##cm), or millimeters (##mm).</dd> 
<dt><b>--pscommands</b></dt> 
<dd>Specifies that PostScript setpagedevice commands should be included in the output.</dd> 
<dt><b>--quiet</b></dt> 
<dd>Suppresses all messages, even error messages.</dd> 
<dt><b>--referer</b><i> url</i></dt> 
<dd>Specifies the URL that is passed in the Referer: field of HTTP requests.</dd> 
<dt><b>--right</b><i> margin</i></dt> 
<dd>Specifies the right margin in points (no suffix or ##pt), inches (##in), centimeters (##cm), or millimeters (##mm).</dd> 
<dt><b>--size</b><i> pagesize</i></dt> 
<dd>Specifies the page size using a standard name or in points (no suffix or ##x##pt), inches (##x##in), centimeters (##x##cm), or millimeters (##x##mm). The standard sizes that are currently recognized are &quot;letter&quot; (8.5x11in), &quot;legal&quot; (8.5x14in), &quot;a4&quot; (210x297mm), and &quot;universal&quot; (8.27x11in).</dd> 
<dt><b>--strict</b></dt> 
<dd>Enables strict HTML input checking.</dd> 
<dt><b>--textcolor</b><i> color</i></dt> 
<dd>Specifies the default color of all text.</dd> 
<dt><b>--title</b></dt> 
<dd>Enables the generation of a title page.</dd> 
<dt><b>--titlefile</b><i> filename</i></dt> 
 
<dt><b>--titleimage</b><i> filename</i></dt> 
<dd>Specifies the file to use for the title page. If the file is an image then the title page is automatically generated using the document meta data and title image.</dd> 
<dt><b>--tocfooter</b><i> fff</i></dt> 
<dd>Sets the page footer to use on table-of-contents pages. See the <b>HEADERS/FOOTERS FORMATS</b> section below.</dd> 
<dt><b>--tocheader</b><i> fff</i></dt> 
<dd>Sets the page header to use on table-of-contents pages. See the <b>HEADERS/FOOTERS FORMATS</b> section below.</dd> 
<dt><b>--toclevels</b><i> levels</i></dt> 
<dd>Sets the number of levels in the table-of-contents.</dd> 
<dt><b>--toctitle</b><i> string</i></dt> 
<dd>Sets the title for the table-of-contents.</dd> 
<dt><b>--top</b><i> margin</i></dt> 
<dd>Specifies the top margin in points (no suffix or ##pt), inches (##in), centimeters (##cm), or millimeters (##mm).</dd> 
<dt><b>--user-password</b><i> password</i></dt> 
<dd>Specifies the user password for encryption of PDF files.</dd> 
<dt><b>--verbose</b></dt> 
 
<dt><b>-v</b></dt> 
<dd>Provides verbose messages.</dd> 
<dt><b>--version</b></dt> 
<dd>Displays the current version number.</dd> 
<dt><b>--webpage</b></dt> 
<dd>Specifies that the HTML sources are unstructured (plain web pages.) A page break is inserted between each file or URL in the output.</dd>
</dl> <h2>EXIT STATUS</h2>
<p><b>Htmldoc</b> returns a non-zero exit status if any errors are seen, zero otherwise.</p> <h2>HEADER/FOOTER FORMATS</h2>
<p>The header and footer of each page can contain up to three preformatted values. These values are specified using a single character for the left, middle, and right of the page, resulting in the <i>fff</i> notation shown previously.</p>
<p>Each character can be one of the following:</p>
<dl> 
<dt><b>.</b></dt> 
<dd>blank</dd> 
<dt><b>/</b></dt> 
<dd>n/N arabic page numbers (1/3, 2/3, 3/3)</dd> 
<dt><b>:</b></dt> 
<dd>c/C arabic chapter page numbers (1/2, 2/2, 1/4, 2/4, ...)</dd> 
<dt><b>1</b></dt> 
<dd>arabic numbers (1, 2, 3, ...)</dd> 
<dt><b>a</b></dt> 
<dd>lowercase letters</dd> 
<dt><b>A</b></dt> 
<dd>uppercase letters</dd> 
<dt><b>c</b></dt> 
<dd>current chapter heading</dd> 
<dt><b>C</b></dt> 
<dd>current chapter page number (arabic)</dd> 
<dt><b>d</b></dt> 
<dd>current date</dd> 
<dt><b>D</b></dt> 
<dd>current date and time</dd> 
<dt><b>h</b></dt> 
<dd>current heading</dd> 
<dt><b>i</b></dt> 
<dd>lowercase roman numerals</dd> 
<dt><b>I</b></dt> 
<dd>uppercase roman numerals</dd> 
<dt><b>l</b></dt> 
<dd>logo image</dd> 
<dt><b>L</b></dt> 
<dd>logo image as letterhead - the image is inserted at its maximum size</dd> 
<dt><b>t</b></dt> 
<dd>title text</dd> 
<dt><b>T</b></dt> 
<dd>current time</dd> 
<dt><b>u</b></dt> 
<dd>current filename or URL  </dd>
</dl> <h2>EXIT STATUS</h2>
<p><b>Htmldoc</b> exits with the number of errors that have occurred.</p>
 <h2>ENVIRONMENT</h2>
<p><b>Htmldoc</b> looks for several environment variables which can override the default directories, display additional debugging information, and disable CGI mode:</p>
<dl> 
<dt><b>HTMLDOC_DATA</b></dt> 
<dd>This environment variable specifies the location of <b>htmldoc</b>'s data and fonts directories, normally /usr/share/htmldoc or C:/Program Files/HTMLDOC.</dd> 
<dt><b>HTMLDOC_DEBUG</b></dt> 
<dd>This environment variable enables debugging information that is sent to stderr. The value is a list of any of the following keywords separated by spaces: &quot;all&quot;, &quot;links&quot;, &quot;memory&quot;, &quot;remotebytes&quot;, &quot;table&quot;, &quot;tempfiles&quot;, and/or &quot;timing&quot;.</dd> 
<dt><b>HTMLDOC_HELP</b></dt> 
<dd>This environment variable specifies the location of <b>htmldoc</b>'s documentation directory, normally /usr/share/doc/htmldoc or C:/Program Files/HTMLDOC/doc.</dd> 
<dt><b>HTMLDOC_NOCGI</b></dt> 
<dd>This environment variable, when set (the value doesn't matter), disables CGI mode. It is most useful for using <b>htmldoc</b> on a web server from a scripting language or invocation from a program.</dd>
</dl> <h2>EXAMPLES</h2>
<p>Create a PDF file from a web site:</p>
<pre>    htmldoc --webpage -f example.pdf http://www.example.com/</pre>
<p>Create a PostScript book from a directory of HTML files</p>
<pre>    htmldoc --book -f example.pdf *.html</pre> <h2>SEE ALSO</h2>
<p>HTMLDOC Users Manual</p>
<p>https://www.msweet.org/htmldoc</p> <h2>AUTHOR</h2>
<p>Michael R Sweet</p> <h2>LEGAL STUFF</h2>
<p>HTMLDOC is copyright © 1997-2025 by Michael R Sweet.</p>
<p>This program is free software; you can redistribute it and/or modify it under the terms of the GNU General Public License version 2 as published by the Free Software Foundation.</p>
<p>This program is distributed in the hope that it will be useful, but WITHOUT ANY WARRANTY; without even the implied warranty of MERCHANTABILITY or FITNESS FOR A PARTICULAR PURPOSE. See the GNU General Public License for more details.</p>
<p>You should have received a copy of the GNU General Public License along with this program; if not, write to the Free Software Foundation, Inc., 59 Temple Place, Suite 330, Boston, MA 02111-1307 USA.</p>
