---

title: "pstoedit(1)"
name: "pstoedit"
section: "1"
letter: "p"
url: "/docs/linux/man/1-pstoedit/"
description: "pstoedit – a tool converting PostScript files into various vector graphic formats"
---

<p>pstoedit – a tool converting PostScript files into various vector graphic formats</p> <h2>SYNOPSIS</h2>
<h3>FROM A COMMAND SHELL</h3><p>pstoedit [-v -help]</p><p>pstoedit The following options are available: [-include filename] [-df font name] [-nomaptoisolatin1] [-dis] [-pngimage filename] [-q] [-nq] [-nc] [-mergelines] [-filledrecttostroke] [-mergetext] [-dt] [-adt] [-ndt] [-dgbm] [-correctdefinefont] [-pti] [-pta] [-xscale number] [-yscale number] [-xshift number] [-yshift number] [-centered] [-minlinewidth number] [-pagenumberformat page number format specification] [-split] [-v] [-vl ] [-usebbfrominput] [-ssp] [-sfill] [-uchar character] [-nb] [-rdb] [-page page number] [-flat flatness factor] [-sclip] [-ups] [-usefinddevice] [-rgb] [-useagl] [-noclip] [-t2fontsast1] [-keep] [-debugfonthandling] [-gstest] [-fakedateandversion] [-nfr] [-glyphs] [-useoldnormalization] [-rotate angle (0-360)] [-fontmap name of font map file for pstoedit] [-pagesize page format] [-help] [-bo] [-psarg argument string] [-pslanguagelevel PostScript Language Level 1, 2, or 3 to be used.] -f "format[:options]" [-gs either full path to the Ghostscript executable/DLL or - for Windows - just a version number (e.g. 10.01.0), in which case the version is used to look up the path from the registry.] [-gsregbase Ghostscript base registry path] [ inputfile [outputfile] ]</p><h3>FROM PSTOEDITQTGUI</h3><p>PstoeditQtGui provides an alternative to the command driven operation. The GUI provides access to almost all options and features that are supported by pstoedit. In addition it supports the conversion of multiple files in one job and also provides some shortcuts to some of Ghostscript's high level output devices.</p><p>The GUI is implemented using QT (https://www.qt.io).</p><p>The various options provided by pstoedit are displayed in different tabs in the GUI according to their category. A link to a more detailed description of each option into this manual is provided with each option in the GUI.</p><p>Side note: None of the options are "hard coded" into the GUI. Instead the meta information is retrieved from pstoedit itself. By this the GUI is always up to date with respect to the options and formats provided by pstoedit.</p><h2>DESCRIPTION</h2> <h3>RELEASE LEVEL</h3>
<p>This man-page documents release 4.3 of pstoedit.</p> <h3>USE</h3>
<p>pstoedit converts PostScript files into various vector graphics formats. The resulting files can be edited or imported into various drawing packages. Type</p>
<p><b>pstoedit -help</b></p>
<p>for a list of supported output formats. Pstoedit comes with a large set of format drivers built into in the binary.</p> <h3>PRINCIPLE OF CONVERSION</h3>
<p>pstoedit works by redefining some of PostScript's basic drawing operators, such as <b>stroke</b> or <b>show</b> (bitmaps drawn by the image operator are not supported by all output formats.) After redefining these operators, the PostScript file that needs to be converted is processed by a PostScript interpreter, e.g., Ghostscript (<i><a href="/docs/linux/man/1-gs/">gs</a></i>(1)). You normally need to have a PostScript interpreter installed in order to use this program. However, you can perform some &quot;back end only&quot; processing of files following the conventions of the pstoedit intermediate format by specifying the <b>-bo</b> option. See &quot;Available formats and their specific options&quot; below.</p>
<p>The output that is written by the interpreter due to the redefinition of the drawing operators is a kind of 'flat' PostScript file containing only simple operations such as moveto, lineto, show, etc. You can view this file using the <b>-f debug</b> option.</p>
<p>This output is read by the end-processing functions of pstoedit and triggers the drawing functions in the selected output format driver sometimes called also &quot;back-end&quot;.</p> <h3>NOTES ON GHOSTSCRIPT</h3>
<p>Although pstoedit was designed to allow the use of any kind of PostScript interpreter, it has only been tested in combination with Ghostscript (<b>https://ghostscript.com</b>).</p>
<p>Up to version 9.55 of Ghostscript, it's PDF interpreter was implemented in PostScript itself. That allowed pstoedit to handle PDF files in the same way as PostScript files since the same mechanisms for intercepting the drawing operations could be used.</p>
<p>However, from version 9.56 on, the PDF interpreter of Ghostscript was implemented in C and hence the interceptions used by pstoedit are no longer effective when processing PDF files.</p>
<p>You need to convert the PDF to PostScript at first before you can convert it into another format. You can use Ghostscript for that or also use the gs:ps2write (<b>-f gs:ps2write</b>) driver from pstoedit.</p> <h2>OPTIONS</h2> <h3>GENERAL OPTIONS</h3>
<p>The following options are available:</p>
<dl> 
<dt>[<b>-include</b><i> filename</i>]</dt> 
<dd> <p>This option allows specifying an additional PostScript file that will be executed just before the normal input is read. This is helpful for including specific page settings or for disabling potentially unsafe PostScript operators, e.g., file, renamefile, or deletefile.</p> </dd> 
<dt>[<b>-xscale</b><i> number</i>]</dt> 
<dd> <p>scale by a factor in x-direction</p> </dd> 
<dt>[<b>-yscale</b><i> number</i>]</dt> 
<dd> <p>scale by a factor in y-direction</p> </dd> 
<dt>[<b>-xshift</b><i> number</i>]</dt> 
<dd> <p>shift image in x-direction</p> </dd> 
<dt>[<b>-yshift</b><i> number</i>]</dt> 
<dd> <p>shift image in y-direction</p> </dd> 
<dt>[<b>-centered</b>]</dt> 
<dd> <p>center image before scaling or shifting</p> </dd> 
<dt>[<b>-minlinewidth</b><i> number</i>]</dt> 
<dd> <p>minimal line width. All lines thinner than this will be drawn in this line width - especially zero-width lines</p> </dd> 
<dt>[<b>-pagenumberformat</b><i> page number format specification</i>]</dt> 
<dd> <p>format specification for page numbers in filename if -split is used. The specification is used to create the page number using sprintf. The specification shall not include the leading % nor the trailing d. Default is empty string which results in formatting the page number using %d. This results in page numbers like 1, 2, ..., 10. Sometimes you may want to have fixed length with leading 0, so you might want to specify 02 which means 2 digits with leading 0.</p> </dd> 
<dt>[<b>-split</b>]</dt> 
<dd> <p>Create a new file for each page of the input. For this the output filename must contain a %d which is replaced with the current page number. This option is automatically switched on for output formats that do not support multiple pages within one file, e.g. fig or gnuplot.</p> </dd> 
<dt>[<b>-usebbfrominput</b>]</dt> 
<dd> <p>If specified, pstoedit uses the BoundingBox as is (hopefully) found in the input file instead of one that is calculated by its own.</p> </dd> 
<dt>[<b>-page</b><i> page number</i>]</dt> 
<dd> <p>Select a single page from a multi-page PostScript or PDF file.</p> </dd> 
<dt>[<b>-rgb</b>]</dt> 
<dd> <p>Since version 3.30 pstoedit uses the CMYK colors internally. The -rgb option turns on the old behavior to use RGB values.</p> </dd> 
<dt>[<b>-useagl</b>]</dt> 
<dd> <p>use Adobe Glyph List instead of the ISO Latin-1 table (this is experimental)</p> </dd> 
<dt>[<b>-noclip</b>]</dt> 
<dd> <p>do not use clipping (relevant only if output format supports clipping at all)</p> </dd> 
<dt>[<b>-rotate</b><i> angle (0-360)</i>]</dt> 
<dd> <p>Rotate image by angle.</p> </dd> 
<dt>[<b>-pagesize</b><i> page format</i>]</dt> 
<dd> <p>set page size for output medium. This option sets the page size for the output medium. Currently this is just used by the libplot output format driver, but might be used by other output format drivers in future. The page size is specified in terms of the usual page size names, e.g. letter or a4.</p> </dd> 
<dt>[<b>-help</b>]</dt> 
<dd> <p>show the help information</p> </dd> 
<dt>[<b>-bo</b>]</dt> 
<dd> <p>You can run backend processing only (without the PostScript interpreter frontend) by first running <b>pstoedit</b> <b>-f dump</b> <i>infile</i> <i>dumpfile</i> and then running <b>pstoedit</b> <b>-f</b><i> format</i> <b>-bo</b> <i>dumpfile</i> <i>outfile</i>.</p> </dd> 
<dt>[<b>-psarg</b><i> argument string</i>]</dt> 
<dd> <p>The string given with this option is passed directly to Ghostscript when Ghostscript is called to process the PostScript file for pstoedit. For example: <b>-psarg</b><b> &quot;</b><b>-r300x300</b><b>&quot;</b>. This causes the resolution to be changed to 300x300 dpi. (With older versions of Ghostscript, changing the resolution this way has an effect only if the <b>-dis</b> option is given.) If you want to pass multiple options to Ghostscript you can use multiple -psarg options <b>-psarg opt1</b> <b>-psarg opt2</b> <b>-psarg opt2</b>. See the Ghostscript manual for other possible options.</p> </dd> 
<dt>[<b>-pslanguagelevel</b><i> PostScript Language Level 1, 2, or 3 to be used.</i>]</dt> 
<dd> <p>PostScript Language Level 1, 2, or 3 to be used. You can switch Ghostscript into PostScript Level 1 only mode by <b>-pslanguagelevel 1</b>. This can be useful for example if the PostScript file to be converted uses some Level 2 specific custom color models that are not supported by pstoedit. However, this requires that the PostScript program checks for the PostScript level supported by the interpreter and &quot;acts&quot; accordingly. The default language level is 3.</p> </dd> 
<dt><b>-f</b><i> &quot;format[:options]&quot;</i></dt> 
<dd> <p>target output format recognized by pstoedit. Since other format drivers can be loaded dynamically, type pstoedit -help to get a full list of formats. See &quot;Available formats and their specific options&quot; below for an explanation of the [<i>:options</i>] to <b>-f</b> format. If the format option is not given, pstoedit tries to guess the target format from the suffix of the output filename. However, in a lot of cases, this is not a unique mapping and hence pstoedit demands the <b>-f</b> option.</p> </dd> 
<dt>[<b>-gs</b><i> either full path to the Ghostscript executable/DLL or - for Windows - just a version number (e.g. 10.01.0), in which case the version is used to look up the path from the registry.</i>]</dt> 
<dd> <p>tells pstoedit which Ghostscript executable/DLL to use - overwrites the internal search heuristic</p> </dd> 
<dt>[<b>-gsregbase</b><i> Ghostscript base registry path</i>]</dt> 
<dd> <p>registry path to use as a base path when searching Ghostscript interpreter. This option provides means to specify a registry key under HKLM/Software where to search for GS interpreter key, version and GS_DLL / GS_LIB values. Example: &quot;-gsregbase MyCompany&quot; means that HKLM/Software/MyCompany/GPL Ghostscript would be searched instead of HKLM/Software/GPL Ghostscript.</p> </dd>
</dl> <h3>TEXT AND FONT HANDLING RELATED OPTIONS</h3>
<p>The following options are available:</p>
<dl> 
<dt>[<b>-df</b><i> font name</i>]</dt> 
<dd> <p>Sometimes fonts embedded in a PostScript program do not have a fontname. For example, this happens in PostScript files generated by <i><a href="/docs/linux/man/1-dvips/">dvips</a></i>(1). In such a case pstoedit uses a replacement font. The default for this is Courier. Another font can be specified using the <b>-df</b> option. <b>-df Helvetica</b> causes all unnamed fonts to be replaced by Helvetica.</p> </dd> 
<dt>[<b>-nomaptoisolatin1</b>]</dt> 
<dd> <p>Normally pstoedit maps all character codes to the ones defined by the ISO Latin1 encoding. If you specify <b>-nomaptoisolatin1</b> then the encoding from the input PostScript is passed unchanged to the output. This may result in strange text output but on the other hand may be the only way to get some fonts converted appropriately. Try what fits best to your concrete case.</p> </dd> 
<dt>[<b>-pngimage</b><i> filename</i>]</dt> 
<dd> <p>for debugging purpose mainly. Write result of processing also to a PNG file</p> </dd> 
<dt>[<b>-dt</b>]</dt> 
<dd> <p>draw text. Text is drawn as polygons. This might produce a large output file. This option is automatically switched on if the selected output format does not support text, e.g. <i><a href="/docs/linux/man/1-gnuplot/">gnuplot</a></i>(1).</p> </dd> 
<dt>[<b>-adt</b>]</dt> 
<dd> <p>automatic draw text. This option turns on the <b>-dt</b> option selectively for fonts that seem to be no normal text fonts, e.g. Symbol.</p> </dd> 
<dt>[<b>-ndt</b>]</dt> 
<dd> <p>never draw text. Fully disable the heuristics used by pstoedit to decide when to &quot;draw&quot; text instead of showing it as text. This may produce incorrect results, but in some cases it might nevertheless be useful. &quot;Use at own risk&quot;.</p> </dd> 
<dt>[<b>-dgbm</b>]</dt> 
<dd> <p>experimental - draw also bitmaps generated by fonts/glyphs</p> </dd> 
<dt>[<b>-correctdefinefont</b>]</dt> 
<dd> <p>Some PostScript files, e.g. such as generated by ChemDraw, use the PostScript definefont operator in a way that is incompatible with pstoedit's assumptions. The new font is defined by copying an old font without changing the FontName of the new font. When this option is applied, some &quot;patches&quot; are done after a definefont in order to make it again compatible with pstoedit's assumptions. This option is not enabled by default, since it may break other PostScript files. It is tested only with ChemDraw generated files.</p> </dd> 
<dt>[<b>-pti</b>]</dt> 
<dd> <p>precision text. Normally a text string is drawn as it occurs in the input file. However, in some situations, this might produce wrongly positioned characters. This is due to limitations in most output formats of pstoedit. They cannot represent text with arbitrary inter-letter spacing which is easily possible in PDF and PostScript. With <b>-pta</b>, each character of a text string is placed separately. With <b>-pti</b>, this is done only in cases when there is a non zero inter-letter spacing. The downside of &quot;precision text&quot; is a bigger file size and hard to edit text.</p> </dd> 
<dt>[<b>-pta</b>]</dt> 
<dd> <p>see -pti</p> </dd> 
<dt>[<b>-uchar</b><i> character</i>]</dt> 
<dd> <p>Sometimes pstoedit cannot map a character from the encoding used by the PostScript file to the font encoding of the target format. In this case pstoedit replaces the input character by a special character in order to show all the places that could not be mapped correctly. The default for this is a &quot;#&quot;. Using the <b>-uchar</b> option it is possible to specify another character to be used instead. If you want to use a space, use -uchar &quot; &quot;.</p> </dd> 
<dt>[<b>-t2fontsast1</b>]</dt> 
<dd> <p>Handle Type 2 fonts same as Type 1. Type 2 fonts sometimes occur as embedded fonts within PDF files. In the default mode, text using such fonts is drawn as polygons since pstoedit assumes that such a font is not available on the user's machine. If this option is set, pstoedit assumes that the internal encoding follows the same as for a standard font and generates normal text output. This assumption may not be true in all cases. But it is nearly impossible for pstoedit to verify this assumption - it would have to do a sort of OCR.</p> </dd> 
<dt>[<b>-nfr</b>]</dt> 
<dd> <p>In normal mode pstoedit replaces bitmap fonts with a font as defined by the <b>-df</b> option. This is done, because most output formats cannot handle such fonts. This behavior can be switched off using the <b>-nfr</b> option but then it strongly depends on the application reading the generated file whether the file is usable and correctly interpreted or not. Any problems are then out of control of pstoedit.</p> </dd> 
<dt>[<b>-glyphs</b>]</dt> 
<dd> <p>pass glyph names to the output format driver. So far no output format driver really uses the glyph names, so this does not have any effect at the moment. It is a preparation for future work.</p> </dd> 
<dt>[<b>-useoldnormalization</b>]</dt> 
<dd> <p>Just use this option in case the new heuristic introduced in 3.5 does not produce correct results - however, this normalization of font encoding will always be a best-effort approach since there is no real general solution to it with reasonable effort</p> </dd> 
<dt>[<b>-fontmap</b><i> name of font map file for pstoedit</i>]</dt> 
<dd> <p>The font map is a simple text file containing lines in the following format:</p> </dd>
</dl>
<p>document_font_name target_font_name <br/> Lines beginning with % are considered comments. <br/> For font names with spaces use the &quot;font name with spaces&quot; notation.</p>
<p>If a target_font_name starts with /, it is regarded as alias to a former entry.</p>
<p>Each font name found in the document is checked against this mapping and if there is a corresponding entry, the new name is used for the output.</p>
<p>If the <b>-fontmap</b> option is not specified, pstoedit automatically looks for the file <i>drivername</i>.fmp in the installation directory and uses that file as a default fontmap file if available. The installation directory is:</p>
 <dl> 
<dt><b>*</b></dt> 
<dd>MS Windows: The same directory where the pstoedit executable is located</dd> 
<dt><b>*</b></dt> 
<dd>Unix: <br/> The default installation directory. If it fails, then &lt;<i>The directory where the pstoedit executable is located</i>&gt; /../lib/</dd>
</dl> <p>The mpost.fmp in the misc directory of the pstoedit distribution is a sample map file with mappings from over 5000 PostScript font names to their TeX equivalents. This is useful because MetaPost is frequently used with TeX/LaTeX and those programs do not use standard font names. This file and the MetaPost output format driver are provided by Scott Pakin (<b>scott+ps2ed_AT_pakin.org</b>). Another example is wemf.fmp to be used under Windows. See the misc directory of the pstoedit source distribution. After loading the implicit (based on driver name) or explicit (based on the -fontmap option) font map file, a system specific map file is searched and loaded from the installation directory (unix.fmp or windows.fmp). This file can be used to redirect certain fonts to system specific names using the /AliasName notation described above.</p> <h3>DRAWING RELATED OPTIONS</h3>
<p>The following options are available:</p>
<dl> 
<dt>[<b>-nc</b>]</dt> 
<dd> <p>no curves. Normally pstoedit tries to keep curves from the input and transfers them to the output if the output format supports curves. If the output format does not support curves, then pstoedit replaces curves by a series of lines (see also <b>-flat</b> option). However, in some cases the user might wish to have this behavior also for output formats that originally support curves. This can be forced via the <b>-nc</b> option.</p> </dd> 
<dt>[<b>-mergelines</b>]</dt> 
<dd> <p>Some output formats permit the representation of filled polygons with edges that are in a different color than the fill color. Since PostScript does not support this by the standard drawing primitives directly, drawing programs typically generate two objects (the outline and the filled polygon) into the PostScript output. pstoedit is able to recombine these, if they follow each other directly and you specify <b>-mergelines</b>. However, this merging is not supported by all output formats due to restrictions in the target format.</p> </dd> 
<dt>[<b>-filledrecttostroke</b>]</dt> 
<dd> <p>Rectangles filled with a solid color can be converted to a stroked line with a width that corresponds to the width of the rectangle. This is of primary interest for output formats which do not support filled polygons at all. But it is restricted to rectangles only, i.e. it is not supported for general polygons</p> </dd> 
<dt>[<b>-mergetext</b>]</dt> 
<dd> <p>In order to produce nice looking text output, programs producing PostScript files often split words into smaller pieces which are then placed individually on adjacent positions. However, such split text is hard to edit later on and hence it is sometime better to recombine these pieces again to form a word (or even sequence of words). For this pstoedit implements some heuristics about what text pieces are to be considered parts of a split word. This is based on the geometrical proximity of the different parts and seems to work quite well so far. But there are certainly cases where this simple heuristic fails. So please check the results carefully.</p> </dd> 
<dt>[<b>-ssp</b>]</dt> 
<dd> <p>simulate subpaths. Several output formats do not support PostScript paths containing subpaths, i.e. paths with intermediate movetos. In the normal case, each subpath is treated as an independent path for such output formats. This can lead to bad looking results. The most common case where this happens is if you use the <b>-dt</b> option and show some text with letters like e, o, or b, i.e. letters that have a &quot;hole&quot;. When the <b>-ssp</b> option is set, pstoedit tries to eliminate these problems. However, this option is CPU time intensive!</p> </dd> 
<dt>[<b>-sfill</b>]</dt> 
<dd> <p>simulate filling by individual strokes.</p> </dd> 
<dt>[<b>-flat</b><i> flatness factor</i>]</dt> 
<dd> <p>If the output format does not support curves in the way PostScript does or if the <b>-nc</b> option is specified, all curves are approximated by lines. Using the <b>-flat</b> option one can control this approximation. This parameter is directly converted to a PostScript <b>setflat</b> command. Higher numbers, e.g. 10 give rougher, lower numbers, e.g. 0.1, give finer approximations.</p> </dd> 
<dt>[<b>-sclip</b>]</dt> 
<dd> <p>simulate clipping. Most output formats of pstoedit do not have native support for clipping. For that pstoedit offers an option to perform the clipping of the graphics directly without passing the clippath to the output driver. However, this results in curves being replaced by a lot of line segments and thus larger output files. So use this option only if your output looks different from the input due to clipping. In addition, this &quot;simulated clipping&quot; is not exactly the same as defined in PostScript. There might be lines drawn at double size. Also clipping of text is not supported unless you also use the <b>-dt</b> option.</p> </dd>
</dl> <h3>DIAGNOSTIC AND DEBUG OPTIONS</h3>
<p>The following options are available:</p>
<dl> 
<dt>[<b>-dis</b>]</dt> 
<dd> <p>Open a display during processing by Ghostscript. Some files only work correctly this way.</p> </dd> 
<dt>[<b>-q</b>]</dt> 
<dd> <p>quiet mode - do not write startup message</p> </dd> 
<dt>[<b>-nq</b>]</dt> 
<dd> <p>no exit from the PostScript interpreter. Normally Ghostscript exits after processing the pstoedit input-file. For debugging it can be useful to avoid this. If you do, you will have to type quit at the GS&gt; prompt to exit from Ghostscript.</p> </dd> 
<dt>[<b>-v</b>]</dt> 
<dd> <p>Switch on verbose mode. Some additional information is shown during processing.</p> </dd> 
<dt>[<b>-vl</b><i> </i>]</dt> 
<dd> <p>Switch on verbose mode with a given level. Some additional information is shown during processing.</p> </dd> 
<dt>[<b>-nb</b>]</dt> 
<dd> <p>Since version 3.10 pstoedit uses the -dDELAYBIND option when calling Ghostscript. Previously the -dNOBIND option was used instead but that sometimes caused problems if a user's PostScript file overloaded standard PostScript operator with totally new semantic, e.g. lt for lineto instead of the standard meaning of &quot;less than&quot;. Using <b>-nb</b> the old style can be activated again in case the -dDELAYBIND gives different results as before. In such a case please also contact the author.</p> </dd> 
<dt>[<b>-rdb</b>]</dt> 
<dd> <p>Since version 3.10 pstoedit uses the -dDELAYBIND option when calling Ghostscript. But in version 9.22 of Ghostscript, that option is not supported anymore because of security reasons. As a fallback, that version provides the REALLYDELAYBIND option and pstoedit can use this if you supply the <b>-rdb</b> option. Use this with caution as it might open security risks, e.g. a PostScript file injecting some malicious code into PostScript standard operators. However, not using this option can cause some of the PostScript drawings operations to be not seen by pstoedit, hence causing missing artefacts in the output. Later versions of Ghostscript will probably support -dDELAYBIND again. But also in that case the security risk remains. So be careful with what files you process with pstoedit and Ghostscript.</p> </dd> 
<dt>[<b>-ups</b>]</dt> 
<dd> <p>write text as plain string instead of hex string in intermediate format - normally useful for trouble shooting and debugging only.</p> </dd> 
<dt>[<b>-usefinddevice</b>]</dt> 
<dd> <p>use the ghostscript internal finddevice operator during image handling instead of standard operators - normally useful for trouble shooting and debugging only.</p> </dd> 
<dt>[<b>-keep</b>]</dt> 
<dd> <p>keep the intermediate files produced by pstoedit - for debug purposes only</p> </dd> 
<dt>[<b>-debugfonthandling</b>]</dt> 
<dd> <p>writes verbose messages related to internal font processing - for debug purposes only</p> </dd> 
<dt>[<b>-gstest</b>]</dt> 
<dd> <p>perform a basic test of the interworking with Ghostscript</p> </dd> 
<dt>[<b>-fakedateandversion</b>]</dt> 
<dd> <p>Just for regression testing - uses a constant date and version string.</p> </dd>
</dl> <h3>INPUT AND OUTFILE FILE ARGUMENTS</h3>
<p>[ inputfile [outputfile] ]</p>
<p>If neither an input nor an output file is given as argument, pstoedit works as filter reading from standard input and writing to standard output. The special filename &quot;-&quot; can also be used. It represents standard input if it is the first on the command line and standard output if it is the second. So &quot;pstoedit - output.xxx&quot; reads from standard input and writes to output.xxx</p> <h2>AVAILABLE FORMATS AND THEIR SPECIFIC OPTIONS</h2>
<p>pstoedit allows passing individual options to an output format driver. This is done by appending all options to the format specified after the <b>-f</b> option. The format specifier and its options must be separated by a colon (:). If more than one option needs to be passed to the output format driver, the whole argument to <b>-f</b> must be enclosed within double-quote characters, thus:</p>
<p><b>-f</b><i> &quot;format[:option option ...]&quot;</i></p>
<p>To see which options are supported by a specific format, type: <b>pstoedit -f format:-help</b> <br/>
</p>
<p>The following description of the different formats supported by pstoedit is extracted from the source code of the individual drivers.</p> <h3>FORMAT GROUP: PSF PS DEBUG DUMP PS2AI GS</h3>
<p>This group consists of the following variants:</p>
<dl> 
<dt>psf:</dt> 
<dd>Flattened PostScript (no curves).</dd> 
<dt>ps:</dt> 
<dd>Simplified PostScript with curves.</dd> 
<dt>debug:</dt> 
<dd>for test purposes.</dd> 
<dt>dump:</dt> 
<dd>for test purposes (same as debug).</dd> 
<dt>ps2ai:</dt> 
<dd>Adobe Illustrator via ps2ai.ps of Ghostscript.</dd> 
<dt>gs:</dt> 
<dd>any device that Ghostscript provides - use gs:format, e.g. gs:pdfwrite.</dd>
</dl>
<p>No format specific options</p> <h3>PPTX - PRESENTATIONML (POWERPOINT) FORMAT</h3>
<p>This is the format used internally by Microsoft PowerPoint. LibreOffice can also read/write PowerPoint files albeit with some lack of functionality.</p>
<p>The following driver specific options are available:</p>
<dl> 
<dt>[<b>-colors</b><i> string</i>]</dt> 
<dd> <p>&quot;original&quot; to retain original colors (default), &quot;theme&quot; to convert randomly to theme colors, or &quot;theme-lum&quot; also to vary luminance</p> </dd> 
<dt>[<b>-fonts</b><i> string</i>]</dt> 
<dd> <p>use &quot;windows&quot; fonts (default), &quot;native&quot; fonts, or convert to the &quot;theme&quot; font</p> </dd> 
<dt>[<b>-embed</b><i> string</i>]</dt> 
<dd> <p>embed fonts, specified as a comma-separated list of EOT-format font files</p> </dd> 
<dt>[<b>-keepimagefiles</b>]</dt> 
<dd> <p>do not remove the temporary PNG image files.</p> </dd>
</dl> <h3>EMF - ENHANCED MS WINDOWS METAFILE</h3>
<p>The following driver specific options are available:</p>
<dl> 
<dt>[<b>-m</b>]</dt> 
<dd> <p>map to Arial</p> </dd> 
<dt>[<b>-nf</b>]</dt> 
<dd> <p>emulate narrow fonts</p> </dd> 
<dt>[<b>-drawbb</b>]</dt> 
<dd> <p>draw bounding box</p> </dd> 
<dt>[<b>-p</b>]</dt> 
<dd> <p>prune line ends</p> </dd> 
<dt>[<b>-nfw</b>]</dt> 
<dd> <p>Newer versions of MS Windows (2000, XP, Vista, 7, ...) will not accept WMF/EMF files generated when this option is set and the input contains text. But if this option is not set, then the WMF/EMF driver will estimate interletter spacing of text using a very coarse heuristic. This may result in ugly looking output. On the other hand, OpenOffice can still read EMF/WMF files where pstoedit delegates the calculation of the inter letter spacing to the program reading the WMF/EMF file. So if the generated WMF/EMF file shall never be processed under MS Windows, use this option. If WMF/EMF files with high precision text need to be generated under *nix the only option is to use the -pta option of pstoedit. However that causes every text to be split into single characters which makes the text hard to edit afterwards. Hence the -nfw option provides a sort of compromise between portability and nice to edit but still nice looking text. Again - this option has no meaning when pstoedit is executed under MS Windows anyway. In that case the output is portable but nevertheless not split and still looks fine.</p> </dd> 
<dt>[<b>-winbb</b>]</dt> 
<dd> <p>let the MS Windows API calculate the Bounding Box (MS Windows only)</p> </dd> 
<dt>[<b>-OO</b>]</dt> 
<dd> <p>generate OpenOffice compatible EMF file</p> </dd>
</dl> <h3>MAGICK - MAGICK DRIVER COMPATIBLE WITH VERSION 7.1.2 OF IMAGEMAGICK.</h3>
<p>This driver uses the C++ API of ImageMagick or GraphicsMagick to finally produce different output formats. The output format is determined automatically by Image-/GraphicsMagick based on the suffix of the output filename. So an output file test.png will force the creation of an image in PNG format. This binary of pstoedit was compiled against version 7.1.2 of ImageMagick.</p>
<p>No format specific options</p> <h3>FORMAT GROUP: GMFA GMFB PLOT PLOT-PNM PLOT-CGM PLOT-AI PLOT-SVG PLOT-PS PLOT-FIG PLOT-PCL PLOT-HPGL PLOT-TEK</h3>
<p>This group consists of the following variants:</p>
<dl> 
<dt>gmfa:</dt> 
<dd>ASCII GNU metafile.</dd> 
<dt>gmfb:</dt> 
<dd>binary GNU metafile.</dd> 
<dt>plot:</dt> 
<dd>GNU libplot output types, e.g. plot:-plotformat X.</dd> 
<dt>plot-pnm:</dt> 
<dd>pnm via GNU libplot.</dd> 
<dt>plot-cgm:</dt> 
<dd>cgm via GNU libplot.</dd> 
<dt>plot-ai:</dt> 
<dd>ai via GNU libplot.</dd> 
<dt>plot-svg:</dt> 
<dd>svg via GNU libplot.</dd> 
<dt>plot-ps:</dt> 
<dd>ps via GNU libplot.</dd> 
<dt>plot-fig:</dt> 
<dd>fig via GNU libplot.</dd> 
<dt>plot-pcl:</dt> 
<dd>pcl via GNU libplot.</dd> 
<dt>plot-hpgl:</dt> 
<dd>hpgl via GNU libplot.</dd> 
<dt>plot-tek:</dt> 
<dd>tek via GNU libplot.</dd>
</dl>
<p>The following driver specific options are available in this group:</p>
<dl> 
<dt>[<b>-plotformat</b><i> string</i>]</dt> 
<dd> <p>plotutil format to generate</p> </dd>
</dl> <h3>SAMPLE - SAMPLE DRIVER</h3>
<p>This is a long description for the sample driver</p>
<p>The following driver specific options are available:</p>
<dl> 
<dt>[<b>-sampleoption</b><i> integer</i>]</dt> 
<dd> <p>just an example</p> </dd>
</dl> <h3>IDRAW - INTERVIEWS DRAW FORMAT (EPS)</h3>
<p>No format specific options</p> <h3>FORMAT GROUP: FIG XFIG TFIG</h3>
<p>This group consists of the following variants:</p>
<dl> 
<dt>fig:</dt> 
<dd>.fig format for xfig.</dd> 
<dt>xfig:</dt> 
<dd>.fig format for xfig.</dd> 
<dt>tfig:</dt> 
<dd>.fig format for xfig - test only version.</dd>
</dl>
<p>The xfig format driver supports special fontnames, which may be produced by using a fontmap file. The following types of names are supported: <br/>
</p>
<pre>General notation:
&quot;PostScript Font Name&quot; ((LaTeX|PostScript|empty)(::special)::)XFigFontName
Examples:
Helvetica LaTeX::SansSerif
Courier LaTeX::special::Typewriter
GillSans &quot;AvantGarde Demi&quot;
Albertus PostScript::special::&quot;New Century Schoolbook Italic&quot;
Symbol ::special::Symbol (same as PostScript::special::Symbol)
</pre><p>See also the file examplefigmap.fmp in the misc directory of the pstoedit source distribution for an example font map file for xfig. Please note that the fontname has to be among those supported by xfig. See - <b>https://mcj.sourceforge.net/fig-format.html</b> for a list of legal font names</p><p>The following driver specific options are available in this group:</p>
<dl> 
<dt>[<b>-startdepth</b><i> number</i>]</dt> 
<dd> <p>set the initial depth (default 999)</p> </dd> 
<dt>[<b>-metric</b>]</dt> 
<dd> <p>switch to centimeter display (default inches)</p> </dd> 
<dt>[<b>-usecorrectfontsize</b>]</dt> 
<dd> <p>do not scale fonts for xfig. Use this if you also use this option with xfig</p> </dd> 
<dt>[<b>-depth</b><i> number</i>]</dt> 
<dd> <p>set the page depth in inches (default 11)</p> </dd>
</dl> <h3>TGIF - TGIF .OBJ FORMAT</h3>
<p>The following driver specific options are available:</p>
<dl> 
<dt>[<b>-ta</b>]</dt> 
<dd> <p>text as attribute</p> </dd>
</dl> <h3>GNUPLOT - GNUPLOT FORMAT</h3>
<p>No format specific options</p> <h3>FORMAT GROUP: SVG XAML</h3>
<p>This group consists of the following variants:</p>
<dl> 
<dt>svg:</dt> 
<dd>Scalable Vector Graphics.</dd> 
<dt>xaml:</dt> 
<dd>eXtensible Application Markup Language.</dd>
</dl>
<p>The following driver specific options are available in this group:</p>
<dl> 
<dt>[<b>-localdtd</b>]</dt> 
<dd> <p>use local DTD</p> </dd> 
<dt>[<b>-standalone</b>]</dt> 
<dd> <p>create stand-alone type svg</p> </dd> 
<dt>[<b>-withdtd</b>]</dt> 
<dd> <p>write DTD</p> </dd> 
<dt>[<b>-withgrouping</b>]</dt> 
<dd> <p>write also ordinary save/restores as SVG group</p> </dd> 
<dt>[<b>-nogroupedpath</b>]</dt> 
<dd> <p>do not write a group around paths</p> </dd> 
<dt>[<b>-noviewbox</b>]</dt> 
<dd> <p>do not write a view box</p> </dd> 
<dt>[<b>-texmode</b>]</dt> 
<dd> <p>TeX mode</p> </dd> 
<dt>[<b>-imagetofile</b>]</dt> 
<dd> <p>write raster images to separate files instead of embedding them</p> </dd> 
<dt>[<b>-notextrendering</b>]</dt> 
<dd> <p>do not write textrendering attribute</p> </dd> 
<dt>[<b>-border</b><i> number</i>]</dt> 
<dd> <p>additional border to draw around bare bounding box (in percent of width and height)</p> </dd> 
<dt>[<b>-title</b><i> string</i>]</dt> 
<dd> <p>text to use as title for the generated document</p> </dd>
</dl> <h3>SVM - STARVIEW/OPENOFFICE.ORG METAFILE</h3>
<p>StarView/OpenOffice.org metafile, readable from OpenOffice.org 1.0/StarOffice 6.0 and above.</p>
<p>The following driver specific options are available:</p>
<dl> 
<dt>[<b>-m</b>]</dt> 
<dd> <p>map to Arial</p> </dd> 
<dt>[<b>-nf</b>]</dt> 
<dd> <p>emulate narrow fonts</p> </dd>
</dl> <h3>VTK - VTK DRIVER</h3>
<p>this is a long description for the VTKe driver</p>
<p>The following driver specific options are available:</p>
<dl> 
<dt>[<b>-VTKeoption</b><i> integer</i>]</dt> 
<dd> <p>just an example</p> </dd>
</dl> <h3>TK - TK AND/OR TK.PPLET SOURCE CODE</h3>
<p>The following driver specific options are available:</p>
<dl> 
<dt>[<b>-R</b>]</dt> 
<dd> <p>swap HW</p> </dd> 
<dt>[<b>-I</b>]</dt> 
<dd> <p>no impress</p> </dd> 
<dt>[<b>-n</b><i> string</i>]</dt> 
<dd> <p>tagnames</p> </dd>
</dl> <h3>CFDG - CONTEXT FREE DESIGN GRAMMAR</h3>
<p>Context Free Design Grammar, usable by Context Free Art (http://www.contextfreeart.org/)</p>
<p>No format specific options</p> <h3>GSCHEM - GSCHEM FORMAT</h3>
<p>See also: <b>http://wiki.geda-project.org/geda:gaf</b></p>
<p>No format specific options</p> <h3>PCB-RND - PCB-RND FORMAT</h3>
<p>See also: <b>http://repo.hu/projects/pcb-rnd</b> and <b>http://www.penguin.cz/~utx/pstoedit-pcb/</b></p>
<p>The following driver specific options are available:</p>
<dl> 
<dt>[<b>-grid</b><i> double number</i>]</dt> 
<dd> <p>attempt to snap relevant output to grid (mils) and put failed objects to a different layer</p> </dd> 
<dt>[<b>-snapdist</b><i> double number</i>]</dt> 
<dd> <p>grid snap distance ratio (0 &lt; snapdist &lt;= 0.5, default 0.1)</p> </dd> 
<dt>[<b>-tshiftx</b><i> double number</i>]</dt> 
<dd> <p>additional x shift measured in target units (mils)</p> </dd> 
<dt>[<b>-tshifty</b><i> double number</i>]</dt> 
<dd> <p>additional y shift measured in target units (mils)</p> </dd> 
<dt>[<b>-mm</b>]</dt> 
<dd> <p>switch to metric units (mm)</p> </dd> 
<dt>[<b>-forcepoly</b>]</dt> 
<dd> <p>force all objects to be interpreted as polygons</p> </dd>
</dl> <h3>PCBFILL - PCB FORMAT WITH FILLS</h3>
<p>See also: <b>http://pcb.sourceforge.net</b></p>
<p>No format specific options</p> <h3>PCB - PCB FORMAT</h3>
<p>See also: <b>http://pcb.sourceforge.net</b> and <b>http://www.penguin.cz/~utx/pstoedit-pcb/</b></p>
<p>The following driver specific options are available:</p>
<dl> 
<dt>[<b>-grid</b><i> double number</i>]</dt> 
<dd> <p>attempt to snap relevant output to grid (mils) and put failed objects to a different layer</p> </dd> 
<dt>[<b>-snapdist</b><i> double number</i>]</dt> 
<dd> <p>grid snap distance ratio (0 &lt; snapdist &lt;= 0.5, default 0.1)</p> </dd> 
<dt>[<b>-tshiftx</b><i> double number</i>]</dt> 
<dd> <p>additional x shift measured in target units (mils)</p> </dd> 
<dt>[<b>-tshifty</b><i> double number</i>]</dt> 
<dd> <p>additional y shift measured in target units (mils)</p> </dd> 
<dt>[<b>-mm</b>]</dt> 
<dd> <p>switch to metric units (mm)</p> </dd> 
<dt>[<b>-stdnames</b>]</dt> 
<dd> <p>use standard layer names instead of descriptive names</p> </dd> 
<dt>[<b>-forcepoly</b>]</dt> 
<dd> <p>force all objects to be interpreted as polygons</p> </dd>
</dl> <h3>PCBI - ENGRAVE DATA - INSULATE/PCB FORMAT</h3>
<p>No format specific options</p> <h3>FORMAT GROUP: HPGL PCL</h3>
<p>This group consists of the following variants:</p>
<dl> 
<dt>hpgl:</dt> 
<dd>HPGL code.</dd> 
<dt>pcl:</dt> 
<dd>PCL code.</dd>
</dl>
<p>The following driver specific options are available in this group:</p>
<dl> 
<dt>[<b>-penplotter</b>]</dt> 
<dd> <p>plotter is pen plotter (i.e. no support for specific line widths)</p> </dd> 
<dt>[<b>-pencolorsfromfile</b>]</dt> 
<dd> <p>read pen colors from file drvhpgl.pencolors in pstoedit's data directory</p> </dd> 
<dt>[<b>-pencolors</b><i> number</i>]</dt> 
<dd> <p>maximum number of pen colors to be used by pstoedit (default 0) -</p> </dd> 
<dt>[<b>-filltype</b><i> string</i>]</dt> 
<dd> <p>select fill type e.g. FT 1</p> </dd> 
<dt>[<b>-hpgl2</b>]</dt> 
<dd> <p>Use HPGL/2 instead of HPGL/1</p> </dd> 
<dt>[<b>-rot90</b>]</dt> 
<dd> <p>rotate hpgl by 90 degrees</p> </dd> 
<dt>[<b>-rot180</b>]</dt> 
<dd> <p>rotate hpgl by 180 degrees</p> </dd> 
<dt>[<b>-rot270</b>]</dt> 
<dd> <p>rotate hpgl by 270 degrees</p> </dd>
</dl> <h3>PIC - PIC FORMAT FOR TROFF ET.AL.</h3>
<p>The following driver specific options are available:</p>
<dl> 
<dt>[<b>-troff</b>]</dt> 
<dd> <p>troff mode (default is groff)</p> </dd> 
<dt>[<b>-landscape</b>]</dt> 
<dd> <p>landscape output</p> </dd> 
<dt>[<b>-portrait</b>]</dt> 
<dd> <p>portrait output</p> </dd> 
<dt>[<b>-keepfont</b>]</dt> 
<dd> <p>print unrecognized literally</p> </dd> 
<dt>[<b>-text</b>]</dt> 
<dd> <p>try not to make pictures from running text</p> </dd> 
<dt>[<b>-debug</b>]</dt> 
<dd> <p>enable debug output</p> </dd>
</dl> <h3>NOIXML - NEMETSCHEK NOI XML FORMAT</h3>
<p>Nemetschek Object Interface XML format</p>
<p>The following driver specific options are available:</p>
<dl> 
<dt>[<b>-r</b><i> string</i>]</dt> 
<dd> <p>Allplan resource file</p> </dd> 
<dt>[<b>-bsl</b><i> number</i>]</dt> 
<dd> <p>Bezier Split Level (default 3)</p> </dd>
</dl> <h3>LATEX2E - LaTeX2E PICTURE FORMAT</h3>
<p>The following driver specific options are available:</p>
<dl> 
<dt>[<b>-integers</b>]</dt> 
<dd> <p>round all coordinates to the nearest integer</p> </dd>
</dl> <h3>MMA - MATHEMATICA GRAPHICS</h3>
<p>The following driver specific options are available:</p>
<dl> 
<dt>[<b>-eofillfills</b>]</dt> 
<dd> <p>Filling is used for eofill (default is not to fill)</p> </dd>
</dl> <h3>ASY - ASYMPTOTE FORMAT</h3>
<p>No format specific options</p> <h3>MPOST - METAPOST FORMAT</h3>
<p>No format specific options</p> <h3>SK - SKETCH FORMAT</h3>
<p>No format specific options</p> <h3>TEXT - TEXT IN DIFFERENT FORMS</h3>
<p>The following driver specific options are available:</p>
<dl> 
<dt>[<b>-height</b><i> number</i>]</dt> 
<dd> <p>page height in terms of characters</p> </dd> 
<dt>[<b>-width</b><i> number</i>]</dt> 
<dd> <p>page width in terms of characters</p> </dd> 
<dt>[<b>-dump</b>]</dt> 
<dd> <p>dump text pieces</p> </dd>
</dl> <h3>KIL - .KIL FORMAT FOR KONTOUR</h3>
<p>No format specific options</p> <h3>PDF - ADOBE'S PORTABLE DOCUMENT FORMAT</h3>
<p>No format specific options</p> <h3>JAVA2 - JAVA 2 SOURCE CODE</h3>
<p>The following driver specific options are available:</p>
<dl> 
<dt>[<b>java_class_name</b><i> string</i>]</dt> 
<dd> <p>name of java class to generate</p> </dd>
</dl> <h3>JAVA1 - JAVA 1.PPLET SOURCE CODE</h3>
<p>The following driver specific options are available:</p>
<dl> 
<dt>[<b>java_class_name</b><i> string</i>]</dt> 
<dd> <p>name of java class to generate</p> </dd>
</dl> <h3>FORMAT GROUP: DXF DXF_14 DXF_S</h3>
<p>This group consists of the following variants:</p>
<dl> 
<dt>dxf:</dt> 
<dd>CAD exchange format version 9 - only limited features. Consider using dxf_14 instead..</dd> 
<dt>dxf_14:</dt> 
<dd>CAD exchange format version 14 supporting splines and linetypes.</dd> 
<dt>dxf_s:</dt> 
<dd>CAD exchange format version 14 supporting splines and linetypes.</dd>
</dl>
<p>The following driver specific options are available in this group:</p>
<dl> 
<dt>[<b>-polyaslines</b>]</dt> 
<dd> <p>use LINE instead of POLYLINE in DXF</p> </dd> 
<dt>[<b>-mm</b>]</dt> 
<dd> <p>use mm coordinates instead of points in DXF (mm=pt/72*25.4)</p> </dd> 
<dt>[<b>-ctl</b>]</dt> 
<dd> <p>map colors to layers</p> </dd> 
<dt>[<b>-filltohatch</b>]</dt> 
<dd> <p>generate hatch objects from fill operations (still experimental)</p> </dd> 
<dt>[<b>-splineaspolyline</b>]</dt> 
<dd> <p>approximate splines with PolyLines (only for -f dxf_s)</p> </dd> 
<dt>[<b>-splineasnurb</b>]</dt> 
<dd> <p>experimental (only for -f dxf_s)</p> </dd> 
<dt>[<b>-splineasbspline</b>]</dt> 
<dd> <p>experimental (only for -f dxf_s)</p> </dd> 
<dt>[<b>-splineassinglespline</b>]</dt> 
<dd> <p>experimental (only for -f dxf_s)</p> </dd> 
<dt>[<b>-splineasmultispline</b>]</dt> 
<dd> <p>experimental (only for -f dxf_s)</p> </dd> 
<dt>[<b>-splineasbezier</b>]</dt> 
<dd> <p>use Bezier splines in DXF format (only for -f dxf_s)</p> </dd> 
<dt>[<b>-splineprecision</b><i> number</i>]</dt> 
<dd> <p>number of samples to take from spline curve when doing approximation with -splineaspolyline or -splineasmultispline - should be =2 (default 5)</p> </dd> 
<dt>[<b>-dumplayernames</b>]</dt> 
<dd> <p>dump all layer names found to standard output</p> </dd> 
<dt>[<b>-layers</b><i> string</i>]</dt> 
<dd> <p>layers to be shown (comma separated list of layer names, no space)</p> </dd> 
<dt>[<b>-layerfilter</b><i> string</i>]</dt> 
<dd> <p>layers to be hidden (comma separated list of layer names, no space)</p> </dd>
</dl> <h3>RPL - REAL3D PROGRAMMING LANGUAGE FORMAT</h3>
<p>No format specific options</p> <h3>RIB - RENDERMAN INTERFACE BYTESTREAM</h3>
<p>No format specific options</p> <h3>LWO - LIGHTWAVE 3D OBJECT FORMAT</h3>
<p>No format specific options</p> <h3>CAIRO - CAIRO DRIVER</h3>
<p>generates compilable c code for rendering with cairo</p>
<p>The following driver specific options are available:</p>
<dl> 
<dt>[<b>-pango</b>]</dt> 
<dd> <p>use pango for font rendering</p> </dd> 
<dt>[<b>-funcname</b><i> string</i>]</dt> 
<dd> <p>sets the base name for the generated functions and variables. e.g. myfig</p> </dd> 
<dt>[<b>-header</b><i> string</i>]</dt> 
<dd> <p>sets the output file name for the generated C header file. e.g. myfig.h</p> </dd>
</dl> <h3>GCODE - EMC2 GCODE FORMAT</h3>
<p>See also: <b>http://linuxcnc.org/</b></p>
<p>No format specific options</p> <h2>NOTES ON SPECIFIC FORMATS AND DRIVERS</h2> <h3>AUTOTRACE</h3>
<p>pstoedit cooperates with autotrace. Autotrace can now produce a dump file for further processing by pstoedit using the <b>-bo</b> (back-end only) option. Autotrace is a program written by a group around Martin Weber and can be found at <b>https://sourceforge.net/projects/autotrace/</b>.</p> <h3>PS2AI</h3>
<p>The ps2ai output format driver is not a native pstoedit output format driver. It does not use the pstoedit PostScript flattener, instead it uses the PostScript program ps2ai.ps which is installed in the Ghostscript distribution directory. It is included to provide the same &quot;look-and-feel&quot; for the conversion to AI. However, lot's of files do not convert nicely or at all using ps2ai.ps. So a native pstoedit driver would be much better. Anyone out there to take this? The AI format is usable for example by Mayura Draw (<b>http://www.mayura.com</b>). Also a driver to the Mayura native format would be nice.</p>
<p>An alternative to the ps2ai based driver is available via the -f plot:ai format if the libplot(ter) is installed.</p>
<p>You should use a version of Ghostscript greater than or equal to 6.00 for using the ps2ai output format driver.</p> <h3>METAPOST</h3>
<p>Note that, as far as Scott knows, MetaPost does not support PostScript's eofill. The MetaPost output format driver just converts eofill to fill, and issues a warning if verbose is set. Fortunately, very few PostScript programs rely on the even-odd fill rule, even though many specify it.</p>
<p>For more on MetaPost see:</p>
<p><b>http://tug.org/metapost</b></p> <h3>CONTEXT FREE - CFDG</h3>
<p>The driver for the CFDG format (drvcfdg) defines one shape per page of PostScript, but only the first shape is actually rendered (unless the user edits the generated CFDG code, of course). CFDG does not support multi-page output, so this probably is a reasonable thing to do.</p>
<p>For more on Context Free see: <b>http://www.contextfreeart.org/</b></p> <h3>LaTeX2E</h3>
<dl> 
<dt><b>*</b></dt> 
<dd>LaTeX2e's picture environment is not very powerful. As a result, many elementary PostScript constructs are ignored -- fills, line thicknesses (besides &quot;thick&quot; and &quot;thin&quot;), and dash patterns, to name a few. Furthermore, complex pictures may overrun TeX's memory capacity. (The eepic package overcomes many such restrictions.)</dd> 
<dt><b>*</b></dt> 
<dd>Some PostScript constructs are not supported directly by &quot;picture&quot;, but can be handled by external packages. If a figure uses color, the top-level document will need to do a &quot;\usepackage{color}&quot; or &quot;\usepackage{xcolor}&quot;. And if a figure contains rotated text, the top-level document will need to do a &quot;\usepackage{rotating}&quot;.</dd> 
<dt><b>*</b></dt> 
<dd>All lengths, coordinates, and font sizes output by the output format driver are in terms of \unitlength, so scaling a figure is simply a matter of doing a &quot;\setlength{\unitlength}{...}&quot;.</dd> 
<dt><b>*</b></dt> 
<dd>The output format driver currently supports one output format driver specific option, &quot;integers&quot;, which rounds all lengths, coordinates, and font sizes to the nearest integer. This makes hand-editing the picture a little nicer.</dd> 
<dt><b>*</b></dt> 
<dd>Why is this output format driver useful? One answer is portability; any LaTeX2e system can handle the picture environment, even if it cannot handle PostScript graphics. (pdfLaTeX comes to mind here.) A second answer is that pictures can be edited easily to contain any arbitrary LaTeX2e code. For instance, the text in a figure can be modified to contain complex mathematics, non-Latin alphabets, bibliographic citations, or -- the real reason Scott wrote the LaTeX2e output format driver -- hyperlinks to the surrounding document (with help from the hyperref package).</dd>
</dl> <h3>CREATING A NEW OUTPUT FORMAT DRIVER</h3>
<p>To implement a new output format driver you can start from drvsampl.cpp and drvsampl.h. See also comments in drvbase.h and drvfuncs.h for an explanation of methods that should be implemented for a new output format driver.</p> <h2>ENVIRONMENT VARIABLES</h2>
<p>A default PostScript interpreter to be called by pstoedit is specified at compile time. You can overwrite the default by setting the GS environment variable to the name of a suitable PostScript interpreter.</p>
<p>You can check which name of a PostScript interpreter was compiled into pstoedit using: <b>pstoedit</b> <b>-help -v</b>.</p>
<p>See the Ghostscript manual for descriptions of environment variables used by Ghostscript, most importantly GS_FONTPATH and GS_LIB; other environment variables also affect output to display, print, and additional filtering and processing. See the related documentation.</p>
<p>pstoedit allocates temporary files using the function <i><a href="/docs/linux/man/3-tempnam/">tempnam</a></i>(3). Thus the location for temporary files might be controllable by other environment variables used by this function. See the <i><a href="/docs/linux/man/3-tempnam/">tempnam</a></i>(3) man-page for descriptions of environment variables used. On UNIX like system this is probably the TMPDIR variable, on DOS/WINDOWS either TMP or TEMP.</p> <h2>TROUBLE SHOOTING</h2>
<p>If you have problems with pstoedit first try whether Ghostscript successfully displays your file. If yes, then try <b>pstoedit</b> <b>-f ps</b> <i>infile.ps</i> <i>testfile.ps</i> and check whether <i>testfile.ps</i> still displays correctly using Ghostscript. If this file does not look correctly then there seems to be a problem with pstoedit's PostScript front-end. If this file looks good but the output for a specific format is wrong, the problem is probably in the output format driver for the specific format. In either case send bug fixes and reports to the author.</p>
<p>A common problem with PostScript files is that the PostScript file redefines one of the standard PostScript operators inconsistently. There is no effect of this if you just print the file since the original PostScript &quot;program&quot; uses these new operators in the new meaning and does not use the original ones anymore. However, when run under the control of pstoedit, these operators are expected to work with the original semantics.</p>
<p>So far I've seen redefinitions for:</p>
<dl> 
<dt><b>*</b></dt> 
<dd>lt - &quot;less-then&quot; to mean &quot;draw a line to&quot;</dd> 
<dt><b>*</b></dt> 
<dd>string - &quot;create a string object&quot; to mean &quot;draw a string&quot;</dd> 
<dt><b>*</b></dt> 
<dd>length - &quot;get the length of e.g. a string&quot; to a &quot;float constant&quot;</dd>
</dl>
<p>I've included work-arounds for the ones mentioned above, but some others could show up in addition to those.</p> <h2>RESTRICTIONS</h2>
<dl> 
<dt><b>*</b></dt> 
<dd>Non-standard fonts (e.g. TeX bitmap fonts) are mapped to a default font which can be changed using the <b>-df</b> option. pstoedit chooses the size of the replacement font such that the width of the string in the original font is the same as with the replacement font. This is done for each text fragment displayed. Special character encoding support is limited in this case. If a character cannot be mapped into the target format, pstoedit displays a '#' instead. See also the -uchar option.</dd> 
<dt><b>*</b></dt> 
<dd>pstoedit supports bitmap graphics only for some output format drivers.</dd> 
<dt><b>*</b></dt> 
<dd>Some output format drivers, e.g. the Gnuplot output format driver or the 3D output format driver (rpl, lwo, rib) do not support text.</dd> 
<dt><b>*</b></dt> 
<dd>For most output format drivers pstoedit does not support clipping (mainly due to limitations in the target format). You can try to use the <b>-sclip</b> option to simulate clipping. However, this does not work in all cases as expected.</dd> 
<dt><b>*</b></dt> 
<dd>Special note about the Java output format drivers (java1 and java2). The java output format drivers generate a java source file that needs other files in order to be compiled and usable. These other files are Java classes (one applet and support classes) that allow stepping through the individual pages of a converted PostScript document. This applet can easily be activated from a HTML-document. See the contrib/java/java1/readme_java1.txt or contrib/java/java2/readme_java2.htm files for more details.</dd>
</dl> <h2>FAQS</h2>
<dl> 
<dt>1.</dt> 
<dd>Why do letters like O or B get strange if converted to TGIF/XFIG using the <b>-dt</b> option?</dd>
</dl>
<p>Most output format drivers do not support composite paths with intermediate gaps (moveto's) and second do not support very well the (eo)fill operators of PostScript (winding rule). For such objects pstoedit breaks them into smaller objects whenever such a gap is found. This results in the &quot;hole&quot; being filled with black color instead of being transparent. Since version 3.11 you can try the <b>-ssp</b> option in combination with the XFIG output format driver.</p>
<dl> 
<dt>2.</dt> 
<dd>Why does pstoedit produce ugly results from PostScript files generated by dvips?</dd>
</dl>
<p>This is because TeX documents usually use bitmap fonts. Such fonts cannot be used as native font in other format. So pstoedit replaces the TeX font with another native font. Of course, the replacement font will in most cases produce another look, especially if mathematical symbols are used. Try to use PostScript fonts instead of the bitmap fonts when generating a PostScript file from TeX or LaTeX.</p> <h2>AUTHOR</h2>
<p>Wolfgang Glunz, <b>wglunz35_AT_pstoedit.net</b>, <b>https://de.linkedin.com/in/wolfgangglunz</b></p> <h2>CANONICAL ARCHIVE SITE</h2>
<p><b>https://www.pstoedit.com</b></p>
<p>At this site you also find more information about pstoedit and related programs and hints how to subscribe to a mailing list in order to get informed about new releases and bug-fixes.</p>
<p>If you like pstoedit - please express so also at Facebook <b>https://www.facebook.com/pstoedit</b>.</p> <h2>ACKNOWLEDGMENTS</h2>
<dl> 
<dt><b>*</b></dt> 
<dd>Klaus Steinberger <b>Klaus.Steinberger_AT_physik.uni-muenchen.de</b> wrote the initial version of this man-page.</dd> 
<dt><b>*</b></dt> 
<dd>Lar Kaufman revised the increasingly complex command syntax diagrams and updated the structure and content of this man-page following release 2.5.</dd> 
<dt><b>*</b></dt> 
<dd>David B. Rosen <b>rosen_AT_unr.edu</b> provided ideas and some PostScript code from his ps2aplot program.</dd> 
<dt><b>*</b></dt> 
<dd>Ian MacPhedran <b>Ian_MacPhedran_AT_engr.USask.CA</b> provided the XFIG output format driver.</dd> 
<dt><b>*</b></dt> 
<dd>Carsten Hammer <b>chammer_AT_hermes.hrz.uni-bielefeld.de</b> provided the Gnuplot output format driver and the initial DXF output format driver.</dd> 
<dt><b>*</b></dt> 
<dd>Christoph Jaeschke provided the OS/2 metafile (MET) output format driver. Thomas Hoffmann <b>thoffman_AT_zappa.sax.de</b> did some further updates on the OS/2 part.</dd> 
<dt><b>*</b></dt> 
<dd>Jens Weber <b>rz47b7_AT_PostAG.DE</b> provided the MS Windows metafile (WMF) output format driver, and a graphical user interface (GUI).</dd> 
<dt><b>*</b></dt> 
<dd>G. Edward Johnson <b>lorax_AT_nist.gov</b> provided the CGM Draw library used in the CGM output format driver.</dd> 
<dt><b>*</b></dt> 
<dd>Gerhard Kircher <b>kircher_AT_edvz.tuwien.ac.at</b> provided some bug fixes.</dd> 
<dt><b>*</b></dt> 
<dd>Bill Cheng <b>bill.cheng_AT_acm.org</b> provided help with the TGIF format and some changes to TGIF to make the output format driver easier to implement.</dd> 
<dt><b>*</b></dt> 
<dd>Reini Urban <b>rurban_AT_sbox.tu-graz.ac.at</b> provided input for the extended DXF output format driver.</dd> 
<dt><b>*</b></dt> 
<dd>Glenn M. Lewis <b>glenn_AT_gmlewis.com</b> provided RenderMan (RIB), Real3D (RPL), and LightWave 3D (LWO) output format drivers.</dd> 
<dt><b>*</b></dt> 
<dd>Piet van Oostrum <b>piet_AT_cs.ruu.nl</b> made several bug fixes.</dd> 
<dt><b>*</b></dt> 
<dd>Lutz Vieweg <b>lkv_AT_mania.robin.de</b> provided several bug fixes and suggestions for improvements.</dd> 
<dt><b>*</b></dt> 
<dd>Derek B. Noonburg <b>derekn_AT_vw.ece.cmu.edu</b> and Rainer Dorsch <b>rd_AT_berlepsch.wohnheim.uni-ulm.de</b> isolated and resolved a Linux-specific core dump problem.</dd> 
<dt><b>*</b></dt> 
<dd>Rob Warner <b>rcw2_AT_ukc.ac.uk</b> made pstoedit compile under RiscOS.</dd> 
<dt><b>*</b></dt> 
<dd>Patrick Gosling <b>jpmg_AT_eng.cam.ac.uk</b> made some suggestions regarding the usage of pstoedit in Ghostscript's SAFER mode.</dd> 
<dt><b>*</b></dt> 
<dd>Scott Pakin <b>scott+ps2ed_AT_pakin.org</b> for the Idraw output format driver and the autoconf support.</dd> 
<dt><b>*</b></dt> 
<dd>Peter Katzmann <b>p.katzmann_AT_thiesen.com</b> for the HPGL output format driver.</dd> 
<dt><b>*</b></dt> 
<dd>Chris Cox <b>ccox_AT_airmail.net</b> contributed the Tcl/Tk output format driver.</dd> 
<dt><b>*</b></dt> 
<dd>Thorsten Behrens <b>Thorsten_Behrens_AT_public.uni-hamburg.de</b> and Bjoern Petersen for reworking the WMF output format driver.</dd> 
<dt><b>*</b></dt> 
<dd>Leszek Piotrowicz <b>leszek_AT_sopot.rodan.pl</b> implemented the image support for the XFIG driver and a JAVA based GUI.</dd> 
<dt><b>*</b></dt> 
<dd>Egil Kvaleberg <b>egil_AT_kvaleberg.no</b> contributed the pic output format driver.</dd> 
<dt><b>*</b></dt> 
<dd>Kai-Uwe Sattler <b>kus_AT_iti.cs.uni-magdeburg.de</b> implemented the output format driver for Kontour.</dd> 
<dt><b>*</b></dt> 
<dd>Scott Pakin, <b>scott+ps2ed_AT_pakin.org</b> provided the MetaPost and LaTeX2e and MS PowerPoint output format driver.</dd> 
<dt><b>*</b></dt> 
<dd>The MS PowerPoint driver (pptx) uses the libzip library - <b>https://libzip.org</b>. Under MS Windows, libzip and libz are linked statically into the driver DLL. Thanks to the whole libzip team. The libzip license is explained here <b>https://libzip.org/license</b>.</dd> 
<dt><b>*</b></dt> 
<dd>Burkhard Plaum <b>plaum_AT_IPF.Uni-Stuttgart.de</b> added support for complex filled paths for the XFIG output format driver.</dd> 
<dt><b>*</b></dt> 
<dd>Bernhard Herzog <b>herzog_AT_online.de</b> contributed the output format driver for sketch ( <b>http://www.skencil.org/</b> )</dd> 
<dt><b>*</b></dt> 
<dd>Rolf Niepraschk (<b>niepraschk_AT_ptb.de</b>) converted the HTML man page to LaTeX format. This allows generating the UNIX style and the HTML manual from this base format.</dd> 
<dt><b>*</b></dt> 
<dd>Several others sent smaller bug fixed and bug reports. Sorry if I do not mention them all here.</dd> 
<dt><b>*</b></dt> 
<dd>Gisbert W. Selke (<b>gisbert_AT_tapirsoft.de</b>) for the Java 2 output format driver.</dd> 
<dt><b>*</b></dt> 
<dd>Robert S. Maier (<b>rsm_AT_math.arizona.edu</b>) for many improvements on the libplot output format driver and for libplot itself.</dd> 
<dt><b>*</b></dt> 
<dd>The authors of pstotext (<b>mcjones_AT_pa.dec.com</b> and <b>birrell_AT_pa.dec.com</b>) for giving me the permission to use their simple PostScript code for performing rotation.</dd> 
<dt><b>*</b></dt> 
<dd>Daniel Gehriger <b>gehriger_AT_linkcad.com</b> for his help concerning the handling of Splines in the DXF format.</dd> 
<dt><b>*</b></dt> 
<dd>Allen Barnett <b>libemf_AT_lignumcomputing.com</b> for his work on the libEMF which allows creating WMF/EMF files under *nix systems.</dd> 
<dt><b>*</b></dt> 
<dd>Dave <b>dave_AT_opaque.net</b> for providing the libming which is a multiplatform library for generating SWF files.</dd> 
<dt><b>*</b></dt> 
<dd>Masatake Yamoto for the introduction of autoconf, automake and libtool into pstoedit</dd> 
<dt><b>*</b></dt> 
<dd>Bob Friesenhahn for his help and the building of the Magick++ API to ImageMagick.</dd> 
<dt><b>*</b></dt> 
<dd>Barak Pearlmutter from Debian for his upfront testing of new versions.</dd> 
<dt><b>*</b></dt> 
<dd>But most important: Peter Deutsch, Ken Sharp, Chris Liddell from the GhostScript team at Artifex, and Russell Lang <b>gsview_AT_ghostgum.com.au</b> for their help and answers regarding Ghostscript and gsview.</dd>
</dl> <h2>LEGAL NOTICES</h2>
<p>Trademarks mentioned are the property of their respective owners.</p>
<p>Some code incorporated in the pstoedit package is subject to copyright or other intellectual property rights or restrictions including attribution rights. See the notes in individual files.</p>
<p>pstoedit is controlled under the Free Software Foundation GNU Public License (GPL). However, this does not apply to the additional plugins.</p>
<p>Ghostscript is a redistributable software package with copyright restrictions controlled by Artifex <b>https://artifex.com/</b>.</p>
<p>pstoedit has no other relation to Ghostscript besides calling it in a subprocess.</p>
<p>The authors, contributors, and distributors of pstoedit are not responsible for its use for any purpose, or for the results generated thereby.</p>
<p>Restrictions such as the foregoing may apply in other countries according to international conventions and agreements.</p>
