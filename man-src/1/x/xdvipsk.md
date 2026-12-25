---
title: "xdvipsk(1)"
name: "xdvipsk"
section: "1"
letter: "x"
url: "/docs/linux/man/1-xdvipsk/"
description: "xdvipsk – convert a TeX DVI file to PostScript (dvips extexsion)"
---

<p>xdvipsk – convert a TeX DVI file to PostScript (dvips extexsion)</p> <h2>SYNOPSIS</h2>
<pre><code>xdvipsk [OPTIONS] file[.dvi]</code></pre><h2>DESCRIPTION</h2>
<p><b>xdvipsk</b> has a few base extensions:</p>
<dl> 
<dt><b>- bitmap images</b></dt> 
<dd>allows flexible inclusion of bitmap images. <i>xdvipsk</i> accepts <i>BMP</i>, <i>PCX</i>, <i>TIFF</i>, <i>JPEG</i>, <i>PNG</i> formats and is able to perform the same actions as with <i>EPS</i> images: scaling, rotating, trim, viewport. <p><i>xdvispk.def</i> (extended `dvips.def`) driver for graphics package does not yet implement the operations of clipping, trimming and viewport.</p> </dd> 
<dt><b>- OpenType fonts</b></dt> 
<dd>adds <b>OpenType</b> font support. Map files with information about <i>OpenType</i> fonts used in .dvi files are produced by LaTeX package <i>luafontmaps.</i> <p>PostScript header file <i>xdvips-cid.pro</i> is used for inclusion of <b>OpenType</b> fonts in PostScript files. It is an analogue of <i>texps.pro</i> that is used in case of <i>Type1</i> fonts.</p> </dd> 
<dt><b>- mapfile, mapline specials</b></dt> 
<dd>accepts font map special commands with prefixes <i>mapfile</i> and <i>mapline</i> to supplement font mapping provided in <i>psfonts.map</i> tables. <i>mapfile</i> is used for reading a font map file consisting of one or more font map lines. The name of the map file is given together with an optional leading modifier character (+). There is a companion special type <i>mapline</i> that allows to scan single map lines; its map line argument has the same syntax as the map lines from a map file. <p>Both specials can be used concurrently. The operation mode is selected by an optional modifier character (+) in front. This modifier defines how the individual map lines are going to be handled, and how a collision between an already registered map entry and a newer one is resolved; either ignoring a later entry with a warning in case modifier charcter is given, or replacing an existing entry in case no modifier character is given.</p> </dd> 
<dt><b>- Lua callbacks</b></dt> 
<dd>adds <b>Lua callbacks</b> for <i>specials</i> (prescan, scan), <i>after prescan</i>, <i>drawchar</i>, <i>drawrule</i>, <i>stack</i>, <i>dvips exit</i>. <p><i>xdvipsk</i> reads Lua script file <i>xdvipsk.lua</i> if it is found by `kpse` and looks for these Lua functions:</p> <p><b>prescan_specials_callback(<i>special</i>, <i>table</i>)</b> <i>special</i>- original special data, <i>table</i> with keys: `hh`, `vv`, `pagenum`.</p> <p><b>scan_specials_callback(<i>special</i>, <i>table</i>)</b> <i>special</i>- original special data, <i>table</i> with keys: `hh`, `vv`, `pagenum`</p> <p><b>after_prescan_callback(<i>table</i>)</b> <i>table</i> with keys: `hpapersize`, `vpapersize`, `hoff`, `voff`, `actualdpi`, `vactualdpi`, `num`, `den`, `mag`, `totalpages`</p> <p><b>after_drawchar_callback(<i>table</i>)</b> <i>table</i> with keys: `charcode`, `cid`, `pixelwidth`, `rhh`, `rvv`, `dir`, `lastfont`, `tounicode`</p> <p><b>after_drawrule_callback(<i>table</i>)</b> <i>table</i> with keys: `hh`, `vv`, `dir`, `rw`, `rh`</p> <p><b>process_stack_callback(<i>table</i>)</b> <i>table</i> with keys: `cmd`, `hh`, `vv`, `dir`</p> <p><b>dvips_exit_callback(<i>table</i>)</b> <i>table</i> with keys: `exitcode`, `log_records_count`</p> <p>Return values for specials defines processing behaviour:</p> <p><i>- non empty string</i> defines modified `dvi special` to be processed;</p> <p><i>- true value</i> means processing original `dvi special` in default way;</p> <p><i>- empty string | false value</i> means skipping `dvi special`.</p> <p>Default `Lua` script file can be changed by command line argument <i>-lua</i> or command <i>luascript</i> in <b>xdvipsk</b> config files.</p> </dd> 
<dt><b>- ToUnicode CMaps</b></dt> 
<dd><b>ToUnicode CMaps</b> support through adding <b>GlyphNames2Unicode</b> dictionary to <b>T1</b> and <b>OpenType</b> fonts. <p><i>GlyphNames2Unicode</i> is an undocumented dictionary which Adobe PostScript printer driver uses to communicate with Adobe Distiller. In this dictionary the keys are glyph names, the values are Unicode UTF-16 codes of them. The dictionary is stored in the <i>FontInfo</i> dictionary under the key <i>GlyphNames2Unicode</i>. Ghostscript recognises it and uses to generate `ToUnicode CMaps` with `pdfwrite`.</p> </dd>
</dl>
<p>A bit OBSOLETE info can be found at <i>https://tug.org/TUGboat/tb38-2/tb119tolusis.pdf</i></p>
<p>Development sources: <i>https://github.com/vtex-soft/xdvipsk.git</i></p> <h2>OPTIONS</h2>
<p>Extra <b>xdvipsk</b> options are marked with <i>[+]</i>.</p>
<dl> 
<dt><b>-</b></dt> 
<dd>Read additional options from standard input after processing the command line.</dd> 
<dt><b>--help</b></dt> 
<dd>Print a usage message and exit.</dd> 
<dt><b>--version</b></dt> 
<dd>Print the version number and exit.</dd> 
<dt><b>-a</b></dt> 
<dd>Conserve memory by making three passes over the .dvi file instead of two and only loading those characters actually used. Generally only useful on machines with a very limited amount of memory, like some PCs.</dd> 
<dt><b>-A</b></dt> 
<dd>Print only the odd pages. This option uses TeX page numbers, not physical page numbers.</dd> 
<dt><b>-b num</b></dt> 
<dd>Generate <i>num</i> copies of each page, but duplicating the page body rather than using the <i>/#copies</i> PostScript variable. This can be useful in conjunction with a header file setting <i>bop-hook</i> to do color separations or other neat tricks.</dd> 
<dt><b>-B</b></dt> 
<dd>Print only the even pages. This option uses TeX page numbers, not physical page numbers.</dd> 
<dt><b>-bitmapfontenc [on,off,strict]</b></dt> 
<dd>Turns bitmap font encoding to <i>off</i>, <i>on</i> (no warnings for missing bitmap font encodings), or <i>strict</i> (with warnings for missing bitmap font encodings).</dd> 
<dt><b>-c num</b></dt> 
<dd>Generate <i>num</i> consecutive copies of every page, i.e., the output is uncollated. This merely sets the builtin PostScript variable <i>/#copies</i> Default is 1. (For collated copies, see the <i>-C</i> option below.)</dd> 
<dt><b>-C num</b></dt> 
<dd>Create <i>num</i> copies, but collated (by replicating the data in the PostScript file). Slower than the <i>-c</i> option, but easier on the hands, and faster than resubmitting the same PostScript file multiple times.</dd> 
<dt><b>-d num</b></dt> 
<dd>Set the debug flags, showing what <b>dvips</b> is doing. This will work unless Dvips has been compiled without the 'DEBUG' option (not recommended). *Note Debug options::, for the possible values of <i>num</i>. Use '-d -1' as the first option for maximum output.</dd> 
<dt><b>-D num</b></dt> 
<dd>Set both the horizontal and vertical resolution to <i>num</i>, given in dpi (dots per inch). This affects the choice of bitmap fonts that are loaded and also the positioning of letters in resident PostScript fonts. Must be between 10 and 10000. This affects both the horizontal and vertical resolution. If a high resolution (something greater than 400 dpi, say) is selected, the <i>-Z</i> flag should probably also be used. If you are using fonts made with Metafont, such as Computer Modern, <b>mktexpk</b> needs to know about the value for <i>num</i> that you use or Metafont will fail. See the <i>modes.mf</i> file (&lt;https://ctan.org/pkg/modes&gt;) for a list of resolutions and mode names for most devices.</dd> 
<dt><b>-e num</b></dt> 
<dd>Maximum drift in pixels of each character from its 'true' resolution-independent position on the page. The default value of this parameter is resolution dependent (it is the number of entries in the list [100, 200, 300, 400, 500, 600, 800, 1000, 1200, 1600, 2000, 2400, 2800, 3200, ...] that are less than or equal to the resolution in dots per inch). Allowing individual characters to 'drift' from their correctly rounded positions by a few pixels, while regaining the true position at the beginning of each new word, improves the spacing of letters in words.</dd> 
<dt><b>-E</b></dt> 
<dd>Generate an EPSF file with a tight bounding box. This only looks at marks made by characters and rules, not by any included graphics. In addition, it gets the glyph metrics from the <i>tfm</i> file, so characters that print outside their enclosing <i>tfm</i> box may confuse it. In addition, the bounding box might be a bit too loose if the character glyph has significant left or right side bearings. Nonetheless, this option works well enough for creating small EPSF files for equations or tables or the like. (Of course, <b>dvips</b> output, especially when using bitmap fonts, is resolution-dependent and thus does not make very good EPSF files, especially if the images are to be scaled; use these EPSF files with care.) For multiple page input files, also specify '-i' to get each page as a separate EPSF file; otherwise, all the pages are overlaid in the single output file.</dd> 
<dt><b>-f</b></dt> 
<dd>Run as a filter. Read the <i>.dvi</i> file from standard input and write the PostScript to standard output. The standard input must be seekable, so it cannot be a pipe. If you must use a pipe, write a shell script that copies the pipe output to a temporary file and then points <b>dvips</b> at this file. This option also disables the automatic reading of the <i>PRINTER</i> environment variable; use <b>'-P$PRINTER'</b> after the <b>-f</b> to read it anyway. It also turns off the automatic sending of control-D (ASCII code 4) if it was turned on with the <b>-F</b> option or in the configuration file; use <b>-F</b> after the <b>-f</b> to send it anyway.</dd> 
<dt><b>-F</b></dt> 
<dd>Write control-D (ASCII code 4) as the very last character of the PostScript file. This is useful when <b>dvips</b> is driving the printer directly instead of working through a spooler, as is common on personal systems. On systems shared by more than one person, this is not recommended.</dd> 
<dt><b>-G</b></dt> 
<dd>Shift non-printing characters (ASCII 0-32, 127) to higher-numbered positions. This was useful to work around bugs in old versions of Adobe's PDF reader. It's more likely to cause problems nowadays.</dd> 
<dt><b>-h name</b></dt> 
<dd>Prepend <i>name</i> as an additional header file, or, if <i>name</i> is '-', suppress inclusion of default header files. If <b>-h</b> is given multiple times, the headers are included in the order given. Any definitions in the header file get added to the PostScript <i>userdict</i>.</dd> 
<dt><b><i>[+]</i>-H</b></dt> 
<dd>Turbo mode for <b>PS</b> graphics</dd> 
<dt><b>-i</b></dt> 
<dd>Make each section be a separate file; a &quot;section&quot; is a part of the document processed independently, most often created to avoid memory overflow. The filenames are created replacing the suffix of the supplied output file name by a three-digit sequence number. This option is most often used in conjunction with the <i>-S</i> option which sets the maximum section length in pages; if <i>-i</i> is specified and <i>-S</i> is not, each page is output as a separate file. For instance, some phototypesetters cannot print more than ten or so consecutive pages before running out of steam; these options can be used to automatically split a book into ten-page sections, each to its own file. On the other hand, if your document uses very large fonts or very large included figures, Dvips might take it upon itself to split the output into unwanted sections, to try to avoid overflowing printer memory.</dd> 
<dt><b><i>[+]</i>-I p</b></dt> 
<dd>Resize mode for emTeX graphics</dd> 
<dt><b>-j</b></dt> 
<dd>Download only needed characters from Type 1 fonts. This is the default in the current release. Some debugging flags trace this operation. You can also control partial downloading on a per-font basis, via the <b>psfonts.map</b> file. <b><i>[+]</i>-J</b> Download OpenType fonts partially.</dd> 
<dt><b>-k</b></dt> 
<dd>Print crop marks. This option increases the paper size (which should be specified, either with a paper size special or with the <i>-T</i> option) by a half inch in each dimension. It translates each page by a quarter inch and draws cross-style crop marks. It is mostly useful with typesetters that can set the page size automatically. This works by downloading 'crop.pro'.</dd> 
<dt><b>-K</b></dt> 
<dd>This option causes comments in included PostScript graphics, font files, and headers to be removed. This is sometimes necessary to get around bugs in spoolers or PostScript post-processing programs. Specifically, the %%Page comments, when left in, often cause difficulties. Use of this flag can cause some included graphics to fail, since the PostScript header macros from some software packages read portions of the input stream line by line, searching for a particular comment. This option has been turned off by default because PostScript previewers and spoolers have been getting better.</dd> 
<dt><b>-l [=]num[.SEQ]</b></dt> 
<dd>The last page printed will be the first one numbered <i>num</i> Default is the last page in the document. If the <i>num</i> is prefixed by an equals sign, then it (and any argument to the <i>-p</i> option) is treated as a sequence number, rather than a value to compare with <i>\count0</i> values. Thus, using <i>-l =9</i> will end with the ninth page of the document, no matter what the pages are actually numbered. <p>On the other hand, if <i>num</i> is suffixed by <i>.SEQ</i>, the SEQth occurrence of <i>num</i> is used; for example, <i>-l 99.2</i> says to end processing with the second page numbered 99 in the document.</p> </dd> 
<dt><b>-L</b></dt> 
<dd>By default or with <b>-L1</b>, the last 'papersize' special wins; with <b>-L0</b>, the first special wins.</dd> 
<dt><b>-landscaperotate</b></dt> 
<dd>When looking for matching paper sizes, permit rotation of page content on the page to match the given size; the default, as of <b>Dvips 2022.1,</b> is not to do this. It should not be needed in modern systems with normal print spoolers, and can be harmful when converting to PDF (*note Config file paper sizes::). This option accepts an optional suffix of 0 (to explicitly disable) or 1 (to explicitly enable); if the option is specified without a suffix, it enables the behavior.</dd> 
<dt><b><i>[+]</i>-lua name</b></dt> 
<dd>Lua script file <i>name</i></dd> 
<dt><b>-m</b></dt> 
<dd>Specify manual feed for printer, if supported by the output device.</dd> 
<dt><b>-mode mode</b></dt> 
<dd>Use <i>mode</i> as the Metafont device name for path searching and font generation. This overrides any value from configuration files. With the default paths, explicitly specifying the mode also makes the program assume the fonts are in a subdirectory named <i>mode</i>.</dd> 
<dt><b>-M</b></dt> 
<dd>Turns off automatic font generation ('mktexpk'). If 'mktexpk', the invocation is appended to a file <i>missfont.log</i> by default in the current directory. You can then execute the log file to create the missing files after fixing the problem. If the current directory is not writable and the environment variable or configuration file value 'TEXMFOUTPUT' is set, its value is used. Otherwise, nothing is written. The name <i>missfont.log</i> is overridden by the 'MISSFONT_LOG' environment variable or configuration file value.</dd> 
<dt><b>-n num</b></dt> 
<dd>At most <i>num</i> pages will be printed. Default is 100000.</dd> 
<dt><b>-N</b></dt> 
<dd>Turns off structured comments such as '%%Page'; this might be necessary on some systems that try to interpret PostScript comments in weird ways, or on some PostScript printers. Old versions of TranScript in particular cannot handle modern Encapsulated PostScript. Beware: This also disables page movement, etc., in PostScript viewers such as Ghostview.</dd> 
<dt><b>-noomega</b></dt> 
<dd>This will disable the use of Omega extensions when interpreting DVI files. By default, the additional opcodes <i>129</i> and <i>134</i> are recognized by dvips as Omega or pTeX extensions and interpreted as requests to set 2-byte characters.</dd> 
<dt><b>-noptex</b></dt> 
<dd>This will disable the use of pTeX extensions when interpreting DVI files. By default, the additional opcodes <i>130</i> and <i>135</i> are recognized by dvips as pTeX extensions and interpreted as requests to set 3-byte characters, and <i>255</i> as request to change the typesetting direction. <p>The only drawback is that the virtual font array will (at least temporarily) require 65536 or more positions instead of the default 256 positions, i.e., the memory requirements of dvips will be somewhat larger. If you find this unacceptable or encounter another problem with the Omega or pTeX extensions, you can switch off the pTeX extension by using <b>-noptex</b>, or both by using <b>-noomega</b> (but please do send a bug report if you find such problems - see the bug address in the <b>AUTHORS</b> section below).</p> </dd> 
<dt><b><i>[+]</i>-noluatex</b></dt> 
<dd>Disable LuaTeX extensions</dd> 
<dt><b><i>[+]</i>-noToUnicode</b></dt> 
<dd>Disable ToUnicode CMap file generation for OpenType fonts</dd> 
<dt><b>-o name</b></dt> 
<dd>Send output to the file <i>name</i>. If <b>-o is specified without</b> <i>name</i> (i.e., it is the last thing on the command line), the default is <i>FILE.ps</i> where the input DVI file was <i>FILE.dvi</i>. If <b>-o</b> isn't given at all, the configuration file default is used. <p>If <i>name</i> is '-', output goes to standard output. If the first character of <i>name</i> is '!' or '|', then the remainder will be used as an argument to <i>popen</i>; thus, specifying <i>|lpr</i> as the output file will automatically queue the file for printing as usual. (The MS-DOS version will print to the local printer device 'PRN' when <i>name</i> is <i>|lpr</i> and a program by that name cannot be found.)</p> <p><b>-o</b> disables the automatic reading of the <i>PRINTER environment</i> variable, and turns off the automatic sending of control-D. See the <b>-f</b> <br/> option for how to override this.</p> </dd> 
<dt><b>-O offset</b></dt> 
<dd>Move the origin by <i>X-OFFSET,Y-OFFSET</i>, a comma-separated pair of dimensions such as <i>.1in,-.3cm</i> (*note papersize special::). The origin of the page is shifted from the default position (of one inch down, one inch to the right from the upper left corner of the paper) by this amount. This is usually best specified in the printer-specific configuration file. <p>This is useful for a printer that consistently offsets output pages by a certain amount. You can use the file 'testpage.tex' to determine the correct value for your printer. Be sure to do several runs with the same 'O' value--some printers vary widely from run to run.</p> <p>If your printer offsets every other page consistently, instead of every page, your best recourse is to use <i>bop-hook</i> (*note PostScript hooks::).</p> </dd> 
<dt><b>-p [=]num[.SEQ]</b></dt> 
<dd>Exactly analogous to <i>-l</i> (q.v.), but specifying the first page number to be printed (processed).</dd> 
<dt><b>-pp pagelist</b></dt> 
<dd>Print pages <i>FIRST</i> through <i>LAST</i>; equivalent to <i>-p</i>FIRST<i>-l</i>LAST<i>,</i> except that multiple <i>-pp</i> options accumulate, unlike <i>-p</i> and <i>-l</i>. The '-' separator can also be ':'.</dd> 
<dt><b>-P PRINTER</b></dt> 
<dd>Read the configuration file <i>config.PRINTER</i> ( <i>PRINTER.cfg</i> on MS-DOS), which typically sets the output name (most likely 'o |lpr -PPRINTER'), resolution, Metafont mode, and perhaps other printer-specific defaults. It works best to put sitewide defaults in the one master <i>config.ps</i> file and only things that vary from printer to printer in the <i>config.PRINTER</i> files; <i>config.ps</i> is read before <i>config.PRINTER</i>. <p>A configuration file for eventual creation of Adobe PDF files is provided in <i>config.pdf</i> and thus can be loaded with <i>-Ppdf</i>. It will try to include Type 1 outline fonts into the PostScript file (*note Hypertext caveats::).</p> <p>If no <i>-P</i> or <i>-o</i> is given, the environment variable <i>PRINTER</i> is checked. If that variable exists, and a corresponding <i>config.PRINTER</i> ( <i>PRINTER.cfg</i> on MS-DOS) file exists, it is read. *Note Configuration file searching::.</p> </dd> 
<dt><b>-q</b></dt> 
<dd>Run in quiet mode. Don't chatter about pages converted, etc.; report nothing but errors to standard error.</dd> 
<dt><b><i>[+]</i>-Q</b></dt> 
<dd>Skip VTeX private specials.</dd> 
<dt><b>-r</b></dt> 
<dd>Output pages in reverse order. By default, page 1 is output first.</dd> 
<dt><b>-R[0|1|2]</b></dt> 
<dd>Run securely. <b>-R2</b> disables both shell command execution in <i>\special{}</i> (via '`', *note Dynamic creation of graphics::) and config files (via the 'E' option, *note Configuration file commands::) and opening of any absolute or '..'-relative filenames. <b>-R1</b>, the default, forbids shell escapes but allows absolute filenames. <b>-R0</b> allows both.</dd> 
<dt><b>-s</b></dt> 
<dd>Causes the entire global output to be enclosed in a save/restore pair. This causes the file to not be truly conformant, and is thus not recommended, but is useful if you are driving the printer directly and don't care too much about the portability of the output.</dd> 
<dt><b>-S num</b></dt> 
<dd>Set the maximum number of pages in each `section'. This option is most commonly used with the <i>-i</i> option; see that documentation above for more information.</dd> 
<dt><b>-t papertype</b></dt> 
<dd>This sets the paper type to <i>papertype</i>. The <i>papertype</i> should be defined in one of the configuration files, along with the appropriate code to select it. (Currently known types include <b>letter</b>, <b>legal</b>, <b>ledger</b>, <b>a4</b>, <b>a3</b>). You can also specify a <i>papertype</i> of <i>landscape</i>, which rotates a document by 90 degrees. To rotate a document whose paper type is not the default, you can use the <i>-t</i> option twice, once for the paper type, and once for <i>landscape</i>. In general, you should not use any <i>-t</i> option when using a <i>papersize</i> special, which some LaTeX packages (e.g., 'hyperref') insert. One exception is when using a nonstandard paper size that is not already defined in <i>config.ps</i>; in this case, you need to specify <i>-t</i>unknown<i>.</i> Another exception is when producing multi-page files for further processing; use <i>-t nopaper</i> to omit any paper size information in the output. (If you just have a single page document, you can use <i>-E</i> to get pure EPSF output.)</dd> 
<dt><b>-T papersize</b></dt> 
<dd>Set the paper size to <i>papersize</i>, a comma-separated pair of dimensions such as '.1in,-.3cm' (*note papersize special::). It overrides any paper size special in the DVI file. Be careful, as the paper size will stick to a predefined size if there is one close enough. To disable this behavior, use <i>-tunknown.</i></dd> 
<dt><b>title s</b></dt> 
<dd>Use <i>s</i> as the title in the generated PostScript ('%%Title'). If not specified, the default is the basename of the input file; for example, running 'dvips /foo/bar.dvi' will have a '%%Title' of 'bar.dvi'.</dd> 
<dt><b>-u psmapfile</b></dt> 
<dd>Set <i>psmapfile</i> to be the file that dvips uses for looking up PostScript font aliases. If <i>psmapfile</i> begins with a <b>+</b> character, then the rest of the name is used as the name of the map file, and the map file is appended to the list of map files (instead of replacing the list). In either case, if <i>psmapfile</i> has no extension, then <b>.map</b> is added at the end.</dd> 
<dt><b>-U</b></dt> 
<dd>Disable a PostScript virtual memory saving optimization that stores the character metric information in the same string that is used to store the bitmap information. This is only necessary when driving the Xerox 4045 PostScript interpreter. It is caused by a bug in that interpreter that results in `garbage' on the bottom of each character. Not recommended unless you must drive this printer.</dd> 
<dt><b>-v</b></dt> 
<dd>Print the <b>dvips</b> version number and exit.</dd> 
<dt><b>-V</b></dt> 
<dd>Download non-resident PostScript fonts as bitmaps. This requires use of 'mtpk' or 'gsftopk' or 'pstopk' or some combination thereof to generate the required bitmap fonts; these programs are supplied with Dvips. The bitmap must be put into 'psfonts.map' as the downloadable file for that font. This is useful only for those fonts for which you do not have real outlines, being downloaded to printers that have no resident fonts, i.e., very rarely.</dd> 
<dt><b><i>[+]</i>-W</b></dt> 
<dd>Extended search for emTeX graphics.</dd> 
<dt><b>-x num</b></dt> 
<dd>Set the magnification ratio to <i>num/1000</i>. Overrides the magnification specified in the DVI file. Must be between 10 and 100000. It is recommended that you use standard magstep values (1095, 1200, 1440, 1728, 2074, 2488, 2986, and so on) to help reduce the total number of PK files generated. <i>num</i> may be a real number, not an integer, for increased precision.</dd> 
<dt><b>-X num</b></dt> 
<dd>Set the horizontal resolution in dots per inch to <i>num</i>.</dd> 
<dt><b>-y num</b></dt> 
<dd>Set the magnification ratio to <i>num</i>/1000 times the magnification specified in the .dvi file. See <b>-x</b> above.</dd> 
<dt><b>-Y num</b></dt> 
<dd>Set the vertical resolution in dots per inch to <i>num</i>.</dd> 
<dt><b>-z</b></dt> 
<dd>Pass <b>html</b> hyperdvi specials through to the output for eventual distillation into PDF. This is not enabled by default to avoid including the header files unnecessarily, and use of temporary files in creating the output.</dd> 
<dt><b>-Z</b></dt> 
<dd>Compress bitmap fonts in the output file, thereby reducing the size of what gets downloaded. Especially useful at high resolutions or when very large fonts are used. May slow down printing, especially on early 68000-based PostScript printers. Generally recommend today, and can be enabled in the configuration file (*note Configuration file commands::).</dd>
</dl> <h2>SEE ALSO</h2>
<p>afm2tfm(1), <a href="/docs/linux/man/1-tex/">tex</a>(1), <a href="/docs/linux/man/1-mf/">mf</a>(1), <a href="/docs/linux/man/1-dvips/">dvips</a>(1), <a href="/docs/linux/man/1-dvitype/">dvitype</a>(1), <a href="/docs/linux/man/1-lpr/">lpr</a>(1), <i>dvips.texi</i>, README.overview.md, https://tug.org/dvips, https://github.com/vtex-soft/xdvipsk.</p> <h2>ENVIRONMENT</h2>
<p>Xvipsk uses the same environment variables and algorithms for finding font files as TeX and its friends do. See the documentation for the Kpathsea library for details. (Repeating it here is too cumbersome.)</p>
<p>KPATHSEA_DEBUG: Trace Kpathsea lookups; set to -1 for complete tracing.</p>
<p>PRINTER: see above.</p> <h2>NOTES</h2>
<p>PostScript is a registered trademark of Adobe Systems Incorporated.</p> <h2>AUTHOR</h2>
<p>Dvips created by Tomas Rokicki; extended to virtual fonts by Don Knuth. Path searching and configuration modifications by Karl Berry.</p>
<p>Main extensions by Arūnas Povilaitis; fonts management by Mindaugas Piešina; lua callbacks, configuration, and maintenance by Sigitas Tolušis.</p>
<p>Maintained in TeX Live; please send bug reports or other correspondence related to dvips to tex-k@tug.org (https://lists.tug.org/tex-k) and related xdvipsk to tex-dev@vtex.lt (https://github.com/vtex-soft/xdvipsk)</p>
