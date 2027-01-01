---
title: "html2psrc(5)"
name: "html2psrc"
section: "5"
letter: "h"
url: "/docs/linux/man/5-html2psrc/"
description: "html2psrc – configuration file format for html2ps(1)"
---

<p>html2psrc – configuration file format for <a href="/docs/linux/man/1-html2ps/">html2ps</a>(1)</p> <h2>DESCRIPTION</h2>
<p>Configuration files are used for layout control, resource information etc. Normally, there should always exist a global configuration file. In this file one typically specify things like: what image conversion packages are available on the system, the default paper size, the default text fonts and sizes, etc.</p>
<p>For Unix and Windows systems, the installation script 'install' can be used to automatically build a global configuration file with all necessary definitions, and install all files. The files replaced by the installation are saved. If you for some reason are not satisfied with the new version: execute the script 'backout' to reinstall your earlier version.</p>
<p>On other systems, you will have to manually create a global configuration file, and insert the name of this file into the html2ps script (close to the beginning, the line starting with &quot;$globrc=&quot;). The configuration file should contain a package block, and perhaps paper and hyphenation blocks, described below.</p>
<p>Each user can then have a personal configuration file (by default $HOME/.html2psrc) that complements/overrides the definitions made in the global file. It is also possible to specify alternative files on the command line, using the -f option.</p> <h2>FILE FORMAT</h2>
<p>A configuration file can include other configuration files. This is done with:</p>  <p>@import &quot;<i>filename</i>&quot;;</p> <p>The rest of the configuration file consists of zero or more blocks. A block is given by a block name, followed by the block definition, as in:</p>
  <p>BODY {</p> <p>font-size: 12pt;</p>
<p>font-family: Helvetica;</p>
<p>text-align: justify</p> <p>}</p> <p>The block definition, enclosed by curly braces: { }, consists of key-value pairs and/or other blocks. A key-value pair consists of the key name followed by a colon, followed by the value. Blocks and key-value pairs are separated by semicolons. The semicolon may be omitted after a block.</p>
<p>Several blocks can share the same definition. The block names are then separated be commas, as in:</p>
  <p>H2, H4, H6 { font-style: italic }</p> <p>A comment in a configuration file starts with the characters &quot;/*&quot; and ends with &quot;*/&quot;:</p>
  <p>@html2ps {</p> <p>seq-number: 1; /* Automatic numbering of headings */</p> <p>}</p> <p>Notations</p>
<p>Here are some definitions of terms used below:</p>
 <dl> 
<dt><b>Flag:</b></dt> 
<dd>A value of either 0 (absence, inactive etc) or 1 (presence, active etc).</dd> 
<dt><b>Absolute size:</b></dt> 
<dd>A real number optionally followed by one of the following two-letter unit identifiers: cm (centimeters), mm (millimeters), in (inches), pt (points, 1pt = 1/72 inch), pc (picas, 1pc = 12pt). The default unit is centimeters.</dd> 
<dt><b>Relative size:</b></dt> 
<dd>A size relative to current fontsize. The default and currently only recognized unit is em. One em equals the size of the current font. The value should be given as a real number, optionally followed by 'em', as in '0.25em'.</dd> 
<dt><b>Whitespace:</b></dt> 
<dd>Any one of the characters: space, tab, newline, or carriage return.</dd>
</dl> <p>CSS2 blocks</p>
<p>All blocks, except one: the @html2ps block, coincides with a subset of the Cascading Style Sheets, level 2 CSS2 Specification (http://www.w3.org/TR/REC-CSS2/). The following default settings for html2ps illustrate just about everything that currently can be used from the CSS2 specification:</p>
  <p>BODY {</p> <p>font-family: Times;</p>
<p>font-size: 11pt;</p>
<p>text-align: left;</p>
<p>background: white;</p> <p>}</p>

<p>H1, H2, H3, H4, H5, H6 {</p> <p>font-weight: bold;</p>
<p>margin-top: 0.8em;</p>
<p>margin-bottom: 0.5em;</p> <p>}</p>
<p>H1 { font-size: 19pt }</p>
<p>H2 { font-size: 17pt }</p>
<p>H3 { font-size: 15pt }</p>
<p>H4 { font-size: 13pt }</p>
<p>H5 { font-size: 12pt }</p>
<p>H6 { font-size: 11pt }</p>

<p>P, OL, UL, DL, BLOCKQUOTE, PRE {</p> <p>margin-top: 1em;</p>
<p>margin-bottom: 1em;</p> <p>}</p>

<p>P {</p> <p>line-height: 1.2em;</p>
<p>text-indent: 0;</p> <p>}</p>

<p>OL, UL, DD { margin-left: 2em }</p>

<p>TT, KBD, PRE { font-family: Courier }</p>

<p>PRE { font-size: 9pt }</p>

<p>BLOCKQUOTE {</p> <p>margin-left: 1em;</p>
<p>margin-right: 1em;</p> <p>}</p>

<p>ADDRESS {</p> <p>margin-top: 0.5em;</p>
<p>margin-bottom: 0.5em;</p> <p>}</p>

<p>TABLE {</p> <p>margin-top: 1.3em;</p>
<p>margin-bottom: 1em;</p> <p>}</p>

<p>DIV.noprint { display: none }</p>

<p>DEL { text-decoration: line-through }</p>

<p>A:link, HR { color: black }</p>

<p>@page {</p> <p>margin-left: 2.5cm;</p>
<p>margin-right: 2.5cm;</p>
<p>margin-top: 3cm;</p>
<p>margin-bottom: 3cm;</p> <p>}</p> <p>The program specific block <i>@html2ps</i>:</p>
<p>This block is used to specify parameters that are specific to html2ps, and not covered by CSS2. The @html2ps block has several sub-blocks and key-value pairs, these are described in this section.</p>
<dl> 
<dt>The <i>package</i> block</dt> 

</dl>
<p>This block is used to specify which program packages are installed on the system. Typically, this is done in the global configuration file.</p><dl> 
<dt><b>PerlMagick</b></dt> 
<dd>A flag specifying whether the Perl module PerlMagick is installed or not. The default is 0.</dd> 
<dt><b>ImageMagick</b></dt> 
<dd>A flag specifying whether the ImageMagick package is installed or not. The default is 0.</dd> 
<dt><b>pbmplus</b></dt> 
<dd>A flag specifying whether the pbmplus package is installed or not. The default is 0.</dd> 
<dt><b>netpbm</b></dt> 
<dd>A flag specifying whether the netpbm package is installed or not. The default is 0.</dd> 
<dt><b>djpeg</b></dt> 
<dd>A flag specifying whether djpeg is installed or not. The default is 0.</dd> 
<dt><b>Ghostscript</b></dt> 
<dd>A flag specifying whether Ghostscript is installed or not. The default is 0.</dd> 
<dt><b>TeX</b></dt> 
<dd>A flag specifying whether the TeX package is installed or not. The default is 0.</dd> 
<dt><b>dvips</b></dt> 
<dd>A flag specifying whether dvips is installed or not. The default is 0.</dd> 
<dt><b>libwww-perl</b></dt> 
<dd>A flag specifying whether the Perl module library libwww-perl is installed or not. The default is 0.</dd> 
<dt><b>geturl</b></dt> 
<dd>When neither of the Perl packages for retrieving remote documents are available, it is possible to use some other program like wget or lynx. This value should be set to a command that retrieves a document with a complete MIME header, such as &quot;wget -s -q -O-&quot; or &quot;lynx -source -mime_header&quot;.</dd> 
<dt><b>check</b></dt> 
<dd>The name of a program used for syntax checking HTML documents. No default, a good choice is weblint.</dd> 
<dt><b>path</b></dt> 
<dd>A colon separated list of directories where the executables from the program packages are. It is only necessary to include directories that are not in the PATH for a typical user.</dd>
</dl> <dl> 
<dt>The <i>paper</i> block</dt> 

</dl>
<p>The paper size is defined in this block. The size can either be given as one of the recognized paper types or by giving explicit values for the paper height and width. As of version 1.0 beta2, one can also use the @page block in CSS2 for the paper size. The paper block is kept for backwards compatibility. Also, one can only specify explicit dimensions in @page, not any paper types by name.</p><dl> 
<dt><b>type</b></dt> 
<dd>Paper type, possible choices are: A0, A1, A2, A3, A4,...,A10, B0, B1,...,B10, letter, legal, arche, archd, archc, archb, archa, flsa, flse, halfletter, 11x17, and ledger (this set of paper types is taken from Aladdin Ghostscript). The default is A4.</dd> 
<dt><b>height</b></dt> 
<dd>An absolute size specifying the paper height.</dd> 
<dt><b>width</b></dt> 
<dd>An absolute size specifying the paper width.</dd>
</dl> <dl> 
<dt>The <i>option</i> block</dt> 

</dl>
<p>This block is used to set default values for the command line options. The key in the key-value pair is the option name, in either its long or short form.</p><dl> 
<dt><b>twoup</b></dt> 
<dd>Two column (2-up) output. The default is one column per page.</dd> 
<dt><b>base</b></dt> 
<dd>Use <i>URL</i> as a base to expand relative references for in-line images. This is useful if you have downloaded a document to a local file. The <i>URL</i> should then be the <i>URL</i> of the original document.</dd> 
<dt><b>check</b></dt> 
<dd>Check the syntax of the HTML file (using an external syntax checker). The default is to not make a syntax check.</dd> 
<dt><b>toc</b></dt> 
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
<dt><b>debug</b></dt> 
<dd>Generate debugging information. You should always use this option when reporting problems with html2ps.</dd> 
<dt><b>DSC</b></dt> 
<dd>Generate DSC compliant PostScript. This requires Ghostscript and can take quite some time to do. Note that a PostScript file generated with this option cannot be used as input to html2ps for reformatting later.</dd> 
<dt><b>encoding</b></dt> 
<dd>The document encoding. Currently recognized values are ISO-8859-1, EUC-JP, SHIFT-JIS, and ISO-2022-JP (other EUC-xx encodings may also work). The default is ISO-8859-1.</dd> 
<dt><b>rcfile</b></dt> 
<dd>A colon separated list of configuration file names to use instead of the default personal configuration file $HOME/.html2psrc. Definitions made in one file override definitions in previous files (the last file in the list has highest precedence). An empty file name (as in ':file', 'file1::file3', or 'file:') will expand to the default personal file. The environment variable HTML2PSPATH is used to specify the directories where to search for these files. (Note: this is only supposed to be used on the command line, not in a configuration file.)</dd> 
<dt><b>frame</b></dt> 
<dd>Draw a frame around the text on each page. The default is to not draw a frame.</dd> 
<dt><b>grayscale</b></dt> 
<dd>Convert colour images to grayscale images. Note that the PostScript file will be smaller when the images are converted to grayscale. The default is to generate colour images.</dd> 
<dt><b>help</b></dt> 
<dd>Show usage information.</dd> 
<dt><b>hyphenate</b></dt> 
<dd>Hyphenate the text. This requires TeX hyphenation pattern files.</dd> 
<dt><b>scaleimage</b></dt> 
<dd>Scale in-line images with a factor <i>num</i>. The default is 1.</dd> 
<dt><b>cookie</b></dt> 
<dd>Enable cookie support, using a netscape formatted cookie <i>file</i> (requires libwww-perl).</dd> 
<dt><b>language</b></dt> 
<dd>Specifies the language of the document (overrides an eventual LANG attribute of the BODY element). The language should be given according to RFC1766 (ftp://ftp.nordu.net/rfc/rfc1766.txt) and ISO 639 (http://www.w3.org/WAI/ER/IG/ert/iso639.htm).</dd> 
<dt><b>landscape</b></dt> 
<dd>Generate code for printing in landscape mode. The default is portrait mode.</dd> 
<dt><b>scalemath</b></dt> 
<dd>Scale mathematical formulas with a factor <i>num</i>. The default is 1.</dd> 
<dt><b>mainchapter</b></dt> 
<dd>Specifies the start number for automatic numbering of headings (by setting the seq-number parameter), the default is 1.</dd> 
<dt><b>number</b></dt> 
<dd>Insert page numbers. The default is to not number the pages.</dd> 
<dt><b>startno</b></dt> 
<dd>Specifies the starting page number, the default is 1.</dd> 
<dt><b>output</b></dt> 
<dd>Write the PostScript code to <i>file.</i> The default is to write to standard output.</dd> 
<dt><b>original</b></dt> 
<dd>Use PostScript original images if they exist. For example, if a document contains an image figure.gif, and an encapsulated PostScript file named figure.ps exists in the same directory, that file will be use instead. This only work for documents read as local files. Note: if the PostScript file is large or contains bitmap images, this must be combined with the -D option. In HTML 4.0 this can be achieved in a much better way with:</dd>
</dl>
  <p>&lt;OBJECT data=&quot;figure.ps&quot; type=&quot;application/postscript&quot;&gt;</p> <p>&lt;OBJECT data=&quot;figure.gif&quot; type=&quot;image/gif&quot;&gt;</p> <p>&lt;PRE&gt;[Maybe some ASCII art for text browsers]&lt;/PRE&gt;</p> <p>&lt;/OBJECT&gt;</p> <p>&lt;/OBJECT&gt;</p> <dl> 
<dt><b>rootdir</b></dt> 
<dd>When a document is read from a local file, this value specifies a base directory for resolving relative links starting with &quot;/&quot;. Typically, this should be the directory where your web server's home page resides.</dd> 
<dt><b>xref</b></dt> 
<dd>Insert cross references at every link to within the set of converted documents.</dd> 
<dt><b>scaledoc</b></dt> 
<dd>Scale the entire document with a factor <i>num</i>. The default is 1.</dd> 
<dt><b>style</b></dt> 
<dd>This option complements/overrides definitions made in the configuration files. The <i>string</i> must follow the configuration file syntax. (Note: this is only supposed to be used on the command line, not in a configuration file.)</dd> 
<dt><b>titlepage</b></dt> 
<dd>Generate a title page. The default is to not generate one.</dd> 
<dt><b>text</b></dt> 
<dd>Text mode, ignore images. The default is to include the images.</dd> 
<dt><b>underline</b></dt> 
<dd>Underline text that constitutes a hypertext link. The default is to not underline.</dd> 
<dt><b>colour</b></dt> 
<dd>Produce colour output for text and background, when specified. The default is black text on white background (mnemonic: coloUr ;-).</dd> 
<dt><b>version</b></dt> 
<dd>Print information about the current version of html2ps.</dd> 
<dt><b>web</b></dt> 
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
<dt><b>duplex</b></dt> 
<dd>Generate postscript code for single or double sided printing. No default, valid values are:</dd>
</dl>
 <dl> 
<dt><b>0</b></dt> 
<dd>Single sided.</dd> 
<dt><b>1</b></dt> 
<dd>Double sided.</dd> 
<dt><b>2</b></dt> 
<dd>Double sided, opposite page reversed (tumble mode).</dd>
</dl> <dl> 
<dt>The <i>margin</i> block</dt> 

</dl>
<p>This block is used to specify page margins. The left, right, top and bottom margins, previously defined with this block, should now be defined using the @page construction from CSS2.</p><dl> 
<dt><b>middle</b></dt> 
<dd>An absolute size for the distance between the columns when printing two columns per page, default is 2cm.</dd>
</dl> <dl> 
<dt>The <i>xref</i> block</dt> 

</dl>
<p>At every hyperlink (to within the set of converted documents) it is possible to have a cross reference inserted. The <i>xref</i> block is used to control this function.</p><dl> 
<dt><b>text</b></dt> 
<dd>This defines the cross reference text to be inserted; the symbol $N will expand to the page number, default is &quot;[p $N]&quot;.</dd> 
<dt><b>passes</b></dt> 
<dd>The number of passes used to insert the cross references. Normally, only one pass is run. But since the insertion of the page numbers may effect the page breaks, it might for large documents with many links be necessary with more than one pass to get the cross references right. The default is 1.</dd>
</dl> <dl> 
<dt>The <i>quote</i> block</dt> 

</dl>
<p>Language specific quotation marks are defined in this block. These quotation marks are used with the HTML 4.01 element Q for short quotations. Quotation marks are predefined for a few languages (English, Swedish, Danish, Norwegian (also Nynorsk and Bokmål), Finnish, Spanish, French, German and Italian). It is possible to define different quotation marks for quotes within quotes.</p><p>A quotation mark is defined as a string, using the same encoding as the converted document (normally ISO-8859-1), and/or with character entities. Note that quotation mark characters for several languages are not included in ISO-8859-1, and their corresponding character entities were not been defined prior to HTML 4.0.</p>
<p>Quotation marks for a language can be defined explicitly in a sub-block of the quote block. One can also identify the set of quotation marks with another previously defined language, using a key-value pair. The sub-block/key name should equal the language code as defined in ISO 639. The language sub-block can have the following key-values:</p>
 <dl> 
<dt><b>open</b></dt> 
<dd>The quote opening character(s).</dd> 
<dt><b>close</b></dt> 
<dd>The quote closing character(s). If undefined, it will equal open.</dd> 
<dt><b>open2</b></dt> 
<dd>The quote opening character(s) for quotes within quotes. If undefined, it will equal open.</dd> 
<dt><b>close2</b></dt> 
<dd>The quote closing character(s) for quotes within quotes. If undefined, it will equal close.</dd>
</dl> <p>Example: English and Spanish use the same set of quotation marks - at least according to my book on typography. These (already known to html2ps) are defined with:</p>
  <p>quote {</p> <p>en {</p> <p>open: &quot;&amp;ldquo;&quot;;</p>
<p>close: &quot;&amp;rdquo;&quot;;</p>
<p>open2: &quot;`&quot;;</p>
<p>close2: &quot;'&quot;;</p> <p>}</p>
<p>es: en;</p> <p>}</p> <dl> 
<dt>The <i>toc</i> block</dt> 

</dl>
<p>When a table of contents (ToC) is generated from document headings and titles, the appearance is controlled by this block.</p><dl> 
<dt><b>heading</b></dt> 
<dd>A string with HTML code specifying a heading used on the first ToC page.</dd> 
<dt><b>level</b></dt> 
<dd>The maximum heading level used for building the ToC. The default is 6, which means that all headings will generate ToC entries.</dd> 
<dt><b>indent</b></dt> 
<dd>The ToC entries are indented proportional to the corresponding heading level. This value specifies the size of the indentation. The default is 1em.</dd>
</dl> <dl> 
<dt>The <i>titlepage</i> block</dt> 

</dl>
<p>When a title page is generated, its appearance is controlled by this block.</p><dl> 
<dt><b>content</b></dt> 
<dd>A string with HTML code specifying a heading used on the title page, The default is &quot;&lt;DIV align=center&gt; &lt;H1&gt;&lt;BIG&gt;$T&lt;/BIG&gt;&lt;/H1&gt; &lt;H2&gt;$[author]&lt;/H2&gt;&lt;/DIV&gt;&quot;.</dd> 
<dt><b>margin-top</b></dt> 
<dd>The size of the top margin on the title page, The default is 4cm.</dd>
</dl> <dl> 
<dt>The <i>font</i> block</dt> 

</dl>
<p>Currently, html2ps recognizes the fonts: Times, New-Century-Schoolbook, Helvetica, Helvetica-Narrow, Palatino, Avantgarde, Bookman, and Courier. To add a new font (family), choose a name (consisting of letters, digits, hyphens, and underscores) for the font. Then define a sub-block to the font block, with the same name as the chosen font name. This block can contain two key-value pairs:</p> <dl> 
<dt><b>names</b></dt> 
<dd>A string containing four PostScript font names, separated by whitespace, corresponding to the font styles normal, italic, bold, and bold-italic. If less than four names are given, the first is used for the missing names. Note that PostScript font names are case sensitive.</dd> 
<dt><b>files</b></dt> 
<dd>A string of four file names, separated by whitespace, for files containing font definitions for the four font styles as specified above.</dd>
</dl> <p>Example: A font 'myfont' has its four font styles defined in local files. To use this font in all tables in the converted documents, one can use something like:</p>
  <p>TABLE { font-family: myfont }</p>

<p>@html2ps {</p> <p>font {</p> <p>myfont {</p> <p>names: &quot;MyFont-Roman MyFont-Italic MyFont-Bold MyFont-BoldItalic&quot;;</p>
<p>files: &quot;/x/y/myfr.pfa /x/y/myfi.pfa /x/y/myfb.pfa /x/y/myfbi.pfa&quot;;</p> <p>}</p> <p>}</p> <p>}</p> <dl> 
<dt>The <i>hyphenation</i> block</dt> 

</dl>
<p>Hyphenation pattern files for different languages are specified in sub-blocks within this block. The blocks names should equal the language code as defined in ISO 639. These language blocks can contain the following two key-values:</p> <dl> 
<dt><b>file</b></dt> 
<dd>A hyphenation pattern file in TeX format for this language.</dd> 
<dt><b>extfile</b></dt> 
<dd>A file containing a list of hyphenation exceptions for this language. The exception file should contain words, separated by whitespaces, with hyphens inserted where hyphenation is allowed, as in: &quot;in-fra-struc-ture white-space&quot;.</dd>
</dl> <p>For example, for English (with language code 'en') one can have a block like:</p>
  <p>en {</p> <p>file: &quot;/opt/tex/lib/macros/hyphen.tex&quot;;</p>
<p>extfile: &quot;/opt/tdb/lib/html2ps/enhyphext&quot;;</p> <p>}</p> <p>The hyphenation block itself can furthermore have these key-values:</p>
<dl> 
<dt><b>min</b></dt> 
<dd>A positive integer defining the minimum number of letters a word must contain to make it a candidate for hyphenation. The default is 8.</dd> 
<dt><b>start</b></dt> 
<dd>A positive integer defining the minimum number of letters that must precede the hyphen when a word is hyphenated. The default is 4.</dd> 
<dt><b>end</b></dt> 
<dd>A positive integer defining the minimum number of letters that must follow the hyphen when a word is hyphenated. The default is 3.</dd>
</dl> <dl> 
<dt>The <i>header</i> block</dt> 

</dl>
<p>This block is used to specify page headers. It is possible to define left, center, and right headers. Different headers for odd and even pages can be specified. Some symbols can be used that will expand to document title, author, date etc. See below.</p><dl> 
<dt><b>left</b></dt> 
<dd>A left aligned header. If the alternate flag in this block is set to 1, this will be the right header on even pages.</dd> 
<dt><b>center</b></dt> 
<dd>A centered header.</dd> 
<dt><b>right</b></dt> 
<dd>A right aligned header. If the alternate flag in this block is set to 1, this will be the left header on even pages.</dd> 
<dt><b>odd-left</b></dt> 
<dd>A left aligned header on odd pages.</dd> 
<dt><b>odd-center</b></dt> 
<dd>A centered header on odd pages.</dd> 
<dt><b>odd-right</b></dt> 
<dd>A right aligned header on odd pages.</dd> 
<dt><b>even-left</b></dt> 
<dd>A left aligned header on even pages.</dd> 
<dt><b>even-center</b></dt> 
<dd>A centered header on even pages.</dd> 
<dt><b>even-right</b></dt> 
<dd>A right aligned header on even pages.</dd> 
<dt><b>font-family</b></dt> 
<dd>The font used for the header, default is Helvetica.</dd> 
<dt><b>font-size</b></dt> 
<dd>The font size for the header, default is 8pt.</dd> 
<dt><b>font-style</b></dt> 
<dd>The default is &quot;normal&quot;.</dd> 
<dt><b>font-weight</b></dt> 
<dd>The default is &quot;normal&quot;.</dd> 
<dt><b>color</b></dt> 
<dd>The header color, default is black.</dd> 
<dt><b>alternate</b></dt> 
<dd>A flag indicating whether the headers given by the left and right keys should change place on even pages. Typically used for double sided printing. The default is 1.</dd>
</dl> <dl> 
<dt>The <i>footer</i> block</dt> 

</dl>
<p>This block is used to specify page footers. It is possible to define left, center, and right footers. Different footers for odd and even pages can be specified. Some symbols can be used that will expand to document title, author, date etc. See below.</p><dl> 
<dt><b>left</b></dt> 
<dd>A left aligned footer. If the alternate flag in this block is set to 1, this will be the right footer on even pages.</dd> 
<dt><b>center</b></dt> 
<dd>A centered footer.</dd> 
<dt><b>right</b></dt> 
<dd>A right aligned footer. If the alternate flag in this block is set to 1, this will be the left footer on even pages.</dd> 
<dt><b>odd-left</b></dt> 
<dd>A left aligned footer on odd pages.</dd> 
<dt><b>odd-center</b></dt> 
<dd>A centered footer on odd pages.</dd> 
<dt><b>odd-right</b></dt> 
<dd>A right aligned footer on odd pages.</dd> 
<dt><b>even-left</b></dt> 
<dd>A left aligned footer on even pages.</dd> 
<dt><b>even-center</b></dt> 
<dd>A centered footer on even pages.</dd> 
<dt><b>even-right</b></dt> 
<dd>A right aligned footer on even pages.</dd> 
<dt><b>font-family</b></dt> 
<dd>The font used for the footer, default is Helvetica.</dd> 
<dt><b>font-size</b></dt> 
<dd>The font size for the footer, default is 8pt.</dd> 
<dt><b>font-style</b></dt> 
<dd>The default is &quot;normal&quot;.</dd> 
<dt><b>font-weight</b></dt> 
<dd>The default is &quot;normal&quot;.</dd> 
<dt><b>color</b></dt> 
<dd>The footer color, default is black.</dd> 
<dt><b>alternate</b></dt> 
<dd>A flag indicating whether the footers given by the left and right keys should change place on even pages. Typically used for double sided printing. The default is 1.</dd>
</dl> <dl> 
<dt>The <i>frame</i> block</dt> 

</dl>
<p>The appearance of the optional frame (drawn on each page) is controlled by this block.</p><dl> 
<dt><b>width</b></dt> 
<dd>The width of the frame, default is 0.6pt.</dd> 
<dt><b>margin</b></dt> 
<dd>The size of the frame margin, default is 0.5cm.</dd> 
<dt><b>color</b></dt> 
<dd>The colour of the frame, default is black.</dd>
</dl> <dl> 
<dt>The <i>justify</i> block</dt> 

</dl>
<p>This block specifies the maximum amount of extra space inserted between words and letters when text justification is in effect.</p><dl> 
<dt><b>word</b></dt> 
<dd>Maximum amount of extra space inserted between words. The default is 15pt.</dd> 
<dt><b>letter</b></dt> 
<dd>Maximum amount of extra space inserted between letters within words. The default is 0pt.</dd>
</dl> <dl> 
<dt>The <i>draft</i> block</dt> 

</dl>
<p>It is possible to have some text written in a large font diagonally across each page. Typically this is a word, written in a very light colour, indicating that the document is a draft.</p><dl> 
<dt><b>text</b></dt> 
<dd>The text to be printed, default is &quot;DRAFT&quot;.</dd> 
<dt><b>print</b></dt> 
<dd>A flag specifying whether the draft text should be printed or not. If unspecified, the draft text is printed when the document head contains &lt;META name=&quot;Status&quot; content=&quot;Draft&quot;&gt;.</dd> 
<dt><b>dir</b></dt> 
<dd>Specifies print direction, 0=downwards, 1=upwards.</dd> 
<dt><b>font-family</b></dt> 
<dd>The default is Helvetica.</dd> 
<dt><b>font-style</b></dt> 
<dd>The default is &quot;normal&quot;.</dd> 
<dt><b>font-weight</b></dt> 
<dd>The default is &quot;bold&quot;.</dd> 
<dt><b>color</b></dt> 
<dd>The default is &quot;F0F0F0&quot;.</dd>
</dl> <dl> 
<dt>The <i>colour</i> block</dt> 

</dl>
<p>The 16 standard colour names from HTML 4.01 (although their use in HTML elements are now deprecated) are recognized by html2ps. Use this block to extend this list of colours. This is done with key-value pairs, where the key is the colour name, and the value is the colour given as a hexadecimal RGB value, for example: &quot;brown: A52A2A;&quot;.</p><p><b>Key-value pairs in the @html2ps block</b></p><dl> 
<dt><b>html2psrc</b></dt> 
<dd>The name of the default personal configuration file. The default is $HOME/.html2psrc.</dd> 
<dt><b>imgalt</b></dt> 
<dd>Specifies which text should be written as a replacement for in-line images when the IMG element has no ALT attribute. The default is &quot;[IMAGE]&quot;.</dd> 
<dt><b>datefmt</b></dt> 
<dd>The symbol $D can be used in page headers and footers to insert the current date/time; the value of the datefmt key specifies the format used. The syntax is the same as in the <a href="/docs/linux/man/3-strftime/">strftime</a>(3) routine. The default is &quot;%e %b %Y %R&quot;, which gives a date string like &quot; 7 May 2010 13:22&quot;.</dd> 
<dt><b>locale</b></dt> 
<dd>The locale (language code) used for formating language dependent parts of the date/time in datefmt. If unspecified, the value is taken from environment variables, see <a href="/docs/linux/man/3-setlocale/">setlocale</a>(3). No default.</dd> 
<dt><b>doc-sep</b></dt> 
<dd>A string of HTML code that will be inserted between the documents when more than one are converted. The default is &quot;&lt;!--NewPage--&gt;&quot;, which will cause a page break. You may use (almost) any HTML code, for example &quot;&lt;HR&gt;&lt;HR&gt;&quot; or &quot;&lt;IMG src=...&gt;&quot;.</dd> 
<dt><b>ball-radius</b></dt> 
<dd>The radius, given as a relative size, of the balls used in unordered lists. The default is 0.25em.</dd> 
<dt><b>numbstyle</b></dt> 
<dd>Page numbering style, 0=arabic, 1=roman. The default is 0.</dd> 
<dt><b>showurl</b></dt> 
<dd>When this flag is set to 1, the URL for external links are shown within parentheses after the link. The default is 0.</dd> 
<dt><b>seq-number</b></dt> 
<dd>When this flag is set, the headings in the document will be sequentially numbered: H1 headings will be numbered 1, 2,..., H2 headings 1.1, 1.2, etc. The starting number for H1 can be changed using the -M (--mainchapter) option. The default is 0.</dd> 
<dt><b>extrapage</b></dt> 
<dd>A flag specifying whether an extra (empty) page should be printed, when necessary, to ensure that the title page, the table of contents, and the document itself will start on odd pages. This is typically desirable for double sided printing. The default is 1.</dd> 
<dt><b>break-table</b></dt> 
<dd>A flag specifying if a table should be broken across two pages when it does not fit on the current page, but it does on a page of its own. The default is 0 (avoid breaking tables when possible).</dd> 
<dt><b>forms</b></dt> 
<dd>This flag is used to specify whether FORM elements in the document should be processed or ignored. Some forms may be suitable for printing out and be filled out (with a pen), others are not. The default is 1.</dd> 
<dt><b>textarea-data</b></dt> 
<dd>When a TEXTAREA element contains prefilled data, the text will be used as labels if this flag is set, otherwise ignored. The default is 0.</dd> 
<dt><b>page-break</b></dt> 
<dd>Set this flag to 0 to suppress the normal behavior of generating page breaks from the comment &lt;!--NewPage--&gt; etc, as specified below. The default is 1.</dd> 
<dt><b>expand-acronyms</b></dt> 
<dd>A flag specifying whether acronyms, given by the ACRONYM element, should be expanded or not. The default is 0.</dd> 
<dt><b>spoof</b></dt> 
<dd>Some web servers return different documents depending on which user agent is used to retrieve the document. You can fool the web server that a certain browser is used, by setting this value to the identification used by the browser, such as &quot;Mozilla/4.0&quot;. This only works if you are using one of the Perl packages to retrieve remote documents.</dd> 
<dt><b>ssi</b></dt> 
<dd>When this flag is set, some Server Side Includes will be processed when the document is read from a local file. Examples are &lt;!--#include file=...&gt;, &lt;!--#echo var=&quot;LAST_MODIFIED&quot;&gt;, &lt;!--#config timefmt=...&gt;. The default is 0.</dd> 
<dt><b>prefilled</b></dt> 
<dd>This flag controls whether the content of form elements should be rendered or not. That is, when this flag is set, the content of TEXTAREA elements, and the value of the value attribute of text INPUT elements will be shown. Also, checked radio buttons and checkboxes will be marked. The default is 0.</dd>
</dl> <h2>SYMBOLS</h2>
<p>The following symbols can be used on the title page, the page headers/footers, and in the heading for the table of contents:</p>
<p>Symbols of the form &quot;$[<i>name</i>]&quot; will expand to the value of the content attribute of META elements, having either of the attributes &quot;name=<i>name</i>&quot; or &quot;http-equiv=<i>name</i>&quot; (case insensitive string matching). For example, when a document containing:</p>
  <p>&lt;META name=&quot;expires&quot; content=&quot;31 Dec 2011&quot;&gt;</p> <p>is converted, using a configuration file with:</p>
  <p>footer { left: &quot;Expires: $[expires]&quot; }</p> <p>this left footer will be inserted:</p>
  <p>Expires: 31 Dec 2011</p> <p>In addition, these symbols are defined:</p>
 <dl> 
<dt><b>$T</b></dt> 
<dd>Current document title.</dd> 
<dt><b>$A</b></dt> 
<dd>Author of current document, as specified with &lt;META name=&quot;Author&quot; content=&quot;...&quot;&gt; in the document head.</dd> 
<dt><b>$U</b></dt> 
<dd>The URL, or file name, of current document.</dd> 
<dt><b>$N</b></dt> 
<dd>Page number.</dd> 
<dt><b>$H</b></dt> 
<dd>Current document heading (level 1-3).</dd> 
<dt><b>$D</b></dt> 
<dd>Current date/time. The format is given by the datefmt key.</dd>
</dl> <p>So $A is equivalent to $[author], but kept for backwards compatibility.</p>
<p>To avoid symbol expansion, precede the dollar sign with a backslash, as in &quot;\$T&quot;.</p> <h2>HINTS</h2>
<p>I imagine that a typical use of configuration files can be something along the following lines.</p>
<p>System specific definitions (e.g. specification of available program packages) and global defaults (paper type etc) are defined in the global configuration file.</p>
<p>If there is more than one user of the program on the system, each user can also have a personal configuration file with his/hers own personal preferences. (On a single user system one can use the global configuration file for this purpose as well.)</p>
<p>One may also develop a collection of configuration files for typical situations. These files are placed in a directory that is searched by html2ps (the search path is defined with the environment variable HTML2PSPATH). For example, to print a document as slides - in landscape mode, with large text in Helvetica, and a thick frame - one can create a configuration file, called 'slides' say, containing:</p>
  <p>@html2ps {</p> <p>option {</p> <p>landscape: 1;</p>
<p>frame: 1;</p> <p>}</p>
<p>frame { width: 3pt }</p> <p>}</p>
<p>BODY {</p> <p>font-family: Helvetica;</p>
<p>font-size: 20pt;</p> <p>}</p>
<p>H1 { font-size: 35pt }</p>
<p>H2 { font-size: 32pt }</p>
<p>H3 { font-size: 29pt }</p>
<p>H4 { font-size: 26pt }</p>
<p>H5 { font-size: 23pt }</p>
<p>H6 { font-size: 20pt }</p>
<p>PRE { font-size: 18pt }</p> <p>Then use the command:</p>
  <p>html2ps -f slides ...</p> <p>to convert the document. Note that with this command the file 'slides' is used instead of the personal configuration file. If you want both to be used, giving precedence to definitions made in the file 'slides', use the command:</p>
  <p>html2ps -f :slides ...</p> <p>(The page breaks between the slides can for example be generated by adding '&lt;HR class=PAGE-BREAK&gt;' to the HTML document.)</p>
<p>For features that are frequently turned on and off, and that cannot be controlled by command line options, it may be a good idea to create small configuration files as &quot;building blocks&quot;. For example a file 'A4' for printing on A4 paper (if you have some other default paper type):</p>
  <p>@html2ps { paper { type: A4 } }</p> <p>and a file 'hnum' for automatic numbering of headings:</p>
  <p>@html2ps { seq-number: 1 }</p> <p>Combining this with the previous example: to convert a document for printing on A4 sized slides with all headings numbered, use the command:</p>
  <p>html2ps -f :slides:A4:hnum ...</p> <h2>SEE ALSO</h2>
<p><a href="/docs/linux/man/1-html2ps/">html2ps</a>(1), <a href="/docs/linux/man/3-setlocale/">setlocale</a>(3), <a href="/docs/linux/man/3-strftime/">strftime</a>(3)</p> <h2>VERSION</h2>
<p>This manpage describes html2ps version 1.0 beta7.</p> <h2>AVAILABILITY</h2>
<p>http://user.it.uu.se/~jan/html2ps.html</p> <h2>AUTHOR</h2>
<p>Jan Karrman (jan@it.uu.se)</p>
