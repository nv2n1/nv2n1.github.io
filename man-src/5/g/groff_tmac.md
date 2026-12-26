---
title: "groff_tmac(5)"
name: "groff_tmac"
section: "5"
letter: "g"
url: "/docs/linux/man/5-groff_tmac/"
description: "groff_tmac – macro files in the GNU roff typesetting system"
---

<p>groff_tmac - macro files in the GNU <i>roff</i> typesetting system</p> <h2>Description</h2>
<p>Definitions of macros, strings, and registers for use in a <i><a href="/docs/linux/man/7-roff/">roff</a></i>(7) document can be collected into <i>macro files</i>, <i>roff</i> input files designed to produce no output themselves but instead ease the preparation of other <i>roff</i> documents. There is no syntactical difference between a macro file and any other <i>roff</i> document; only its purpose distinguishes it. When a macro file is installed at a standard location, named according to a certain convention, and suitable for use by a general audience, it is termed a <i>macro package</i>. The “tmac” name originated in early Unix culture as an abbreviation of “<i>troff</i> macros”.</p>
<p>Macro packages can be loaded by supplying the <b>-m</b> option to <i><a href="/docs/linux/man/1-troff/">troff</a></i>(1) or a <i>groff</i> front end. A macro file's name must have the form name<i>.tmac</i> (or <i>tmac.</i>name) and be placed in a “<i>tmac</i> directory” to be loadable with the “<b>-m</b> <i>name</i>” option. Section “Environment” of <i><a href="/docs/linux/man/1-troff/">troff</a></i>(1) lists these directories. Alternatively, a <i>groff</i> document requiring a macro file can load it with the <b>mso</b> (“macro source”) request.</p>
<p>Macro files are named for their most noteworthy application, but a macro file need not define any macros. It can restrict itself to defining registers and strings or invoking other <i>groff</i> requests. It can even be empty.</p>
<p>Encode macro files in ISO 646:1991 IRV (US-ASCII) or ISO Latin-1 (8859-1). To prepare for a future <i>groff</i> release supporting UTF-8 input, restrict files to ISO 646 codes. <i><a href="/docs/linux/man/1-soelim/">soelim</a></i>(1) by design does not interpret <b>mso</b> requests, and the encodings used by documents employing a macro file can vary.</p> <h2>Macro packages</h2>
<p>Some macro packages (“major” or “full-service”) assume responsibility for page layout and other critical functions; others (“supplemental” or “auxiliary”) do not. GNU <i>roff</i> provides most major macro packages found in AT&amp;T and BSD Unix systems, an additional full-service package, and many supplemental packages. Multiple full-service macro packages cannot be used by the same document. Auxiliary packages can, in general, be freely combined, though attention to their use of the <i>groff</i> language name spaces for identifiers (particularly registers, macros, strings, and diversions) should be paid. Name space management challenged AT&amp;T <i>troff</i> users; GNU <i>troff</i>'s support for arbitrarily long identifiers affords few excuses for name collisions, apart from attempts at compatibility with the demands of historical documents.</p> <h3>Man pages</h3>
<p>Two full-service macro packages are specialized for formatting Unix reference manuals; they do not support features like footnotes or multiple columnation.</p>
<dl> 
<dt><i>an</i></dt> 
<dd>constructs man pages in a format introduced by Seventh Edition Unix (1979). Its macro interface is small, and the package widely used; see <i><a href="/docs/linux/man/7-groff_man/">groff_man</a></i>(7).</dd> 
<dt><i>doc</i></dt> 
<dd>constructs man pages in a format introduced by 4.3BSD-Reno (1990). It provides many more features than <i>an</i>, but is also larger, more complex, and not as widely adopted; see <i><a href="/docs/linux/man/7-groff_mdoc/">groff_mdoc</a></i>(7).</dd>
</dl>
<p>Because readers of man pages often do not know in advance which macros are used to format a given document, a wrapper is available.</p>
<dl> 
<dt><i>andoc</i></dt> 
<dd>recognizes a document's use of <i>an</i> or <i>doc</i> and loads the corresponding macro package. Multiple man pages, in either format, can be handled; <i>andoc</i> reloads each macro package as necessary.</dd>
</dl> <h3>General full-service packages</h3>
<p>The following packages each support composition of documents of any kind, from single-page memos to lengthy monographs. They are similar in functionality; select one that suits your taste.</p>
<dl> 
<dt><i>me</i></dt> 
<dd>originates in 2BSD (1978); see <i><a href="/docs/linux/man/7-groff_me/">groff_me</a></i>(7).</dd> 
<dt><i>mm</i></dt> 
<dd>originates in Programmer's Workbench (PWB) Unix 1.0 (1977); see <i><a href="/docs/linux/man/7-groff_mm/">groff_mm</a></i>(7).</dd> 
<dt><i>mom</i></dt> 
<dd>was contributed to <i>groff</i> in 2002, and freely exercises its many extended features. See <i><a href="/docs/linux/man/7-groff_mom/">groff_mom</a></i>(7).</dd> 
<dt><i>ms</i></dt> 
<dd>originates in Sixth Edition Unix (1975); see <i><a href="/docs/linux/man/7-groff_ms/">groff_ms</a></i>(7).</dd>
</dl> <h3>Localization packages</h3>
<p>For Western languages, an auxiliary package for localization sets the hyphenation mode and loads hyphenation patterns and exceptions. Localization files can also adjust the date format and provide translations of strings used by some of the full-service macro packages; alter the input encoding (see the next section); and change the amount of supplemental inter-sentence space. For Eastern languages, the localization file defines character classes and sets flags on them. By default, <i>troffrc</i> loads the localization file for English.</p>
<dl> 
<dt><i>trans</i></dt> 
<dd>loads localized strings used by various macro packages after their localized forms have been prepared by a localization macro file.</dd>
</dl>
<p><i>groff</i> provides the following localization files.</p>
<dl> 
<dt><i>cs</i></dt> 
<dd>Czech; localizes <i>man</i>, <i>me</i>, <i>mm</i>, <i>mom</i>, and <i>ms</i>. Sets the input encoding to Latin-2 by loading <i>latin2.tmac</i>.</dd> 
<dt><i>de</i></dt> 
 
<dt><i>den</i></dt> 
<dd>German; localizes <i>man</i>, <i>me</i>, <i>mm</i>, <i>mom</i>, and <i>ms</i>. Sets the input encoding to Latin-1 by loading <i>latin1.tmac</i>.</dd>
<dd><i>de.tmac</i> selects hyphenation patterns for traditional orthography, and <i>den.tmac</i> does the same for the new orthography (“Rechtschreibreform”).</dd></dl>
<dl> 
<dt><i>en</i></dt> 
<dd>English. Sets the input encoding to Latin-1 by loading <i>latin1.tmac</i>.</dd> 
<dt><i>es</i></dt> 
<dd>Spanish; localizes <i>man</i>, <i>me</i>, <i>mm</i>, <i>mom</i>, and <i>ms</i>. Sets the input encoding to Latin-9 by loading <i>latin9.tmac</i>.</dd> 
<dt><i>fr</i></dt> 
<dd>French; localizes <i>man</i>, <i>me</i>, <i>mm</i>, <i>mom</i>, and <i>ms</i>. Sets the input encoding to Latin-9 by loading <i>latin9.tmac</i>.</dd> 
<dt><i>it</i></dt> 
<dd>Italian; localizes <i>man</i>, <i>me</i>, <i>mm</i>, <i>mom</i>, and <i>ms</i>. Sets the input encoding to Latin-1 by loading <i>latin1.tmac</i>.</dd> 
<dt><i>ja</i></dt> 
<dd>Japanese.</dd> 
<dt><i>pl</i></dt> 
<dd>Polish; localizes <i>man</i>, <i>me</i>, <i>mm</i>, <i>mom</i>, and <i>ms</i>. Sets the input encoding to Latin-2 by loading <i>latin2.tmac</i>.</dd> 
<dt><i>ru</i></dt> 
<dd>Russian; localizes <i>man</i>, <i>me</i>, <i>mm</i>, <i>mom</i>, and <i>ms</i>. Sets the input encoding to KOI8-R by loading <i>koi8-r.tmac</i>.</dd> 
<dt><i>sv</i></dt> 
<dd>Swedish; localizes <i>man</i>, <i>me</i>, <i>mm</i>, <i>mom</i>, and <i>ms</i>. Sets the input encoding to Latin-1 by loading <i>latin1.tmac</i>. Some of the localization of the <i>mm</i> package is handled separately; see <i><a href="/docs/linux/man/7-groff_mmse/">groff_mmse</a></i>(7) (only in Swedish locales).</dd> 
<dt><i>zh</i></dt> 
<dd>Chinese.</dd>
</dl> <h3>Input encodings</h3>
<p>Localization influences automatic hyphenation in two distinct but related respects. A macro file specific to a character coding identifies which character codes correspond to letters expected in the language's hyphenation pattern files and sets up case equivalences for those letters. A language's macro file determines which of these letters are equivalent to other letters for hyphenation purposes.</p>
<p>For example, in English, the letter “” occurs in loan words. The <i>latin1.tmac</i> and <i>latin9.tmac</i> macro files define a hyphenation code for “” and make “” equivalent to it. The English localization file <i>en.tmac</i> furthermore makes “” equivalent to “n”. In Spanish (<i>es.tmac</i>), however, “” and “n” are <i>not</i> equivalent. The language localization file loads an appropriate encoding localization file; a document need not do so directly.</p>
<dl> 
<dt><i>latin1</i></dt> 
 
<dt><i>latin2</i></dt> 
 
<dt><i>latin5</i></dt> 
 
<dt><i>latin9</i></dt> 
<dd>support the ISO Latin-1, Latin-2, Latin-5, and Latin-9 encodings (8859-1, 8859-2, 8859-9, and 8859-15, respectively).</dd> 
<dt><i>koi8-r</i></dt> 
<dd>supports the KOI8-R encoding. KOI8-R code points in the range 0x80–0x9F are not valid input to GNU <i>troff</i>; see section “Identifiers” in <i><a href="/docs/linux/man/7-groff/">groff</a></i>(7). This should be no impediment to practical documents, as these KOI8-R code points do not encode letters, but box-drawing symbols and characters that are better obtained via special character escape sequences; see <i><a href="/docs/linux/man/7-groff_char/">groff_char</a></i>(7).</dd>
</dl> <h3>General auxiliary packages</h3>
<p>The macro packages in this section are not intended for stand-alone use, but can add functionality to any other macro package or to plain (“raw”) <i>groff</i> documents.</p>
<dl> 
<dt><i>62bit</i></dt> 
<dd>provides macros for addition, multiplication, and division of 62-bit integers (allowing safe multiplication of signed 31-bit integers, for example).</dd> 
<dt><i>hdtbl</i></dt> 
<dd>allows the generation of tables using a syntax similar to the HTML table model. This Heidelberger table macro package is not a preprocessor, which can be useful if the contents of table entries are determined by macro calls or string interpolations. Compare to <i><a href="/docs/linux/man/1-tbl/">tbl</a></i>(1). It works only with the <b>ps</b> and <b>pdf</b> output devices. See <i><a href="/docs/linux/man/7-groff_hdtbl/">groff_hdtbl</a></i>(7).</dd> 
<dt><i>papersize</i></dt> 
<dd>enables the paper format to be set on the command line with the “<b>-d</b> <b>paper=</b><i>fmt</i>” option to <i>troff</i>. Valid <i>fmt</i>s are the ISO and DIN formats “<b>A0</b>–<b>A6</b>”, “<b>B0</b>–<b>B6</b>”, “<b>C0</b>–<b>C6</b>”, and “<b>D0</b>–<b>D6</b>”; the U.S. formats “<b>letter</b>”, “<b>legal</b>”, “<b>tabloid</b>”, “<b>ledger</b>”, “<b>statement</b>”, and “<b>executive</b>”; and the envelope formats “<b>com10</b>”, “<b>monarch</b>”, and “<b>DL</b>”. All formats, even those for envelopes, are in portrait orientation: the longer measurement is vertical. Appending “l” (ell) to any of these denotes landscape orientation instead. This macro file assumes one-inch horizontal margins, and sets registers recognized by the <i>groff</i> <i>man</i>, <i>mdoc</i>, <i>mm</i>, <i>mom</i>, and <i>ms</i> packages to configure them accordingly. If you want different margins, you will need to use those packages' facilities, or <i>troff</i> <b>ll</b> and/or <b>po</b> requests, to adjust them. An output device typically requires command-line options <b>-p</b> and <b>-l</b> to override the paper dimensions and orientation, respectively, defined in its <i>DESC</i> file; see subsection “Paper format” of <i><a href="/docs/linux/man/1-groff/">groff</a></i>(1). This macro file is normally loaded at startup by the <i>troffrc</i> file when formatting for a typesetter (but not a terminal).</dd> 
<dt><i>pdfpic</i></dt> 
<dd>provides a single macro, <b>PDFPIC</b>, that operates in two modes. If it is not used with <i>gropdf</i>, the given <i>file</i> must be a PDF; <b>PDFPIC</b> then relies on the external program <i><a href="/docs/linux/man/1-pdftops/">pdftops</a></i>(1) to convert the PDF to an encapsulated PostScript (EPS) file and calls the <b>PSPIC</b> macro with which it shares an interface. If output is to a PDF document, <b>PDFPIC</b> uses the “<b>pdf: pdfpic</b>” device extension command (see <i><a href="/docs/linux/man/1-gropdf/">gropdf</a></i>(1)); the given <i>file</i> can then be a PDF or any graphic file format supported by <i>gropdf</i>.</dd>
<dd>Since <b>PDFPIC</b> needs to discover the width and height of the image (to check if sufficient room exists to place it on the page), it has dependencies on external programs as shown below.</dd> 
 
<dd> <table border="1" style="border-style: solid;"> <tr> <td style="text-align: center;"><b></b></td> <td style="text-align: center;"><i><a href="/docs/linux/man/1-pdfinfo/">pdfinfo</a></i>(1)</td> <td style="text-align: center;"><i><a href="/docs/linux/man/1-file/">file</a></i>(1)</td> <td style="text-align: center;"><i><a href="/docs/linux/man/1-identify/">identify</a></i>(1)</td> </tr> <tr> <td><i>.pdf</i></td> <td style="text-align: center;">✓</td> <td style="text-align: center;">✓</td> <td style="text-align: center;">✓</td> </tr> <tr> <td><i>.jpg</i></td> <td style="text-align: center;">✗</td> <td style="text-align: center;">✓</td> <td style="text-align: center;">✓</td> </tr> <tr> <td><i>.jp2</i></td> <td style="text-align: center;">✗</td> <td style="text-align: center;">✗</td> <td style="text-align: center;">✓</td> </tr> <tr> <td><i></i>other</td> <td style="text-align: center;">✗</td> <td style="text-align: center;">✗</td> <td style="text-align: center;">✓</td> </tr> </table> </dd> 
 
<dd>To include image formats such as PNG, PAM, and GIF, <i>gropdf</i> relies upon PerlMagick modules to embed the graphic. They are not needed for the types listed in the table above.</dd> 
 
<dd>If the required programs are not available, <i>file</i> is treated as a PDF; failure is likely if it is not one.</dd></dl>
<dl> 
<dt><i>pic</i></dt> 
<dd>supplies definitions of the macros <b>PS</b>, <b>PE</b>, <b>PF</b>, and <b>PY</b>, used with the <i><a href="/docs/linux/man/1-pic/">pic</a></i>(1) preprocessor. They center each picture. Use it if your document does not use a full-service macro package, or that package does not supply working <i>pic</i> macro definitions. Except for <i>man</i> and <i>mdoc</i>, those provided with <i>groff</i> already do so (exception: <i>mm</i> employs the name <b>PF</b> for a different purpose).</dd> 
<dt><i>pspic</i></dt> 
<dd>provides a macro, <b>PSPIC</b>, that includes a PostScript graphic in a document. The <b>ps</b>, <b>dvi</b>, <b>html</b>, and <b>xhtml</b> output devices support such inclusions; for all other drivers, the image is replaced with a rectangular border of the same size. <i>pspic.tmac</i> is loaded at startup by the <i>troffrc</i> file.</dd>
<dd>Its syntax is as follows.</dd><dd><b>.PSPIC</b> [<b>-L</b>|<b>-R</b>|<b>-C</b>|<b>-I</b> <i>n</i>] <i>file</i> [<i>width</i> [<i>height</i>]]</dd>
<dd><i>file</i> is the name of the PostScript file; <i>width</i> and <i>height</i> give the desired width and height of the image. If neither a <i>width</i> nor a <i>height</i> argument is specified, the image's natural width (as given in the file's bounding box) or the current line length is used as the width, whatever is smaller. The <i>width</i> and <i>height</i> arguments may have scaling units attached; the default scaling unit is <b>i</b>. <b>PSPIC</b> scales the graphic uniformly in the horizontal and vertical directions so that it is no more than <i>width</i> wide and <i>height</i> high. Option <b>-C</b> centers the graphic horizontally; this is the default. <b>-L</b> and <b>-R</b> left- and right-align the graphic, respectively. <b>-I</b> indents the graphic by <i>n</i> (with a default scaling unit of <b>m</b>).</dd> 
 
<dd>To use <b>PSPIC</b> within a diversion, we recommend extending it with the following code, assuring that the diversion's width completely covers the image's width.</dd><dd> <pre>.am PSPIC
.  vpt 0
\h'(\\n[ps-offset]u + \\n[ps-deswid]u)'
.  sp -1
.  vpt 1
..
    </pre> </dd>
<dd>Failure to load <b>PSPIC</b>'s image argument is not an error. (The <b>psbb</b> request does issue an error diagnostic.) To make such a failure fatal, append to the <b>pspic*error-hook</b> macro.</dd><dd> <pre>.am pspic*error-hook
.  ab
..
    </pre> </dd></dl> <dl> 
<dt><i>ptx</i></dt> 
<dd>provides a macro, <b>xx</b>, to format permuted index entries as produced by the GNU <i><a href="/docs/linux/man/1-ptx/">ptx</a></i>(1) program. If your formatting needs differ, copy the macro into your document and adapt it.</dd> 
<dt><i>rfc1345</i></dt> 
<dd>defines special character escape sequences named for the glyph mnemonics specified in RFC 1345 and the digraph table of the Vim text editor. See <i>groff_rfc1345</i>(7).</dd> 
<dt><i>sboxes</i></dt> 
<dd>offers an interface to the “<b>pdf: background</b>” device extension command supported by <i><a href="/docs/linux/man/1-gropdf/">gropdf</a></i>(1). Using this package, <i>groff ms</i> documents can draw colored rectangles beneath any output.</dd>
</dl> <dl> 
<dt><b>.BOXSTART SHADED </b><i>color </i><b>OUTLINED </b><i>color </i><b>INDENT </b><i>size </i><b>WEIGHT </b><i>size</i></dt> 
<dd>begins a box, where the argument after <b>SHADED</b> gives the fill color and that after <b>OUTLINED</b> the border color. Omit the former to get a borderless filled box and the latter for a border with no fill. The specified <b>WEIGHT</b> is used if the box is <b>OUTLINED</b>.</dd>
<dd><b>INDENT</b> precedes a value that leaves a gap between the border and the contents inside the box.</dd> 
 
<dd>Each <i>color</i> must be a defined <i>groff</i> color name, and each <i>size</i> a valid <i>groff</i> numeric expression. The keyword/value pairs can be specified in any order.</dd><dd>Boxes can be stacked, so you can start a box within another box; usually the later boxes would be smaller than the containing box, but this is not enforced. When using <b>BOXSTART</b>, the left position is the current indent minus the <b>INDENT</b> in the command, and the right position is the left position (calculated above) plus the current line length and twice the indent.</dd></dl> <dl> 
<dt><b>.BOXSTOP</b></dt> 
<dd>takes no parameters. It closes the most recently started box at the current vertical position after adding its <b>INDENT</b> spacing.</dd>
<dd>Your <i>groff</i> documents can conditionally exercise the <i>sboxes</i> macros. The register <b>GSBOX</b> is defined if the package is loaded, and interpolates a true value if the <b>pdf</b> output device is in use.</dd> 
 
<dd><i>sboxes</i> furthermore hooks into the <i><a href="/docs/linux/man/7-groff_ms/">groff_ms</a></i>(7) package to receive notifications when footnotes are growing, so that it can close boxes on a page before footnotes are printed. When that condition obtains, <i>sboxes</i> will close open boxes two points above the footnote separator and re-open them on the next page. (This amount probably will not match the box's <b>INDENT</b>.)</dd> 
 
<dd>See “Using PDF boxes with <i>groff</i> and the <i>ms</i> macros” for a demonstration.</dd></dl>
<dl> 
<dt><i>trace</i></dt> 
<dd>aids the debugging of <i>groff</i> documents by tracing macro calls. See <i><a href="/docs/linux/man/7-groff_trace/">groff_trace</a></i>(7).</dd> 
<dt><i>www</i></dt> 
<dd>defines macros corresponding to HTML elements. See <i><a href="/docs/linux/man/7-groff_www/">groff_www</a></i>(7).</dd>
</dl> <h2>Naming</h2>
<p>AT&amp;T <i>nroff</i> and <i>troff</i> were implemented before the conventions of the modern C <i><a href="/docs/linux/man/3-getopt/">getopt</a></i>(3) call evolved, and used a naming scheme for macro packages that looks oddly terse to modern eyes. The formatter's <b>-m</b> option was the main means of loading a macro package, and its argument had to follow immediately without intervening space. This looked like a long option name preceded by a single minus—a sensation in the computer stone age. Macro packages therefore came to be known by names that started with the letter “m”, which was omitted from the name of the macro file as stored on disk. For example, the manuscript macro package was stored as <i>tmac.s</i> and loaded with the option <b>-ms</b>. It has since become conventional in operating systems to use a suffixed file name extension to suggest a file type or format, thus we see <i>roff</i> documents with names ending in <i>.man</i>, <i>.me</i>, and so on. <br/>
</p>
<p><i>groff</i> commands permit space between an option and its argument. The syntax “<b>groff -m s</b>” makes the macro file name more clear but may surprise users familiar with the original convention, unaware that the package's “real” name was “s” all along. For such packages of long pedigree, <i>groff</i> accommodates different users' expectations by supplying wrapper macro files that load the desired file with <b>mso</b> requests. Thus, all of “<b>groff -m s</b>”, “<b>groff -m ms</b>”, “<b>groff -ms</b>”, and “<b>groff -mms</b>” serve to load the manuscript macros.</p> <h2>Inclusion</h2>
<p>The traditional method of employing a macro package is to specify the “<b>-m</b> <i>package</i>” option to the formatter, which then reads <i>package</i>'s macro file prior to any input. Historically, <i>package</i> was sought in a file named <i>tmac.</i>package (that is, with a “<b>tmac.</b>” prefix). GNU <i>troff</i> searches for package<i>.tmac</i> in the macro path; if not found, it looks for <i>tmac.</i>package instead, and vice versa.</p>
<p>Alternatively, one could include a macro file with the request “<b>so</b> <i>file-name</i>”; the argument is resolved as <i><a href="/docs/linux/man/3-fopen/">fopen</a></i>(3) would, from the current working directory of the formatter. This approach was inadequate to locate macro packages, since systems stored them in varying locations. GNU <i>troff</i> offers an improved feature in the similar request “<b>mso</b> <i>package-file-name</i>”, which searches the macro path for <i>package-file-name</i>. Because its argument is a file name, its “<b>.tmac</b>” component must be included for the file to be found.</p>
<p>If a sourced file requires preprocessing, for example if it includes <i>tbl</i> tables or <i>eqn</i> equations, the preprocessor <i><a href="/docs/linux/man/1-soelim/">soelim</a></i>(1) must be used. This can be achieved with a pipeline or by specifying the <b>-s</b> option to <i><a href="/docs/linux/man/1-groff/">groff</a></i>(1). <i><a href="/docs/linux/man/1-man/">man</a></i>(1) librarian programs typically run <i>soelim</i> automatically. (As a rule, macro packages themselves do not require preprocessing.)</p> <h2>Writing macros</h2>
<p>A <i><a href="/docs/linux/man/7-roff/">roff</a></i>(7) document is a text file that is enriched by predefined formatting constructs, such as requests, escape sequences, strings, numeric registers, and macros from a macro package. <i><a href="/docs/linux/man/7-roff/">roff</a></i>(7) describes these elements.</p>
<p>To give a document a personal style, it is most useful to extend the existing elements by defining some macros for repeating tasks; the best place for this is near the beginning of the document or in a separate file.</p>
<p>Macros without arguments are just like strings. But the full power of macros occurs when arguments are passed with a macro call. Within the macro definition, the arguments are available as the escape sequences <b>\$1</b>, ..., <b>\$9</b>, <b>\$[</b>...<b>]</b>, <b>\$*</b>, and <b>\$@</b>, the name under which the macro was called is in <b>\$0</b>, and the number of arguments is in register <b>\n[.$]</b>; see <i><a href="/docs/linux/man/7-groff/">groff</a></i>(7).</p> <h3>Drafting macros</h3>
<p>One approach temporarily disables escape sequences by bracketing a macro definition with <b>eo</b> and <b>ec</b> requests.</p> <pre>.eo
.ds midpart was called with the following
.de print_args
\f[I]\$0\f[] \*[midpart] \n[.$] arguments: \$*
..
.ec
</pre> <p>The above procedure has limitations; it is unsuitable for a macro that requires certain interpolations at the time it is defined, or for indirect definitions of identifiers. See section “Copy mode” of <i><a href="/docs/linux/man/7-groff/">groff</a></i>(7). In such cases, you might define and test the macro with the escape character doubled before escape sequences that are interpreted even in copy mode, then bracket it with <b>eo</b> and <b>ec</b> requests, un-double the escape characters, then test again.</p> <h3>Tips for macro definitions</h3>
<dl> 
<dt>•</dt> 
<dd>Use only control lines in macro definitions; that is, start every input line with a control character. <i>groff</i>'s <b>nop</b> request makes use of text lines unnecessary.</dd>
<dd> <pre>.de Text
.  if (\\n[.$] == 0) \
.    return
.  nop \&amp;\\$*\&amp;
..
    </pre> </dd></dl> <dl> 
<dt>•</dt> 
<dd>Write a comment macro that works in both draft and non-draft modes; since the escape character is disabled in draft mode, trouble might occur when comment escape sequences are used.</dd>
<dd> <pre>.de c
..
.c This is my comment.
    </pre> </dd></dl> <ul> <li>Comment lengthy macro definitions.</li> <li>Use empty requests, and indentation after control characters, to clarify a macro's structure.</li>
</ul> <h2>Authors</h2>
<p>This document was written by <a href="mailto:wl@gnu.org">Werner Lemberg</a> and <a href="mailto:g.branden.robinson@gmail.com">G. Branden Robinson</a>.</p> <h2>See also</h2>
<p><i>Groff: The GNU Implementation of troff</i>, by Trent A. Fisher and Werner Lemberg, is the primary <i>groff</i> manual. You can browse it interactively with “info groff”.</p>
<dl> 
<dt><i><a href="/docs/linux/man/1-groff/">groff</a></i>(1)</dt> 
<dd>is an overview of the <i>groff</i> system.</dd> 
<dt><i><a href="/docs/linux/man/7-groff_man/">groff_man</a></i>(7),</dt> 
 
<dt><i><a href="/docs/linux/man/7-groff_mdoc/">groff_mdoc</a></i>(7),</dt> 
 
<dt><i><a href="/docs/linux/man/7-groff_me/">groff_me</a></i>(7),</dt> 
 
<dt><i><a href="/docs/linux/man/7-groff_mm/">groff_mm</a></i>(7),</dt> 
 
<dt><i><a href="/docs/linux/man/7-groff_mom/">groff_mom</a></i>(7),</dt> 
 
<dt><i><a href="/docs/linux/man/7-groff_ms/">groff_ms</a></i>(7),</dt> 
 
<dt><i>groff_rfc1345</i>(7),</dt> 
 
<dt><i><a href="/docs/linux/man/7-groff_trace/">groff_trace</a></i>(7),</dt> 
 
<dt>and</dt> 
 
<dt><i><a href="/docs/linux/man/7-groff_www/">groff_www</a></i>(7)</dt> 
<dd>are <i>groff</i> macro packages.</dd> 
<dt><i><a href="/docs/linux/man/7-groff/">groff</a></i>(7)</dt> 
<dd>summarizes the language recognized by GNU <i>troff</i>.</dd> 
<dt><i><a href="/docs/linux/man/1-troff/">troff</a></i>(1)</dt> 
<dd>documents the default macro file search path.</dd>
</dl>
