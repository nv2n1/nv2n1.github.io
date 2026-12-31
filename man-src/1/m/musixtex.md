---

title: "musixtex(1)"
name: "musixtex"
section: "1"
letter: "m"
url: "/docs/linux/man/1-musixtex/"
description: "musixtex – processes MusiXTeX files, using pre-processors prepmx, xml2pmx, pmxab and autosp as necessary, and then deletes intermediate and log files (unless -i is used)"
---

<p>musixtex – processes MusiXTeX files, using pre-processors prepmx, xml2pmx, pmxab and autosp as necessary, and then deletes intermediate and log files (unless <b>-i</b> is used)</p> <h2>SYNOPSIS</h2>
<pre><code>[ texlua ] musixtex[.lua] { option | jobname [ .xml | .mtx | .pmx | .aspc | .tex | .ltx ] } ...</code></pre><h2>DESCRIPTION</h2>
<dl> 
<dt>If a jobname argument has a .tex extension, the default effect is to process the file using</dt> 
 
<dt><b><a href="/docs/linux/man/1-etex/">etex</a></b>(1)</dt> 
<dd>(first pass)</dd> 
<dt><b><a href="/docs/linux/man/1-musixflx/">musixflx</a></b>(1)</dt> 
<dd>(second pass)</dd> 
<dt><b><a href="/docs/linux/man/1-etex/">etex</a></b>(1)</dt> 
<dd>(third pass)</dd> 
<dt><b><a href="/docs/linux/man/1-dvips/">dvips</a></b>(1)</dt> 
<dd>(dvi to Postscript)</dd> 
<dt><b><a href="/docs/linux/man/1-ps2pdf/">ps2pdf</a></b>(1)</dt> 
<dd>(Postscript to Portable Document Format)</dd> 
<dt>normally followed by removal of intermediate and log files. A log musixtex.log is generated, even if other log files are removed.</dt> 

</dl>
<p>If a jobname argument has a .pmx extension, the file is first preprocessed using <b><a href="/docs/linux/man/1-pmxab/">pmxab</a></b>(1) and the resulting .tex file is processed as above.</p>
<p>If a jobname argument has a .xml extension, the file is first preprocessed using <b><a href="/docs/linux/man/1-xml2pmx/">xml2pmx</a></b>(1) and the resulting .pmx file is processed as above.</p>
<p>If a jobname argument has a .mtx extension, the file is first preprocessed using <b><a href="/docs/linux/man/1-prepmx/">prepmx</a></b>(1) and the resulting .pmx file is processed as above.</p>
<p>If a jobname argument has a .ltx extension, the file is processed using <b><a href="/docs/linux/man/1-latex/">latex</a></b>(1) (or <b><a href="/docs/linux/man/1-pdflatex/">pdflatex</a></b>(1)) in place of <b>etex</b>.</p>
<p>If a jobname argument has a .aspc extension, the file is first preprocessed using <b><a href="/docs/linux/man/1-autosp/">autosp</a></b>(1) and the resulting .tex or .ltx file is processed as above.</p>
<p>If a jobname argument has none of these extensions, the script will look for a file <i>jobname</i>.xml or <i>jobname</i>.mtx or <i>jobname</i>.pmx or <i>jobname</i>.aspc or <i>jobname</i>.tex or <i>jobname</i>.ltx<i>,</i> in that order, and process it as above.</p> <h2>OPTIONS</h2>
<dl> 
<dt><b>-v, -version, --version</b></dt> 
<dd>output program name and version number, and quit</dd> 
<dt><b>-h, -help, --help</b></dt> 
<dd>output usage summary and quit</dd> 
<dt><b>-l</b></dt> 
<dd>assume LaTeX source; implied if the file has .ltx extension</dd> 
<dt><b>-p</b></dt> 
<dd>change the TeX processor to <b><a href="/docs/linux/man/1-pdfetex/">pdfetex</a></b>(1) or <b><a href="/docs/linux/man/1-pdflatex/">pdflatex</a></b>(1) (and doesn't run a dvi processor)</dd> 
<dt><b>-c</b></dt> 
<dd>preprocess pmx file using <b><a href="/docs/linux/man/1-pmxchords/">pmxchords</a></b>(1)</dd> 
<dt><b>-d</b></dt> 
<dd>don't generate a .ps file and change the dvi processor to <b><a href="/docs/linux/man/1-dvipdfm/">dvipdfm</a></b>(1)</dd> 
<dt><b>-D dvix</b></dt> 
<dd>use <b>dvix</b> as the dvi processor; e.g., -D &quot;dvipdfm -m 0.9&quot;. Use -d <i>before</i> -D to suppress .ps generation.</dd> 
<dt><b>-P ps2pdf</b></dt> 
<dd>use <b>ps2pdf</b> as the Postscript processor; e.g., -P &quot;ps2pdf -sPAPERSIZE=a4&quot;</dd> 
<dt><b>-F fmt</b></dt> 
<dd>use <b>fmt</b> as the TeX processor; e.g., -F &quot;luatex --output-format=dvi&quot;. Another example: it is possible to minimize TeX output by using -F &quot;texfot etex&quot;.</dd> 
<dt><b>-m</b></dt> 
<dd>stop processing at the pmx file</dd> 
<dt><b>-M mtxx</b></dt> 
<dd>use <b>mtxx</b> as the mtx preprocessor; e.g., -M &quot;prepmx -i&quot;.</dd> 
<dt><b>-X pmxx</b></dt> 
<dd>use <b>pmxx</b> as the pmx preprocessor; e.g., -X &quot;./pmxab&quot;,</dd> 
<dt><b>-A aspcx</b></dt> 
<dd>use <b>aspcx</b> as the aspc preprocessor; e.g., -A &quot;autosp -l&quot;.</dd> 
<dt><b>-L xmlx</b></dt> 
<dd>use <b>xmlx</b> as the xml preprocessor; e.g., -L &quot;./XML2PMX&quot;.</dd> 
<dt><b>-t</b></dt> 
<dd>stop processing at the tex/mid files</dd> 
<dt><b>-s</b></dt> 
<dd>stop processing at the dvi file</dd> 
<dt><b>-g</b></dt> 
<dd>stop processing at the ps file</dd> 
<dt><b>-i</b></dt> 
<dd>retain intermediate and log files</dd> 
<dt><b>-1</b></dt> 
<dd>one-pass [pdf][la]tex processing; i.e., without calling <b>musixflx</b></dd> 
<dt><b>-x</b></dt> 
<dd>call <b><a href="/docs/linux/man/1-makeindex/">makeindex</a></b>(1) to update index database</dd> 
<dt><b>-f</b></dt> 
<dd>restore default processing</dd> 
<dt><b>-q</b></dt> 
<dd>quiet mode (only musixtex's own messages); other messages are diverted to a temporary file. If an error occurs at the TeX stage, processing halts immediately and the tail of the log file is sent to stderr. Version information is copied from the temporary file to the log file.  </dd> 
<dt>Options affect processing of all succeeding MusiXTeX files unless changed by another option. Option flags cannot be combined; e.g., use <b> -l -x </b> rather than <b> -lx</b>.</dt> 
<dd> <p>Note that four TeX engines are available via the -l and -p options:</p> </dd> 
<dt> <br/> etex default</dt> 
<dd>latex -l <br/> pdfetex -p <br/> pdflatex -l -p</dd> 
<dt>If the -F option is used, options -l and -p need to be set if the engine name does not contain &quot;latex&quot; and &quot;pdf&quot; respectively. For example, the above four engines can be replaced by:</dt> 
<dd>-F &quot;luatex --output-format=dvi&quot; <br/> -F &quot;lualatex --output-format=dvi&quot; <br/> -F &quot;luatex&quot; -p <br/> -F &quot;lualatex&quot; -p  </dd>
</dl> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/1-autosp/">autosp</a></b>(1), <b><a href="/docs/linux/man/1-etex/">etex</a></b>(1), <b><a href="/docs/linux/man/1-latex/">latex</a></b>(1), <b><a href="/docs/linux/man/1-pdfetex/">pdfetex</a></b>(1), <b><a href="/docs/linux/man/1-pdflatex/">pdflatex</a></b>(1), <b><a href="/docs/linux/man/1-makeindex/">makeindex</a></b>(1), <b><a href="/docs/linux/man/1-musixflx/">musixflx</a></b>(1), <b><a href="/docs/linux/man/1-dvipdfm/">dvipdfm</a></b>(1), <b><a href="/docs/linux/man/1-dvips/">dvips</a></b>(1), <b><a href="/docs/linux/man/1-pmxab/">pmxab</a></b>(1), <b><a href="/docs/linux/man/1-pmxchords/">pmxchords</a></b>(1), <b><a href="/docs/linux/man/1-prepmx/">prepmx</a></b>(1), <b><a href="/docs/linux/man/1-ps2pdf/">ps2pdf</a></b>(1), <b><a href="/docs/linux/man/1-xml2pmx/">xml2pmx</a></b>(1) and musixdoc.pdf.</p> <h2>AUTHOR</h2>
<p>This manual page was written by Bob Tennent &lt;rdt@cs.queensu.ca&gt;. To generate PDF, use groff -man musixtex.1 -T pdf &gt; musixtex.1.pdf.</p>
