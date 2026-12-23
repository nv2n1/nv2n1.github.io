---

title: "dvips(1)"
name: "dvips"
section: "1"
letter: "d"
url: "/docs/linux/man/1-dvips/"
description: "dvips – convert a TeX DVI file to PostScript"
---

<p>dvips – convert a TeX DVI file to PostScript</p> <h2>SYNOPSIS</h2>
<pre><code>dvips [OPTIONS] file[.dvi]</code></pre><h2>DESCRIPTION</h2>
<p>THIS MAN PAGE IS OBSOLETE! See the Texinfo documentation instead. You can read it either in Emacs or with the standalone <b>info</b> program.</p>
<p>The program <b>dvips</b> takes a DVI file <i>file</i>[<b>.dvi</b>] produced by TeX (or by some other processor such as GFtoDVI) and converts it to PostScript, sending the output to a file or directly to a printer. The DVI file may be specified without the <b>.dvi</b> extension. Fonts used may either be resident in the printer or defined as bitmaps in PK files, or a `virtual' combination of both. If the <b>mktexpk</b> program is installed, <b>dvips</b> will automatically invoke METAFONT to generate fonts that don't already exist.</p>
<p>For more information, see the Texinfo manual <i>dvips.texi</i>, which should be installed somewhere on your system, hopefully accessible through the standard Info tree.</p> <h2>OPTIONS</h2>
<dl> 
<dt><b>-a</b></dt> 
<dd>Conserve memory by making three passes over the .dvi file instead of two and only loading those characters actually used. Generally only useful on machines with a very limited amount of memory, like some PCs.</dd> 
<dt><b>-A</b></dt> 
<dd>Print only odd pages (TeX pages, not sequence pages).</dd> 
<dt><b>-b num</b></dt> 
<dd>Generate <i>num</i> copies of each page, but duplicating the page body rather than using the <i>#numcopies</i> option. This can be useful in conjunction with a header file setting <i>\bop-hook</i> to do color separations or other neat tricks.</dd> 
<dt><b>-B</b></dt> 
<dd>Print only even pages (TeX pages, not sequence pages).</dd> 
<dt><b>-c num</b></dt> 
<dd>Generate <i>num</i> copies of every page. Default is 1. (For collated copies, see the <i>-C</i> option below.)</dd> 
<dt><b>-C num</b></dt> 
<dd>Create <i>num</i> copies, but collated (by replicating the data in the PostScript file). Slower than the <i>-c</i> option, but easier on the hands, and faster than resubmitting the same PostScript file multiple times.</dd> 
<dt><b>-d num</b></dt> 
<dd>Set the debug flags. This is intended only for emergencies or for unusual fact-finding expeditions; it will work only if <b>dvips</b> has been compiled with the DEBUG option. If nonzero, prints additional information on standard error. For maximum information, you can use `-1'. See the Dvips Texinfo manual for more details.</dd> 
<dt><b>-D num</b></dt> 
<dd>Set the resolution in dpi (dots per inch) to <i>num</i>. This affects the choice of bitmap fonts that are loaded and also the positioning of letters in resident PostScript fonts. Must be between 10 and 10000. This affects both the horizontal and vertical resolution. If a high resolution (something greater than 400 dpi, say) is selected, the <i>-Z</i> flag should probably also be used.</dd> 
<dt><b>-e num</b></dt> 
<dd>Make sure that each character is placed at most this many pixels from its `true' resolution-independent position on the page. The default value of this parameter is resolution dependent. Allowing individual characters to `drift' from their correctly rounded positions by a few pixels, while regaining the true position at the beginning of each new word, improves the spacing of letters in words.</dd> 
<dt><b>-E</b></dt> 
<dd>makes <b>dvips</b> attempt to generate an EPSF file with a tight bounding box. This only works on one-page files, and it only looks at marks made by characters and rules, not by any included graphics. In addition, it gets the glyph metrics from the <i>tfm</i> file, so characters that lie outside their enclosing <i>tfm</i> box may confuse it. In addition, the bounding box might be a bit too loose if the character glyph has significant left or right side bearings. Nonetheless, this option works well for creating small EPSF files for equations or tables or the like. (Note, of course, that <b>dvips</b> output is resolution dependent and thus does not make very good EPSF files, especially if the images are to be scaled; use these EPSF files with a great deal of care.)</dd> 
<dt><b>-f</b></dt> 
<dd>Run as a filter. Read the <i>.dvi</i> file from standard input and write the PostScript to standard output. The standard input must be seekable, so it cannot be a pipe. If you must use a pipe, write a shell script that copies the pipe output to a temporary file and then points <b>dvips</b> at this file. This option also disables the automatic reading of the <i>PRINTER</i> environment variable, and turns off the automatic sending of control D if it was turned on with the <i>-F</i> option or in the configuration file; use <i>-F</i> after this option if you want both.</dd> 
<dt><b>-F</b></dt> 
<dd>Causes Control-D (ASCII code 4) to be appended as the very last character of the PostScript file. This is useful when <b>dvips</b> is driving the printer directly instead of working through a spooler, as is common on extremely small systems. NOTE! DO NOT USE THIS OPTION!</dd> 
<dt><b>-G</b></dt> 
<dd>Causes <b>dvips</b> to shift non-printing characters to higher-numbered positions. This may be useful sometimes.</dd> 
<dt><b>-h name</b></dt> 
<dd>Prepend file <i>name</i> as an additional header file. (However, if the name is simply `-' suppress all header files from the output.) This header file gets added to the PostScript <i>userdict</i>.</dd> 
<dt><b>-i</b></dt> 
<dd>Make each section be a separate file. Under certain circumstances, <b>dvips</b> will split the document up into `sections' to be processed independently; this is most often done for memory reasons. Using this option tells <b>dvips</b> to place each section into a separate file; the new file names are created replacing the suffix of the supplied output file name by a three-digit sequence number. This option is most often used in conjunction with the <i>-S</i> option which sets the maximum section length in pages. For instance, some phototypesetters cannot print more than ten or so consecutive pages before running out of steam; these options can be used to automatically split a book into ten-page sections, each to its own file.</dd> 
<dt><b>-j</b></dt> 
<dd>Download only needed characters from Type 1 fonts. This is the default in the current release. Some debugging flags trace this operation. You can also control partial downloading on a per-font basis, via the <b>psfonts.map</b> file.</dd> 
<dt><b>-k</b></dt> 
<dd>Print crop marks. This option increases the paper size (which should be specified, either with a paper size special or with the <i>-T</i> option) by a half inch in each dimension. It translates each page by a quarter inch and draws cross-style crop marks. It is mostly useful with typesetters that can set the page size automatically.</dd> 
<dt><b>-K</b></dt> 
<dd>This option causes comments in included PostScript graphics, font files, and headers to be removed. This is sometimes necessary to get around bugs in spoolers or PostScript post-processing programs. Specifically, the %%Page comments, when left in, often cause difficulties. Use of this flag can cause some included graphics to fail, since the PostScript header macros from some software packages read portions of the input stream line by line, searching for a particular comment. This option has been turned off by default because PostScript previewers and spoolers have been getting better.</dd> 
<dt><b>-l num</b></dt> 
<dd>The last page printed will be the first one numbered <i>num</i> Default is the last page in the document. If the <i>num</i> is prefixed by an equals sign, then it (and any argument to the <i>-p</i> option) is treated as a sequence number, rather than a value to compare with <i>\count0</i> values. Thus, using <i>-l =9</i> will end with the ninth page of the document, no matter what the pages are actually numbered. On the other hand, if <i>num</i> is suffixed by `.SEQ', the SEQth occurrence of <i>num</i> is used; for example, <i>-l 99.2</i> says to end processing with the second page numbered 99 in the document.</dd> 
<dt><b>-m</b></dt> 
<dd>Specify manual feed for printer.</dd> 
<dt><b>-mode mode</b></dt> 
<dd>Use <i>mode</i> as the Metafont device name for path searching and font generation. This overrides any value from configuration files. With the default paths, explicitly specifying the mode also makes the program assume the fonts are in a subdirectory named <i>mode</i>.</dd> 
<dt><b>-M</b></dt> 
<dd>Turns off the automatic font generation facility. If any fonts are missing, commands to generate the fonts are appended to the file <i>missfont.log</i> in the current directory; this file can then be executed and deleted to create the missing fonts.</dd> 
<dt><b>-n num</b></dt> 
<dd>At most <i>num</i> pages will be printed. Default is 100000.</dd> 
<dt><b>-N</b></dt> 
<dd>Turns off structured comments; this might be necessary on some systems that try to interpret PostScript comments in weird ways, or on some PostScript printers. Old versions of TranScript in particular cannot handle modern Encapsulated PostScript.</dd> 
<dt><b>-noomega</b></dt> 
<dd>This will disable the use of Omega extensions when interpreting DVI files. By default, the additional opcodes <i>129</i> and <i>134</i> are recognized by dvips as Omega or pTeX extensions and interpreted as requests to set 2-byte characters.</dd> 
<dt><b>-noptex</b></dt> 
<dd>This will disable the use of pTeX extensions when interpreting DVI files. By default, the additional opcodes <i>130</i> and <i>135</i> are recognized by dvips as pTeX extensions and interpreted as requests to set 3-byte characters, and <i>255</i> as request to change the typesetting direction. <p>The only drawback is that the virtual font array will (at least temporarily) require 65536 or more positions instead of the default 256 positions, i.e., the memory requirements of dvips will be somewhat larger. If you find this unacceptable or encounter another problem with the Omega or pTeX extensions, you can switch off the pTeX extension by using <b>-noptex</b>, or both by using <b>-noomega</b> (but please do send a bug report if you find such problems - see the bug address in the <b>AUTHORS</b> section below).</p> </dd> 
<dt><b>-o name</b></dt> 
<dd>The output will be sent to file <i>name</i> If no file name is given (i.e., -o is last on the command line), the default name is <i>file.ps</i> where the .dvi file was called <i>file.dvi</i>; if this option isn't given, any default in the configuration file is used. If the first character of the supplied output file name is an exclamation mark, then the remainder will be used as an argument to <i>popen</i>; thus, specifying <i>!lpr</i> as the output file will automatically queue the file for printing. This option also disables the automatic reading of the <i>PRINTER</i> environment variable, and turns off the automatic sending of control D if it was turned on with the <i>-F</i> option or in the configuration file; use <i>-F</i> after this option if you want both.</dd> 
<dt><b>-O offset</b></dt> 
<dd>Move the origin by a certain amount. The <i>offset</i> is a comma-separated pair of dimensions, such as <i>.1in,-.3cm</i> (in the same syntax used in the <i>papersize</i> special). The origin of the page is shifted from the default position (of one inch down, one inch to the right from the upper left corner of the paper) by this amount.</dd> 
<dt><b>-p num</b></dt> 
<dd>Just like <i>-l</i> but for the first page in the document.</dd> 
<dt><b>-pp pagelist</b></dt> 
<dd>A comma-separated list of pages and ranges (a-b) may be given, which will be interpreted as <i>\count0</i> values. Pages not specified will not be printed. Multiple <b>-pp</b> options may be specified or all pages and page ranges can be specified with one <b>-pp</b> option.</dd> 
<dt><b>-P printername</b></dt> 
<dd>Sets up the output for the appropriate printer. This is implemented by reading in <i>config.printername</i> , which can then set the output pipe (as in, <i>!lpr -Pprintername</i> as well as the font paths and any other <i>config.ps</i> defaults for that printer only. Note that <i>config.ps</i> is read before <i>config.printername</i> In addition, another file called <i>~/.dvipsrc</i> is searched for immediately after <i>config.ps</i>; this file is intended for user defaults. If no <i>-P</i> command is given, the environment variable <i>PRINTER</i> is checked. If that variable exists, and a corresponding configuration file exists, that configuration file is read in.</dd> 
<dt><b>-q</b></dt> 
<dd>Run in quiet mode. Don't chatter about pages converted, etc.; report nothing but errors to standard error.</dd> 
<dt><b>-r</b></dt> 
<dd>Stack pages in reverse order. Normally, page 1 will be printed first.</dd> 
<dt><b>-R[0|1|2]</b></dt> 
<dd>Run securely. <b>-R2</b> disables both shell command execution in <i>\special'{}</i> (via backticks <b>`</b> ) and config files (via the <i>E</i> option), and opening of any absolute filenames. <b>-R1</b> , the default, forbids shell escapes but allows absolute filenames. <b>-R0</b> allows both. The config file option is <i>z</i></dd> 
<dt><b>-s</b></dt> 
<dd>Causes the entire global output to be enclosed in a save/restore pair. This causes the file to not be truly conformant, and is thus not recommended, but is useful if you are driving the printer directly and don't care too much about the portability of the output.</dd> 
<dt><b>-S num</b></dt> 
<dd>Set the maximum number of pages in each `section'. This option is most commonly used with the <i>-i</i> option; see that documentation above for more information.</dd> 
<dt><b>-t papertype</b></dt> 
<dd>This sets the paper type to <i>papertype</i>. The <i>papertype</i> should be defined in one of the configuration files, along with the appropriate code to select it. (Currently known types include <b>letter</b>, <b>legal</b>, <b>ledger</b>, <b>a4</b>, <b>a3</b>). You can also specify <b>-t</b> <b>landscape</b>, which rotates a document by 90 degrees. To rotate a document whose size is not letter, you can use the <i>-t</i> option twice, once for the page size, and once for landscape. You should not use any <i>-t</i> option when the DVI file already contains a <i>papersize</i> special, as is done by some LaTeX packages, notably hyperref.sty. <p>The upper left corner of each page in the <i>.dvi</i> file is placed one inch from the left and one inch from the top. Use of this option is highly dependent on the configuration file. Note that executing the <b>letter</b> or <b>a4</b> or other PostScript operators cause the document to be nonconforming and can cause it not to print on certain printers, so the paper size should not execute such an operator if at all possible.</p> </dd> 
<dt><b>-T papersize</b></dt> 
<dd>Set the paper size to the given pair of dimensions. This option takes its arguments in the same style as <i>-O</i>. It overrides any paper size special in the dvi file.</dd> 
<dt><b>-u psmapfile</b></dt> 
<dd>Set <i>psmapfile</i> to be the file that dvips uses for looking up PostScript font aliases. If <i>psmapfile</i> begins with a <b>+</b> character, then the rest of the name is used as the name of the map file, and the map file is appended to the list of map files (instead of replacing the list). In either case, if <i>psmapfile</i> has no extension, then <b>.map</b> is added at the end.</dd> 
<dt><b>-U</b></dt> 
<dd>Disable a PostScript virtual memory saving optimization that stores the character metric information in the same string that is used to store the bitmap information. This is only necessary when driving the Xerox 4045 PostScript interpreter. It is caused by a bug in that interpreter that results in `garbage' on the bottom of each character. Not recommended unless you must drive this printer.</dd> 
<dt><b>-v</b></dt> 
<dd>Print the <b>dvips</b> version number and exit.</dd> 
<dt><b>-V</b></dt> 
<dd>Download non-resident PostScript fonts as bitmaps. This requires use of `gsftopk' or `pstopk' or some other such program(s) in order to generate the required bitmap fonts; these programs are supplied with <b>dvips</b>.</dd> 
<dt><b>-x num</b></dt> 
<dd>Set the magnification ratio to <i>num</i>/1000. Overrides the magnification specified in the .dvi file. Must be between 10 and 100000. Instead of an integer, <i>num</i> may be a real number for increased precision.</dd> 
<dt><b>-X num</b></dt> 
<dd>Set the horizontal resolution in dots per inch to <i>num</i>.</dd> 
<dt><b>-y num</b></dt> 
<dd>Set the magnification ratio to <i>num</i>/1000 times the magnification specified in the .dvi file. See <b>-x</b> above.</dd> 
<dt><b>-Y num</b></dt> 
<dd>Set the vertical resolution in dots per inch to <i>num</i>.</dd> 
<dt><b>-z</b></dt> 
<dd>Pass <b>html</b> hyperdvi specials through to the output for eventual distillation into PDF. This is not enabled by default to avoid including the header files unnecessarily, and use of temporary files in creating the output.</dd> 
<dt><b>-Z</b></dt> 
<dd>Causes bitmapped fonts to be compressed before they are downloaded, thereby reducing the size of the PostScript font-downloading information. Especially useful at high resolutions or when very large fonts are used. Will slow down printing somewhat, especially on early 68000-based PostScript printers.</dd>
</dl> <h2>SEE ALSO</h2>
<p>afm2tfm(1), <a href="/docs/linux/man/1-tex/">tex</a>(1), <a href="/docs/linux/man/1-mf/">mf</a>(1), <a href="/docs/linux/man/1-dvitype/">dvitype</a>(1), <a href="/docs/linux/man/1-lpr/">lpr</a>(1), <i>dvips.texi</i>, https://tug.org/dvips.</p> <h2>ENVIRONMENT</h2>
<p>Dvipsk uses the same environment variables and algorithms for finding font files as TeX and its friends do. See the documentation for the Kpathsea library for details. (Repeating it here is too cumbersome.)</p>
<p>KPATHSEA_DEBUG: Trace Kpathsea lookups; set to -1 for complete tracing.</p>
<p>PRINTER: see above.</p> <h2>NOTES</h2>
<p>PostScript is a registered trademark of Adobe Systems Incorporated.</p> <h2>AUTHOR</h2>
<p>Tomas Rokicki; extended to virtual fonts by Don Knuth. Path searching and configuration modifications by Karl Berry.</p>
<p>Maintained in TeX Live; please send bug reports or other correspondence to tex-k@tug.org (https://lists.tug.org/tex-k).</p>
