---

title: "html2ps(1)"
name: "html2ps"
section: "1"
letter: "h"
url: "/docs/linux/man/1-html2ps/"
description: "html2ps – convert HTML to PostScript"
---

<p>html2ps – convert HTML to PostScript</p> <h2>SYNOPSIS</h2>
<pre><code>html2ps [ -2cdDFghHLnORtTuUv ] [ -b URL ] [ -C string ] [ -e encoding ] [ -f file[:file[:...]] ] [ -i num ] [ -k file ] [ -l lang ] [ -m num ] [ -M num ] [ -N num ] [ -o file ] [ -r path ] [ -s num ] [ -S string ] [ -W string ] [ -x num ] [ URL|file ]</code></pre><h2>DESCRIPTION</h2>
<p>The program <b>html2ps</b> converts HTML to PostScript. The HTML code can be retrieved from one or more URL:s or local files, specified as parameters on the command line. If no parameter is given, html2ps reads from standard input.</p>
<p>Note: To avoid unnecessary network traffic, one can rebuild an already generated PostScript file with new options. This is done by running html2ps with the new options, and with the old PostScript file as input (not applicable for all options).</p> <h2>OPTIONS</h2>
<p>All options have a short (case sensitive), and a long (case insensitive) form.</p>
<dl> 
<dt><b>-2 --twoup</b></dt> 
<dd>Two column (2-up) output. The default is one column per page.</dd> 
<dt><b>-b <i>URL</i> --base <i>URL</i></b></dt> 
<dd>Use <i>URL</i> as a base to expand relative references for in-line images. This is useful if you have downloaded a document to a local file. The <i>URL</i> should then be the <i>URL</i> of the original document.</dd> 
<dt><b>-c --check</b></dt> 
<dd>Check the syntax of the HTML file (using an external syntax checker). The default is to not make a syntax check.</dd> 
<dt><b>-C <i>string</i> --toc <i>string</i></b></dt> 
<dd>Generate a table of contents (ToC). The value should be a string consisting of one of the letters 'f', 'h', or 't', optionally combined with the letter 'b':</dd>
</dl>
 <dl> 
<dt><b>b</b></dt> 
<dd>The ToC will be printed first. This requires that Ghostscript is installed.</dd> 
<dt><b>f</b></dt> 
<dd>The ToC will be generated from the links in the converted document.</dd> 
<dt><b>h</b></dt> 
<dd>The ToC will be generated from headings and titles in the converted documents. Note that if the document author for some strange reason has chosen to use some other means to represent the headings than the HTML elements H1,...,H6, you are out of luck!</dd> 
<dt><b>t</b></dt> 
<dd>The ToC will be generated from links having the attribute rev=TOC in the converted document.</dd>
</dl> <dl> 
<dt><b>-d --debug</b></dt> 
<dd>Generate debugging information. You should always use this option when reporting problems with html2ps.</dd> 
<dt><b>-D --dsc --DSC</b></dt> 
<dd>Generate DSC compliant PostScript. This requires Ghostscript and can take quite some time to do. Note that a PostScript file generated with this option cannot be used as input to html2ps for reformatting later.</dd> 
<dt><b>-e <i>encoding</i> --encoding <i>encoding</i></b></dt> 
<dd>The document encoding. Currently recognized values are ISO-8859-1, EUC-JP, SHIFT-JIS, and ISO-2022-JP (other EUC-xx encodings may also work). The default is ISO-8859-1.</dd> 
<dt><b>-f <i>file[:file[:...]]</i> --rcfile <i>file[:file[:...]]</i></b></dt> 
<dd>A colon separated list of configuration file names to use instead of the default personal configuration file $HOME/.html2psrc. Definitions made in one file override definitions in previous files (the last file in the list has highest precedence). An empty file name (as in ':file', 'file1::file3', or 'file:') will expand to the default personal file. The environment variable HTML2PSPATH is used to specify the directories where to search for these files. (Note: this is only supposed to be used on the command line, not in a configuration file.)</dd> 
<dt><b>-F --frame</b></dt> 
<dd>Draw a frame around the text on each page. The default is to not draw a frame.</dd> 
<dt><b>-g --grayscale</b></dt> 
<dd>Convert colour images to grayscale images. Note that the PostScript file will be smaller when the images are converted to grayscale. The default is to generate colour images.</dd> 
<dt><b>-h --help</b></dt> 
<dd>Show usage information.</dd> 
<dt><b>-H --hyphenate</b></dt> 
<dd>Hyphenate the text. This requires TeX hyphenation pattern files.</dd> 
<dt><b>-i <i>num</i> --scaleimage <i>num</i></b></dt> 
<dd>Scale in-line images with a factor <i>num</i> The default is 1.</dd> 
<dt><b>-k <i>file</i> --cookie <i>file</i></b></dt> 
<dd>Enable cookie support, using a netscape formatted cookie <i>file</i> (requires libwww-perl).</dd> 
<dt><b>-l <i>lang</i> --language <i>lang</i></b></dt> 
<dd>Specifies the language of the document (overrides an eventual LANG attribute of the BODY element). The language should be given according to RFC1766 (ftp://ftp.nordu.net/rfc/rfc1766.txt) and ISO 639 (http://www.w3.org/WAI/ER/IG/ert/iso639.htm).</dd> 
<dt><b>-L --landscape</b></dt> 
<dd>Generate code for printing in landscape mode. The default is portrait mode.</dd> 
<dt><b>-m <i>num</i> --scalemath <i>num</i></b></dt> 
<dd>Scale mathematical formulas with a factor <i>num</i> The default is 1.</dd> 
<dt><b>-M <i>num</i> --mainchapter <i>num</i></b></dt> 
<dd>Specifies the start number for automatic numbering of headings (by setting the seq-number parameter), the default is 1.</dd> 
<dt><b>-n --number</b></dt> 
<dd>Insert page numbers. The default is to not number the pages.</dd> 
<dt><b>-N <i>num</i> --startno <i>num</i></b></dt> 
<dd>Specifies the starting page number, the default is 1.</dd> 
<dt><b>-o <i>file</i> --output <i>file</i></b></dt> 
<dd>Write the PostScript code to <i>file.</i> The default is to write to standard output.</dd> 
<dt><b>-O --original</b></dt> 
<dd>Use PostScript original images if they exist. For example, if a document contains an image figure.gif, and an encapsulated PostScript file named figure.ps exists in the same directory, that file will be use instead. This only work for documents read as local files. Note: if the PostScript file is large or contains bitmap images, this must be combined with the -D option. In HTML 4.0 this can be achieved in a much better way with:</dd>
</dl> 
<p>&lt;OBJECT data=&quot;figure.ps&quot; type=&quot;application/postscript&quot;&gt;</p>
<p>&lt;OBJECT data=&quot;figure.gif&quot; type=&quot;image/gif&quot;&gt;</p>
<p>&lt;PRE&gt;[Maybe some ASCII art for text browsers]&lt;/PRE&gt;</p>
<p>&lt;/OBJECT&gt;</p>
<p>&lt;/OBJECT&gt;</p> <dl> 
<dt><b>-r <i>path</i> --rootdir <i>path</i></b></dt> 
<dd>When a document is read from a local file, this value specifies a base directory for resolving relative links starting with &quot;/&quot;. Typically, this should be the directory where your web server's home page resides.</dd> 
<dt><b>-R --xref</b></dt> 
<dd>Insert cross references at every link to within the set of converted documents.</dd> 
<dt><b>-s <i>num</i> --scaledoc <i>num</i></b></dt> 
<dd>Scale the entire document with a factor <i>num</i> The default is 1.</dd> 
<dt><b>-S <i>string</i> --style <i>string</i></b></dt> 
<dd>This option complements/overrides definitions made in the configuration files. The <i>string</i> must follow the configuration file syntax. (Note: this is only supposed to be used on the command line, not in a configuration file.)</dd> 
<dt><b>-t --titlepage</b></dt> 
<dd>Generate a title page. The default is to not generate one.</dd> 
<dt><b>-T --text</b></dt> 
<dd>Text mode, ignore images. The default is to include the images.</dd> 
<dt><b>-u --underline</b></dt> 
<dd>Underline text that constitutes a hypertext link. The default is to not underline.</dd> 
<dt><b>-U --colour</b></dt> 
<dd>Produce colour output for text and background, when specified. The default is black text on white background (mnemonic: coloUr ;-).</dd> 
<dt><b>-v --version</b></dt> 
<dd>Print information about the current version of html2ps.</dd> 
<dt><b>-W <i>string</i> --web <i>string</i></b></dt> 
<dd>Process a web of documents by recursively retrieve and convert documents that are referenced with hyperlinks. When dealing with remote documents it will of course be necessary to impose restrictions, to avoid downloading the entire web... The value should be a string consisting of one of the letters 'a', 'b', 'l', 'r', or 's', optionally combined with a combination of the letters 'p', 'L', and a positive integer:</dd>
</dl>
 <dl> 
<dt><b>a</b></dt> 
<dd>Follow all links.</dd> 
<dt><b>b</b></dt> 
<dd>Follow only links to within the same directory, or below, as the start document.</dd> 
<dt><b>l</b></dt> 
<dd>Follow only links specified with &quot;&lt;LINK rel=NEXT&gt;&quot; in the document.</dd> 
<dt><b>p</b></dt> 
<dd>Prompt for each remote document. This mode will automatically be entered after the first 50 documents.</dd> 
<dt><b>r</b></dt> 
<dd>Follow only relative links.</dd> 
<dt><b>s</b></dt> 
<dd>Follow only links to within the same server as the start document.</dd> 
<dt><b>L</b></dt> 
<dd>With this option, the order in which the documents are processed will be: first all top level documents, then the documents linked to from these etc. For example, if the document A has links to B and C, and B has a link to D, the order will be A-B-C-D. By default, each document will be followed by the first document it links to etc; so the default order for the example is A-B-D-C.</dd> 
<dt><b>#</b></dt> 
<dd>A positive integer giving the number of recursive levels. The default is 4 (when the option is present).</dd>
</dl> <dl> 
<dt><b>-x <i>num</i> --duplex <i>num</i></b></dt> 
<dd>Generate postscript code for single or double sided printing. No default, valid values are:</dd>
</dl>
 <dl> 
<dt><b>0</b></dt> 
<dd>Single sided.</dd> 
<dt><b>1</b></dt> 
<dd>Double sided.</dd> 
<dt><b>2</b></dt> 
<dd>Double sided, opposite page reversed (tumble mode).</dd>
</dl> <h2>BUGS</h2>
<p>(This is incomplete.)</p>
<p>The CELLSPACING attribute of the TABLE element is not implemented as described in the specification; instead the value of the CELLPADDING attribute is increased by half the value of CELLSPACING.</p>
<p>Rendering HTML tables well is a non-trivial task. For &quot;real&quot; tables, that is representation of tabular data, html2ps usually generates reasonably good output. When tables are used for layout purposes, the result varies from good to useless. This is because a table cell is never broken across pages. So if a table contains a cell with a lot of content, the entire table may have to be scaled down in size in order to make this cell fit on a single page. Sometimes this may even result in unreadable output.</p>
<p>Page breaks are occasionally done in bad places: for example directly after a (long) heading, and before the last line in a paragraph.</p> <h2>ENVIRONMENT</h2>
<dl> 
<dt>HTML2PSPATH</dt> 
<dd>This variable specifies the directories to search for configuration files. It should be a colon separated list of directory names. Use a dot '.' to denote the current directory. An empty directory name (as in ':dir', 'dir1::dir3', or 'dir:') will expand to the directory where the global configuration file is. The default value is '.:', that is: search the current directory first, and then the global one.  </dd>
</dl> <h2>FILES</h2>
<dl> 
<dt>$HOME/.html2psrc</dt> 
<dd>User configuration file, see <a href="/docs/linux/man/5-html2psrc/">html2psrc</a>(5).</dd>
</dl> <h2>SEE ALSO</h2>
<p><a href="/docs/linux/man/5-html2psrc/">html2psrc</a>(5), <a href="/docs/linux/man/1-perl/">perl</a>(1), <a href="/docs/linux/man/3-setlocale/">setlocale</a>(3), <a href="/docs/linux/man/3-strftime/">strftime</a>(3), weblint(1)</p> <h2>VERSION</h2>
<p>This manpage describes html2ps version 1.0 beta7.</p> <h2>AVAILABILITY</h2>
<p>http://user.it.uu.se/~jan/html2ps.html</p> <h2>AUTHOR</h2>
<p>Jan Karrman (jan@it.uu.se)</p>
