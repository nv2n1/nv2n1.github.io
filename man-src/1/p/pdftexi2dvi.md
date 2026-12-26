---

title: "pdftexi2dvi(1)"
name: "pdftexi2dvi"
section: "1"
letter: "p"
url: "/docs/linux/man/1-pdftexi2dvi/"
description: "texi2dvi – convert Texinfo documents to DVI or PDF"
---

<p>texi2dvi – convert Texinfo documents to DVI or PDF</p> <h2>SYNOPSIS</h2>
<pre><code>texi2dvi [OPTION]... FILE...
  
  texi2pdf [OPTION]... FILE...
  
  pdftexi2dvi [OPTION]... FILE...</code></pre><h2>DESCRIPTION</h2>
<p>Run each Texinfo or (La)TeX FILE through TeX in turn until all cross-references are resolved, building all indices. The directory containing each FILE is searched for included files. The suffix of FILE is used to determine its language ((La)TeX or Texinfo). To process (e)plain TeX files, set the environment variable LATEX=tex.</p>
<p>When invoked as `texi2pdf' or given the option <b>--pdf</b> generate PDF output. Otherwise, generate DVI.</p> <h3>General options:</h3>
<dl> 
<dt><b>-D</b>, <b>--debug</b></dt> 
<dd>turn on shell debugging (set <b>-x</b>)</dd> 
<dt><b>-h</b>, <b>--help</b></dt> 
<dd>display this help and exit successfully</dd> 
<dt><b>-o</b>, <b>--output</b>=<i>OFILE</i></dt> 
<dd>leave output in OFILE; only one input FILE is allowed</dd> 
<dt><b>-q</b>, <b>--quiet</b></dt> 
<dd>no output unless errors</dd> 
<dt><b>-v</b>, <b>--version</b></dt> 
<dd>display version information and exit successfully</dd> 
<dt><b>-V</b>, <b>--verbose</b></dt> 
<dd>report on what is done</dd> 
<dt><b>--max-iterations</b>=<i>N</i></dt> 
<dd>don't process files more than N times [7]</dd> 
<dt><b>--mostly-clean</b></dt> 
<dd>remove auxiliary files or directories from previous runs (but not the output)</dd>
</dl> <h3>Output format:</h3>
<dl> 
<dt><b>--dvi</b></dt> 
<dd>output a DVI file [default]</dd> 
<dt><b>--dvipdf</b></dt> 
<dd>output a PDF file via DVI (using a dvi-to-pdf program)</dd> 
<dt><b>-p</b>, <b>--pdf</b></dt> 
<dd>use pdftex or pdflatex for processing</dd> 
<dt><b>--ps</b></dt> 
<dd>output a PostScript file via DVI (using dvips)</dd>
</dl> <h3>TeX tuning:</h3>
<dl> 
<dt><b>-E</b>, <b>--expand</b></dt> 
<dd>macro expansion using makeinfo</dd> 
<dt><b>-I</b> DIR</dt> 
<dd>search DIR for Texinfo files</dd> 
<dt><b>-l</b>, <b>--language</b>=<i>LANG</i></dt> 
<dd>specify LANG for FILE, either latex or texinfo</dd> 
<dt><b>--no-line-error</b></dt> 
<dd>do not pass <b>--file-line-error</b> to TeX</dd> 
<dt><b>--shell-escape</b></dt> 
<dd>pass <b>--shell-escape</b> to TeX</dd> 
<dt><b>--src-specials</b></dt> 
<dd>pass <b>--src-specials</b> to TeX</dd> 
<dt><b>--translate-file</b>=<i>FILE</i></dt> 
<dd>use given charset translation file for TeX</dd> 
<dt><b>-t</b>, <b>--command</b>=<i>CMD</i></dt> 
<dd>insert CMD in copy of input file</dd>
</dl> <h3>Build modes:</h3>
<dl> 
<dt><b>--build</b>=<i>MODE</i></dt> 
<dd>specify the treatment of auxiliary files [local]</dd> 
<dt><b>--tidy</b></dt> 
<dd>same as <b>--build</b>=<i>tidy</i></dd> 
<dt><b>-c</b>, <b>--clean</b></dt> 
<dd>same as <b>--build</b>=<i>clean</i></dd> 
<dt><b>--build-dir</b>=<i>DIR</i></dt> 
<dd>specify where the tidy compilation is performed; implies <b>--tidy</b></dd>
</dl>
<p>The MODE specifies where the TeX compilation takes place, and, as a consequence, how auxiliary files are treated.</p> <h3>Valid values of MODE are:</h3>
<dl> 
<dt>`local'</dt> 
<dd>compile in the current directory, leaving all the auxiliary files around. This is the traditional TeX use.</dd> 
<dt>`tidy'</dt> 
<dd>compile in a local *.t2d directory, where the auxiliary files are left. Output files are copied back to the original file.</dd> 
<dt>`clean'</dt> 
<dd>same as `tidy', but remove the auxiliary directory afterwards. Every compilation therefore requires the full cycle.</dd>
</dl>
<p>The build mode can also be set using the environment variable TEXI2DVI_BUILD_MODE. The tidy build directory can also be set using the environment variable TEXI2DVI_BUILD_DIRECTORY.</p>
<p>The values of these environment variables are used to run the corresponding commands, if they are set:</p>
<dl> 
 
<dd>BIBER BIBTEX DVIPDF DVIPS EGREP LATEX MAKEINDEX MAKEINFO PDFLATEX PDFTEX SED TEX TEXINDEX TEXINDY THUMBPDF_CMD</dd>
</dl>
<p>Regarding <b>--dvipdf</b>, if DVIPDF is not set in the environment, the following programs are looked for (in this order): dvipdfmx dvipdfm dvipdf dvi2pdf dvitopdf.</p>
<p>If Texinfo is installed on your site, then the command</p>
<dl> 
 
<dd>info texi2dvi</dd>
</dl>
<p>should give you access to more documentation.</p> <h2>REPORTING BUGS</h2>
<p>Report bugs to bug-texinfo@gnu.org, general questions and discussion to help-texinfo@gnu.org. <br/> GNU Texinfo home page: &lt;https://www.gnu.org/software/texinfo/&gt; <br/> General help using GNU software: &lt;http://www.gnu.org/gethelp/&gt;</p> <h2>COPYRIGHT</h2>
<p>Copyright © 2026 Free Software Foundation, Inc. License GPLv3+: GNU GPL version 3 or later &lt;https://gnu.org/licenses/gpl.html&gt; <br/> This is free software: you are free to change and redistribute it. There is NO WARRANTY, to the extent permitted by law.</p> <h2>SEE ALSO</h2>
<p>The full documentation for <b>texi2dvi</b> is maintained as a Texinfo manual. If the <b>info</b> and <b>texi2dvi</b> programs are properly installed at your site, the command</p>
<dl> 
 
<dd><b>info texi2dvi</b></dd>
</dl>
<p>should give you access to the complete manual.</p>
