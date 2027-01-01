---

title: "dblatex(1)"
name: "dblatex"
section: "1"
letter: "d"
url: "/docs/linux/man/1-dblatex/"
description: "dblatex – convert DocBook to LaTeX, DVI, PostScript, and PDF"
---

<p>dblatex – convert DocBook to LaTeX, DVI, PostScript, and PDF</p> <h2>SYNOPSIS</h2>
<pre><code>dblatex [options] {file | -}</code></pre><h2>DESCRIPTION</h2>
<p>This manual page briefly documents the <b>dblatex</b> command. For more details read the PDF manual; see below.</p>
<p><b>dblatex</b> is a program that transforms your SGML/XML DocBook documents to DVI, PostScript or PDF by translating them into pure LaTeX as a first process. MathML 2.0 markups are supported, too. It started as a clone of DB2LaTeX.</p> <h2>OPTIONS</h2>
<p>A summary of options is included below. For a complete description, see the PDF manual.</p>
<p><b>-h</b>, <b>--help</b></p>
<p>Show a help message and exit.</p>
<p><b>-b </b><b></b><i>backend</i>, <b>--backend=</b><b></b><i>backend</i></p>
<p>Backend driver to use: <i>pdftex</i> (default), <i>dvips</i>, or <i>xetex</i>.</p>
<p><b>-B</b>, <b>--no-batch</b></p>
<p>All the tex output is printed.</p>
<p><b>-c </b><b></b><i>config</i>, <b>-S </b><b></b><i>config</i>, <b>--config=</b><b></b><i>config</i></p>
<p>Configuration file. A configuration file can be used to group all the options and customizations to apply.</p>
<p><b>-d</b>, <b>--debug</b></p>
<p>Debug mode: Keep the temporary directory in which dblatex actually works.</p>
<p><b>-D</b>, <b>--dump</b></p>
<p>Dump the error stack when an error occurs (debug purpose).</p>
<p><b>-e </b><b></b><i>indexstyle</i>, <b>--indexstyle </b><b></b><i>indexstyle</i></p>
<p>Index style file to pass to <b>makeindex</b> instead of the dblatex default index style.</p>
<p><b>-f </b><b></b><i>figure_format</i>, <b>--fig-format=</b><b></b><i>figure_format</i></p>
<p>Input figure format: <i>fig</i>, <i>eps</i>. Used when not deduced from figure file extension.</p>
<p><b>-F </b><b></b><i>input_format</i>, <b>--input-format=</b><b></b><i>input_format</i></p>
<p>Input file format: <i>sgml</i>, <i>xml</i> (default).</p>
<p><b>-i </b><b></b><i>texinputs</i>, <b>--texinputs </b><b></b><i>texinputs</i></p>
<p>Path added to <b>TEXINPUTS</b></p>
<p><b>-I </b><b></b><i>figure_path</i>, <b>--fig-path=</b><b></b><i>figure_path</i></p>
<p>Additional lookup path of the figures.</p>
<p><b>-l </b><b></b><i>bst_path</i>, <b>--bst-path=</b><b></b><i>bst_path</i></p>
<p>Additional lookup path of the BibTeX styles.</p>
<p><b>-L </b><b></b><i>bib_path</i>, <b>--bib-path=</b><b></b><i>bib_path</i></p>
<p>Additional lookup path of the BibTeX databases.</p>
<p><b>-m </b><b></b><i>xslt</i>, <b>--xslt=</b><b></b><i>xslt</i></p>
<p>XSLT engine to use. The available engines are: xsltproc (default), 4xslt, saxon.</p>
<p><b>-o </b><b></b><i>output</i>, <b>--output=</b><b></b><i>output</i></p>
<p>Output filename. When not specified, the input filename is used, with the suffix of the output format. The option is ignored if several books are chunked from a set. In this case the <b>-O</b> option is applied instead.</p>
<p><b>-O </b><b></b><i>output_dir</i>, <b>--output-dir=</b><b></b><i>output_dir</i></p>
<p>Output directory of the books built from a set. When not specified, the current working directory is used instead. The option is ignored if a single document is outputed, and the <b>-o</b> is taken into account.</p>
<p><b>-p </b><b></b><i>xsl_user</i>, <b>--xsl-user=</b><b></b><i>xsl_user</i></p>
<p>An XSL user stylesheet to use. Several user stylesheets can be specified, but the option order is meaningful: a user stylesheet takes precedence over previously defined user stylesheets.</p>
<p><b>-P </b><b></b><i>param</i><b>=</b><b></b><i>value</i>, <b>--param=</b><b></b><i>param</i><b>=</b><b></b><i>value</i></p>
<p>Set an XSL parameter from command line.</p>
<p><b>-q</b>, <b>--quiet</b></p>
<p>Less verbose, showing only TeX output messages and error messages.</p>
<p><b>-r </b><b>[plugin:]</b><b></b><i>script</i>, <b>--texpost=</b><b>[plugin:]</b><b></b><i>script</i></p>
<p>Script called at the very end of the tex compilation. Its role is to modify the tex file or one of the compilation files before the last round. The <i>script</i> can be a python plugin. In this case add the prefix term 'plugin:'.</p>
<p><b>-s </b><b></b><i>latex_style</i>, <b>--texstyle=</b><b></b><i>latex_style</i></p>
<p>Latex style to apply. It can be a package name, or directly a latex package path. A package name must be without a directory path and without the '.sty' extension. On the contrary, a full latex package path can contain a directory path, but must ends with the '.sty' extension.</p>
<p><b>-t </b><b></b><i>format</i>, <b>--type=</b><b></b><i>format</i></p>
<p>Output format. Available formats: <i>tex</i>, <i>dvi</i>, <i>ps</i>, <i>pdf</i> (default).</p>
<p><b>--dvi</b></p>
<p>DVI output. Equivalent to <b>-tdvi</b>.</p>
<p><b>--pdf</b></p>
<p>PDF output. Equivalent to <b>-tpdf</b>.</p>
<p><b>--ps</b></p>
<p>PostScript output. Equivalent to <b>-tps</b>.</p>
<p><b>-T </b><b></b><i>style</i>, <b>--style=</b><b></b><i>style</i></p>
<p>Output style, predefined are: <i>db2latex</i>, <i>simple</i>, <i>native</i> (default).</p>
<p><b>-v</b>, <b>--version</b></p>
<p>Display the dblatex version.</p>
<p><b>-V</b>, <b>--verbose</b></p>
<p>Verbose mode, showing the running commands</p>
<p><b>-x </b><b></b><i>xslt_options</i>, <b>--xslt-opts=</b><b></b><i>xslt_options</i></p>
<p>Arguments directly passed to the XSLT engine</p>
<p><b>-X</b>, <b>--no-external</b></p>
<p>Disable the external text file support. This support is needed for callouts on external files referenced by textdata or imagedata, but it can be disabled if the document does not contain such callouts. Disabling this support can improve the processing performance for big documents.</p> <h2>FILES AND DIRECTORIES</h2>
<p>$HOME/.dblatex/</p>
<p>User configuration directory.</p>
<p>/etc/dblatex/</p>
<p>System-wide configuration directory.</p>
<p>The predefined output styles are located in the installed package directory.</p> <h2>ENVIRONMENT VARIABLES</h2>
<p><b>DBLATEX_CONFIG_FILES</b></p>
<p>Extra configuration directories that may contain some dblatex configuration files.</p> <h2>EXAMPLES</h2>
<p>To produce myfile.pdf from myfile.xml:</p>
 <pre>dblatex myfile.xml</pre> <p>To set some XSL parameters from the command line:</p>
 <pre>dblatex -P latex.babel.language=de myfile.xml</pre> <p>To use your XSL stylesheet:</p>
 <pre>dblatex -p myconfig.xsl myfile.xml</pre> <p>To use the db2latex output style:</p>
 <pre>dblatex -T db2latex myfile.xml</pre> <p>To apply your own latex style:</p>
 <pre>dblatex -s mystyle myfile.xml
dblatex -s /path/to/mystyle.sty myfile.xml</pre> <p>To pass extra arguments to the XSLT engine:</p>
 <pre>dblatex -x &quot;--path /path/to/load/entity&quot; myfile.xml</pre> <p>To use <b>dblatex</b> and profiling:</p>
 <pre>xsltproc --param profile.attribute &quot;'output'&quot; \
         --param profile.value &quot;'pdf'&quot; \
         /path/to/profiling/profile.xsl \
         myfile.xml | dblatex -o myfile.pdf -</pre> <p>To build a set of books:</p>
 <pre>dblatex -O /path/to/chunk/dir -Pset.book.num=all myfile.xml</pre>  <h2>SEE ALSO</h2>
<p>The program is documented fully by &quot;DocBook to LaTeX Publishing - User Manual&quot; available in the package's documentation directory.</p> <h2>AUTHORS</h2>
<p><b>Benoit Guillon</b></p>
<p>Upstream maintainer</p>
<p><b>Andreas Hoenen</b> &lt;andreas.hoenen@arcor.de&gt;</p>
<p>Debian maintainer</p> <h2>COPYRIGHT</h2>
<p>Copyright © 2005, 2006, 2007, 2008, 2009, 2010, 2011, 2012, 2013, 2014, 2015 Andreas Hoenen <br/>
</p>
<p>This manual page was written for the Debian(TM) system (but it may be used by others).</p>
<p>Permission is granted to copy, distribute and/or modify this document under the terms of the GNU General Public License, Version 2 or any later version published by the Free Software Foundation.</p>
<p>On Debian(TM) systems, the complete text of the GNU General Public License can be found in /usr/share/common-licenses/GPL.</p>
