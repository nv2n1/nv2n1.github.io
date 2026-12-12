---

title: "dblatex(1)"
name: "dblatex"
section: "1"
letter: "d"
url: "/docs/linux/man/1-dblatex/"
description: "dblatex – convert DocBook to LaTeX, DVI, PostScript, and PDF"
---

<p> dblatex &#8211; convert DocBook to LaTeX, DVI, PostScript, and PDF </p>
<h2>SYNOPSIS</h2>
<dl>
<dt> <code>dblatex</code> [<code>options</code>] {<i>file</i>&nbsp;| -}</dt></dl>
<h2>DESCRIPTION</h2>
<dd>This manual page briefly documents the <code>dblatex</code> command. For more details read the PDF manual; see below. </dd>
<p> <code>dblatex</code> is a program that transforms your SGML/XML DocBook documents to DVI, PostScript or PDF by translating them into pure LaTeX as a first process. MathML 2.0 markups are supported, too. It started as a clone of DB2LaTeX.</p>
<h2>OPTIONS</h2>
<p> A summary of options is included below. For a complete description, see the PDF manual. </p>
<p> <code>-h</code>, <code>--help</code></p>
<dl>
<dd> Show a help message and exit.</dd></dl>
<p> <code>-b </code><i>backend</i>, <code>--backend=</code><i>backend</i></p>
<dl>
<dd> Backend driver to use: <i>pdftex</i> (default), <i>dvips</i>, or <i>xetex</i>.</dd></dl>
<p> <code>-B</code>, <code>--no-batch</code></p>
<dl>
<dd> All the tex output is printed.</dd></dl>
<p> <code>-c </code><i>config</i>, <code>-S </code><i>config</i>, <code>--config=</code><i>config</i></p>
<dl>
<dd> Configuration file. A configuration file can be used to group all the options and customizations to apply.</dd></dl>
<p> <code>-d</code>, <code>--debug</code></p>
<dl>
<dd> Debug mode: Keep the temporary directory in which dblatex actually works.</dd></dl>
<p> <code>-D</code>, <code>--dump</code></p>
<dl>
<dd> Dump the error stack when an error occurs (debug purpose).</dd></dl>
<p> <code>-e </code><i>indexstyle</i>, <code>--indexstyle </code><i>indexstyle</i></p>
<dl>
<dd> Index style file to pass to <code>makeindex</code> instead of the dblatex default index style.</dd></dl>
<p> <code>-f </code><i>figure_format</i>, <code>--fig-format=</code><i>figure_format</i></p>
<dl>
<dd> Input figure format: <i>fig</i>, <i>eps</i>. Used when not deduced from figure file extension.</dd></dl>
<p> <code>-F </code><i>input_format</i>, <code>--input-format=</code><i>input_format</i></p>
<dl>
<dd> Input file format: <i>sgml</i>, <i>xml</i> (default).</dd></dl>
<p> <code>-i </code><i>texinputs</i>, <code>--texinputs </code><i>texinputs</i></p>
<dl>
<dd> Path added to <code>TEXINPUTS</code></dd></dl>
<p> <code>-I </code><i>figure_path</i>, <code>--fig-path=</code><i>figure_path</i></p>
<dl>
<dd> Additional lookup path of the figures.</dd></dl>
<p> <code>-l </code><i>bst_path</i>, <code>--bst-path=</code><i>bst_path</i></p>
<dl>
<dd> Additional lookup path of the BibTeX styles.</dd></dl>
<p> <code>-L </code><i>bib_path</i>, <code>--bib-path=</code><i>bib_path</i></p>
<dl>
<dd> Additional lookup path of the BibTeX databases.</dd></dl>
<p> <code>-m </code><i>xslt</i>, <code>--xslt=</code><i>xslt</i></p>
<dl>
<dd> XSLT engine to use. The available engines are: xsltproc (default), 4xslt.</dd></dl>
<p> <code>-o </code><i>output</i>, <code>--output=</code><i>output</i></p>
<dl>
<dd> Output filename. When not specified, the input filename is used, with the suffix of the output format. The option is ignored if several books are chunked from a set. In this case the <code>-O</code> option is applied instead.</dd></dl>
<p> <code>-O </code><i>output_dir</i>, <code>--output-dir=</code><i>output_dir</i></p>
<dl>
<dd> Output directory of the books built from a set. When not specified, the current working directory is used instead. The option is ignored if a single document is outputed, and the <code>-o</code> is taken into account.</dd></dl>
<p> <code>-p </code><i>xsl_user</i>, <code>--xsl-user=</code><i>xsl_user</i></p>
<dl>
<dd> An XSL user stylesheet to use. Several user stylesheets can be specified, but the option order is meaningful: a user stylesheet takes precedence over previously defined user stylesheets.</dd></dl>
<p> <code>-P </code><i>param</i><code>=</code><i>value</i>, <code>--param=</code><i>param</i><code>=</code><i>value</i></p>
<dl>
<dd> Set an XSL parameter from command line.</dd></dl>
<p> <code>-q</code>, <code>--quiet</code></p>
<dl>
<dd> Less verbose, showing only TeX output messages and error messages.</dd></dl>
<p> <code>-r </code><i>script</i>, <code>--texpost=</code><i>script</i></p>
<dl>
<dd> Script called at the very end of the tex compilation. Its role is to modify the tex file or one of the compilation files before the last round.</dd></dl>
<p> <code>-s </code><i>latex_style</i>, <code>--texstyle=</code><i>latex_style</i></p>
<dl>
<dd> Latex style to apply. It can be a package name, or directly a latex package path. A package name must be without a directory path and without the &#8216;.sty&#8217; extension. On the contrary, a full latex package path can contain a directory path, but must ends with the &#8216;.sty&#8217; extension.</dd></dl>
<p> <code>-t </code><i>format</i>, <code>--type=</code><i>format</i></p>
<dl>
<dd> Output format. Available formats: <i>tex</i>, <i>dvi</i>, <i>ps</i>, <i>pdf</i> (default).</dd></dl>
<p> <code>--dvi</code></p>
<dl>
<dd> DVI output. Equivalent to <code>-tdvi</code>.</dd></dl>
<p> <code>--pdf</code></p>
<dl>
<dd> PDF output. Equivalent to <code>-tpdf</code>.</dd></dl>
<p> <code>--ps</code></p>
<dl>
<dd> PostScript output. Equivalent to <code>-tps</code>.</dd></dl>
<p> <code>-T </code><i>style</i>, <code>--style=</code><i>style</i></p>
<dl>
<dd> Output style, predefined are: <i>db2latex</i>, <i>simple</i>, <i>native</i> (default).</dd></dl>
<p> <code>-v</code>, <code>--version</code></p>
<dl>
<dd> Display the dblatex version.</dd></dl>
<p> <code>-V</code>, <code>--verbose</code></p>
<dl>
<dd> Verbose mode, showing the running commands</dd></dl>
<p> <code>-x </code><i>xslt_options</i>, <code>--xslt-opts=</code><i>xslt_options</i></p>
<dl>
<dd> Arguments directly passed to the XSLT engine</dd></dl>
<p> <code>-X</code>, <code>--no-external</code></p>
<dl>
<dd> Disable the external text file support. This support is needed for callouts on external files referenced by textdata or imagedata, but it can be disabled if the document does not contain such callouts. Disabling this support can improve the processing performance for big documents.</dd></dl>
<h2>FILES AND DIRECTORIES</h2>
<p> $HOME/.dblatex/</p>
<dl>
<dd> User configuration directory.</dd></dl>
<p> /etc/dblatex/</p>
<dl>
<dd> System-wide configuration directory.</dd></dl>
<p> The predefined output styles are located in the installed package directory.</p>
<h2>ENVIRONMENT VARIABLES</h2>
<p> <code>DBLATEX_CONFIG_FILES</code></p>
<dl>
<dd> Extra configuration directories that may contain some dblatex configuration files.</dd></dl>
<h2>EXAMPLES</h2>
<p> To produce myfile.pdf from myfile.xml: </p>
<dl>
<dd>
<pre>
dblatex myfile.xml
</pre>
</dd></dl>
<p> To set some XSL parameters from the command line: </p>
<dl>
<dd>
<pre>
dblatex -P latex.babel.language=de myfile.xml
</pre>
</dd></dl>
<p> To use the db2latex output style: </p>
<dl>
<dd>
<pre>
dblatex -T db2latex myfile.xml
</pre>
</dd></dl>
<p> To apply your own latex style: </p>
<dl>
<dd>
<pre>
dblatex -s mystyle myfile.xml
dblatex -s /path/to/mystyle.sty myfile.xml
</pre>
</dd></dl>
<p> To pass extra arguments to the XSLT engine: </p>
<dl>
<dd>
<pre>
dblatex -x &quot;--path /path/to/load/entity&quot; myfile.xml
</pre>
</dd></dl>
<p> To use <code>dblatex</code> and profiling: </p>
<dl>
<dd>
<pre>
xsltproc --param profile.attribute &quot;'output'&quot; \
         --param profile.value &quot;'pdf'&quot; \
         /path/to/profiling/profile.xsl \
         myfile.xml | dblatex -o myfile.pdf -
</pre>
</dd></dl>
<p> To build a set of books: </p>
<dl>
<dd>
<pre>
dblatex -O /path/to/chunk/dir -Pset.book.num=all myfile.xml
</pre>
</dd></dl>
<h2>SEE ALSO</h2>
<p> The program is documented fully by &quot;DocBook to LaTeX Publishing &#8211; User Manual&quot; available in the package&#8217;s documentation directory.</p>
<h2>AUTHORS</h2>
<p> <code>Benoit Guillon</code></p>
<dl>
<dd> Upstream maintainer</dd></dl>
<p> <code>Andreas Hoenen</code> &lt;andreas.hoenen [at] arcor.de&gt;</p>
<dl>
<dd> Debian maintainer</dd></dl>
<h2>COPYRIGHT</h2>
<p> Copyright &#169; 2005, 2006, 2007, 2008, 2009, 2010, 2011, 2012 Andreas Hoenen </p>
<p> This manual page was written for the Debian(TM) system (but it may be used by others). </p>
<p> Permission is granted to copy, distribute and/or modify this document under the terms of the GNU General Public License, Version 2 or any later version published by the Free Software Foundation. </p>
<p> On Debian(TM) systems, the complete text of the GNU General Public License can be found in /usr/share/common-licenses/GPL. </p>
