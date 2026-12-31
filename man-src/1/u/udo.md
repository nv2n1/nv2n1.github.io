---

title: "udo(1)"
name: "udo"
section: "1"
letter: "u"
url: "/docs/linux/man/1-udo/"
description: "udo – convert files from UDO into different formats"
---

<p>udo – convert files from UDO into different formats</p>
 <h2>SYNOPSIS</h2>
<pre><code>udo [-adDghHilmnpqrstvwWxy] source file
udo [-adDghHilmnpqrstvwWxy] -o destination file source file</code></pre><h2>DESCRIPTION</h2>
<p><b>UDO</b> converts files from the UDO format into Apple-QuickView, ASCII, HTML, Texinfo, Linuxdoc-SGML, Manualpage, Pure-C-Help, Rich Text Format, ST-Guide, LaTeX, Turbo Vision Help or Windows Help.</p>
<p>Using the first method UDO prints the destination format to the standard output (STDOUT) and error messages to the standard error output (STDERR). Using the second method UDO writes the destination format to the destination file and error messages to a log file with the suffix .ul?.</p>
<p>You have to pass single options to <b>UDO</b> : -al isn't the same as -a -l!</p>
<p>The name of the source file has to be the last option.</p>
 <h2>OPTIONS</h2>
<dl> 
<dt><b>-a, --ascii</b></dt> 
<dd>The source file will be converted to ASCII.</dd> 
<dt><b>--amg</b></dt> 
<dd>The source file will be converted to AmigaGuide.</dd> 
<dt><b>--aqv, --quickview</b></dt> 
<dd>The source file will be converted to Apple QuickView.</dd> 
<dt><b>-c, --c</b></dt> 
<dd>A C sourcecode will be generated from the source file. Normal text becomes comment, the content of the sourcecode environment becomes C code.</dd> 
<dt><b>--check</b></dt> 
<dd>Additional checkings will be activated.</dd> 
<dt><b>-d, --no-idxfile</b></dt> 
<dd>Suppresse the generation of index files.</dd> 
<dt><b>--drc</b></dt> 
<dd>The source file will be converted to David's Readme Compiler format.</dd> 
<dt><b>-D symbol</b></dt> 
<dd>Set the symbol `symbol' which can be tested in the source file with <i>!ifset</i></dd> 
<dt><b>--force-long</b></dt> 
<dd>Force files with long file names.</dd> 
<dt><b>--force-short</b></dt> 
<dd>Force files with short file names (8+3).</dd> 
<dt><b>-f, --pdflatex</b></dt> 
<dd>The source file will be converted to PDFLaTeX sourcecode.</dd> 
<dt><b>-g, --helptag</b></dt> 
<dd>The source file will be converted to HP Helptag SGML.</dd> 
<dt><b>--help</b></dt> 
<dd>Outputs a help page and quits.</dd> 
<dt><b>-h, --html</b></dt> 
<dd>The source file will be converted to HTML.</dd> 
<dt><b>-hh, --htmlhelp</b></dt> 
<dd>The source file will be converted to HTML-Help.</dd> 
<dt><b>-H, --hold</b></dt> 
<dd>You have to press a key before <b>UDO</b> finishes.</dd> 
<dt><b>-i, --info</b></dt> 
<dd>The source file will be converted to GNU Texinfo.</dd> 
<dt><b>--ipf</b></dt> 
<dd>The source file will be converted to OS/2 IPF format.</dd> 
<dt><b>--lyx</b></dt> 
<dd>The source file will be converted to LyX.</dd> 
<dt><b>-l, --no-logfile</b></dt> 
<dd>When using the Option -o <b>UDO</b> doesn't save a log file.</dd> 
<dt><b>-m, --man</b></dt> 
<dd>The source file will be converted to a manualpage.</dd> 
<dt><b>--map</b></dt> 
<dd>Generate a C header file with jump id's for the WinHelp format.</dd> 
<dt><b>--map-gfa</b></dt> 
<dd>Generate a GFA Basic header file with jump id's for the WinHelp format.</dd> 
<dt><b>--map-pas</b></dt> 
<dd>Generate a Pascal header file with jump id's for the WinHelp format.</dd> 
<dt><b>--map-vb</b></dt> 
<dd>Generate a VisualBasic header file with jump id's for the WinHelp format.</dd> 
<dt><b>-n, --nroff</b></dt> 
<dd>The source file will be converted to Nroff.</dd> 
<dt><b>-o F, --outfile F</b></dt> 
<dd><b>UDO</b> writes the output into the file named &quot;F&quot;.</dd> 
<dt><b>-P, --pascal</b></dt> 
<dd>A Pascal sourcecode will be generated from the source file. Normal text becomes comment, the content of the sourcecode environment becomes Pascal code.</dd> 
<dt><b>-p, --pchelp</b></dt> 
<dd>The source file will be converted to Pure C Help.</dd> 
<dt><b>--ps</b></dt> 
<dd>The source file will be converted to PostScript.</dd> 
<dt><b>-q, --quiet</b></dt> 
<dd><b>UDO</b> won't print anything to STDOUT or STDERR.</dd> 
<dt><b>-r, --rtf</b></dt> 
<dd>The source file will be converted to RTF.</dd> 
<dt><b>--save-upr</b></dt> 
<dd>Generate an additional project filr (.upr). There information about outfiles, infiles, nodes and index entries are listed.</dd> 
<dt><b>-s, --stg</b></dt> 
<dd>The source file will be converted to ST-Guide.</dd> 
<dt><b>--test</b></dt> 
<dd>When using this option <b>UDO</b> won't save a destination file.</dd> 
<dt><b>-t, --tex</b></dt> 
<dd>The source file will be converted to LaTeX.</dd> 
<dt><b>--tree</b></dt> 
<dd>When using this option <b>UDO</b> will save a file with the suffix .ut?. In this file you will see a tree with all files your source file includes.</dd> 
<dt><b>-u, --udo</b></dt> 
<dd>Generate one file in udo format containing all included source files. This allows one to put all source files into one udo file.</dd> 
<dt><b>--verbose</b></dt> 
<dd><b>UDO</b> will print some status information wile converting the source file.</dd> 
<dt><b>--version</b></dt> 
<dd>Outputs version information and quits <b>UDO</b></dd> 
<dt><b>-v, --vision</b></dt> 
<dd>The source file will be converted to Turbo Vision Help.</dd> 
<dt><b>-w, --win</b></dt> 
<dd>The source file will be converted to Windows Help.</dd> 
<dt><b>-w4, --win4</b></dt> 
<dd>The source file will be converted to Windows Help 4.</dd> 
<dt><b>-W, --no-warnings</b></dt> 
<dd>Warnings will be suppressed. Error messages will still be printed.</dd> 
<dt><b>-x, --linuxdoc</b></dt> 
<dd>The source file will be converted to Linuxdoc-SGML.</dd> 
<dt><b>-y, --no-hypfile</b></dt> 
<dd><b>UDO</b> doesn't save a file with syllabification hints (.uh?) when using the option -o.</dd> 
<dt><b>-@ F</b></dt> 
<dd><b>UDO</b> will read the options from the file named &quot;F&quot;.</dd>
</dl> <h2>EXAMPLES</h2>
<dl> 
<dt><b>udo file.u</b></dt> 
<dd> <p>Convert the source file `file.u' to ASCII (default) and print the output to the standard output and error messages to the standard error output.</p> </dd> 
<dt><b>udo --tex -o output.tex file.u</b></dt> 
<dd> <p>Convert the source file `file.u' to LaTeX and write the output to the file named `output.tex'. Warnings, error messages and additional information will be written to the log file named `output.ult'.</p> </dd> 
<dt><b>udo -s -y -l -o ! file.u</b></dt> 
<dd> <p>Convert the source file `file.u' to ST-Guide and write the output to `file.stg'. UDO won't save a log file or a file with syllabification patterns.</p> </dd>
</dl> <h2>ENVIRONMENT</h2>
<dl> 
<dt><b>HOME</b></dt> 
<dd>UDO looks for the file udo.ini in your home directory if <p><b>UDOPATH</b> doesn't exist.</p> </dd> 
<dt><b>LANG</b></dt> 
<dd>Sets the language UDO shall use for error messages if neither <b>LC_ALL</b> nor <b>LC_MESSAGES</b> exists.</dd> 
<dt><b>LC_ALL</b></dt> 
<dd>If this is set to `german' <b>UDO</b> prints German messages. If this variable doesn't exist <b>LC_MESSAGES</b> it tested instead.</dd> 
<dt><b>LC_MESSAGES</b></dt> 
<dd>See <b>LC_ALL</b> If this variable doesn't exist, too, <p><b>LANG</b> is tested instead.</p> </dd> 
<dt><b>UDOPATH</b></dt> 
<dd><b>UDO</b> looks for the file udo.ini in the directory defined by this variable. If <b>UDOPATH</b> doesn't exist <b>HOME</b> is tested instead.</dd>
</dl> <h2>EXIT STATUS</h2>
<dl> 
<dt><b>0</b></dt> 
<dd>Everything was OK.</dd> 
<dt><b>&gt;0</b></dt> 
<dd>An error has appeared.</dd>
</dl> <h2>AUTHOR</h2>
<p>Copyright (c) 1995, 1996, 1997 by <br/> Dirk Hagedorn (Dirk Hagedorn @ MK2, DirkHage@aol.com)</p>
