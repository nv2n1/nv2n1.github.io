---

title: "latex2rtf(1)"
name: "latex2rtf"
section: "1"
letter: "l"
url: "/docs/linux/man/1-latex2rtf/"
description: "latex2rtf – Convert a LaTeX file to an RTF file"
---

<p>latex2rtf – Convert a LaTeX file to an RTF file</p> <h2>SYNOPSIS</h2>
<pre><code>latex2rtf [-hlpFSVW] [ -d# ] [ -D# ] [ -M# ] [ -se#] [ -sf#] [ -t# ] [ -Z# ] [ -a auxfile ] [ -b bblfile ] [ -C codepage ] [ -i language ] [ -o outputfile ] [ -P /path/to/cfg ] [ -T /path/to/tmp ] [ inputfile ]</code></pre><h2>DESCRIPTION</h2>
<p>The <i>latex2rtf</i> command converts a LaTeX file into RTF text format. The text and much of the formatting information is translated to RTF.</p> <h2>OPTIONS</h2>
<dl> 
<dt><b>-a auxfile</b></dt> 
<dd>Used to specify a particular cross-referencing file. When this option is omitted, the <i>auxfile</i> is assumed to be the same as <i>inputfile</i> with the .tex suffix replaced by .aux.</dd> 
<dt><b>-b bblfile</b></dt> 
<dd>Used to specify a particular bibliography file When this option is omitted, the <i>bblfile</i> is assumed to be the same as <i>inputfile</i> with the .tex suffix replaced by .bbl.</dd> 
<dt><b>-C codepage</b></dt> 
<dd>used to specify the character set (code page) used in the LaTeX document for non-ansi characters. <i>codepage</i> may be one of the following: ansinew, applemac, cp437, cp437de, cp850, cp852, cp855, cp865, cp866, decmulti, cp1250, cp1252, koi8-r, koi8-u, latin1, latin2, latin3, latin4, latin5, latin9, maccyr, macukr, next, raw, raw437, raw852, raw1250, raw1251, and raw1253. The default behavior is to use ansinew (same as cp1252). For convenience, just the numbers 437, 437de, 850, 852, 855, 866, 1250 or 1252 may be specified. <p>The raw character set encoding prevents any 8-bit character translation. The RTF file is marked to use the same encoding as the default encoding for the program interpreting the RTF file. This is particularly useful when translating a file written in a language (e.g., czech) that maps poorly into the ansinew (western european) character set.</p>  </dd> 
<dt><b>-d#</b></dt> 
<dd>Write extra debugging output to stderr. Higher numbers cause more debugging output and range from 0 (only errors) to 6 (absurdly many messages). The default is 1 (Warnings and Errors only).</dd> 
<dt><b>-D dots_per_inch</b></dt> 
<dd>Used to specify the number of dots per inch in equations that are converted to bitmaps and for graphics that must be converted. Default is 300 dpi.</dd> 
<dt><b>-E#</b></dt> 
<dd>where # selects the type of figure handling desired. RTF does not support insertion of PS, PDF, or EPS file types. These figures must be converted to a bitmap format and then inserted. One trick is to insert the filenames into the RTF file and then in post-processing, insert the file. These options can be added together. <br/> -E3 insert all figures (DEFAULT) <br/> -E0 no figures in the RTF <br/> -E1 insert figures having RTF-supported formats <br/> -E2 convert and insert unsupported figure formats <br/> -E4 insert only filenames for supported file formats <br/> -E8 insert only filenames for unsupported file formats</dd> 
<dt><b>-f use fields</b></dt> 
<dd>-f0 do not use fields in RTF. This is handy when primitive RTF editors are being used to view the RTF output. <br/> -f1 use fields for equations but not \ref and \cite. <br/> -f2 use fields for \ref and \cite but not equations. <br/> -f3 use fields when possible. This is the default and is most useful when the RTF file is being exported to be used in Word. This retains the most information from the original LaTeX file.</dd> 
<dt><b>-F</b></dt> 
<dd>use LaTeX to create bitmaps for all figures. This may help when figures are not translated properly.</dd> 
<dt><b>-h</b></dt> 
<dd>Print a short usage note</dd> 
<dt><b>-i language</b></dt> 
<dd>used to set the idiom or language used in the LaTeX document <i>language</i> may be one of the following afrikaans, bahasa, basque, brazil, breton, catalan, croatian, czech, danish, dutch, english, esperanto, estonian, finnish, french, galician, german, icelandic, irish,italian, latin, lsorbian, magyar, norsk, nynorsk, polish, portuges, romanian, russian, samin, scottish, serbian, slovak, slovene, spanish, swedish, turkish, usorbian, welsh. The default is english.</dd> 
<dt><b>-l</b></dt> 
<dd>Assume LaTeX source uses ISO 8859-1 (Latin-1) special characters (default behavior).</dd> 
<dt><b>-o outputfile</b></dt> 
<dd>Redirect output to <i>outputfile</i> Unless an <i>outputfile</i> is specified with the -o option, the resulting RTF is produced in a file with .tex replaced by .rtf.</dd> 
<dt><b>-M#</b></dt> 
<dd>where # selects the type of equation conversion. <br/> -M1 displayed equations to RTF <br/> -M2 inline equations to RTF <br/> -M4 displayed equations to bitmap <br/> -M8 inline equations to bitmap <br/> -M16 insert Word comment field containing the raw LaTeX equation <br/> -M32 insert raw LaTeX equation delimited by $...$ and \[...\] <br/> -M64 displayed equations to EPS files with filenames in RTF <br/> -M128 inline equations to EPS files with filenames in RTF</dd> 
<dt>These options may be added together to get different results</dt> 
<dd>-M0 no equations fields in the RTF. <br/> -M3 converts both inline and displayed equations to RTF (DEFAULT). <br/> -M12 converts inline and displayed equations to bitmaps. <br/> -M192 converts inline and displayed equations to eps files and inserts a tag in RTF. <br/> Bitmap conversion requires a working latex2png script. Producing bitmaps is slow.</dd> 
<dt><b>-p</b></dt> 
<dd>Escape printed parentheses in mathematical formulas, as some versions of Word (e.g Word 2000) have deep psychological problems with EQ fields using quoted parentheses. If Word displays some formulas with parentheses as 'Error!', try this option. See also the -S option.</dd> 
<dt><b>-P /path/to/cfg</b></dt> 
<dd>used to specify the directory that contains the @code{.cfg} files</dd> 
<dt><b>-se#</b></dt> 
<dd>selects the scale for equation conversion, where # is the scale factor (default 1.00).</dd> 
<dt><b>-sf#</b></dt> 
<dd>selects the scale for figure conversion, where # is the scale factor (default 1.00).</dd> 
<dt><b>-S</b></dt> 
<dd>Use semicolons to separate arguments in RTF fields. This is needed when the machine opening the RTF file has a version of Word that uses commas for decimal points. This also can fix displaying some formulas as 'Error!' You may also need to try the -p option.</dd> 
<dt><b>-t#</b></dt> 
<dd>selects the type of table conversion. <br/> -t1 convert tables to RTF (default) <br/> -t2 convert tables to bitmaps</dd> 
<dt><b>-T /path/to/tmp</b></dt> 
<dd>used to specify the folder where to put temporary files.</dd> 
<dt><b>-V</b></dt> 
<dd>Prints version on standard output and exits.</dd> 
<dt><b>-W</b></dt> 
<dd>Emit warnings directly in RTF file. Handy for catching things that do not get translated correctly.</dd> 
<dt><b>-Z#</b></dt> 
<dd>Add # close braces to end of RTF file. (Handy when file is not converted correctly and will not open in another word processor.)</dd>
</dl> <h2>CONFIGURATION FILES</h2>
<p>The configuration files are searched first in any directory specified by -P, then in the location specified by the environment variable RTFPATH, and finally in the location CFGDIR specified when <i>latex2rtf</i> was compiled. If the configuration files are not found then <i>latex2rtf</i> aborts. The configuration files allow additional fonts to be recognized, additional simple commands to be translation, and additional commands to be ignored.</p> <h2>CAUTION</h2>
<p>The input file must be a valid LaTeX file. Use LaTeX to find and fix errors before converting with <i>latex2rtf.</i></p>
<p>The configuration files <b>direct.cfg</b> and <b>fonts.cfg</b> are in the correct directory. You may have to change <b>fonts.cfg</b> or <b>direct.cfg</b> to suit your needs.</p> <h2>BUGS</h2>
<p>Some might consider RTF to be a bug.</p>
<p>Some environments are currently ignored.</p>
<p>Translation without a LaTeX generated .aux file is poor.</p> <h2>REPORTING BUGS</h2>
<p>Report bugs to to the bug tracking system at http://sourceforge.net/projects/latex2rtf/. Only report bugs for the latest version of <i>latex2rtf</i> that is available. Please identify your operating system.</p>

<p>If the program produces wrong output or does not work for you, INCLUDE A SHORT LATEX FILE that demonstrates the problem. The shorter the LaTeX file, the quicker your bug will get addressed. Bug reports with non-existent LaTeX files are not welcomed by the developers. Do not bother to send RTF files, since these are usually unhelpful.</p> <h2>SEE ALSO</h2>
<p><a href="/docs/linux/man/1-latex/">latex</a>(1), rtf2LaTeX2e(1), LaTeX User's Guide &amp; Reference Manual by Leslie Lamport</p>
<p>For complete, current documentation, refer to the Info file <b>latex2rtf.info,</b> the PDF file <b>latex2rtf.pdf</b> or the HTML file <b>latex2rtf.html</b> which are made from the TeXInfo source file <b>latex2rtf.texi.</b></p>
