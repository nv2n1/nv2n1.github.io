---

title: "rubber-pipe(1)"
name: "rubber-pipe"
section: "1"
letter: "r"
url: "/docs/linux/man/1-rubber-pipe/"
description: "rubber – a building system for LaTeX documents"
---

<p>rubber – a building system for LaTeX documents</p> <h2>SYNOPSIS</h2>
<pre><code>rubber [options] sources ...
rubber-pipe [options]</code></pre><h2>DESCRIPTION</h2>
<p>Rubber is a wrapper for LaTeX and companion programs. Its purpose is, given a LaTeX source to process, to compile it enough times to resolve all references, possibly running satellite programs such as BibTeX, makeindex, Metapost, etc. to produce appropriate data files.</p>
<p>The command <b>rubber</b> builds the specified documents completely. The source files may be either LaTeX sources (in which case the suffix .tex may be omitted) or documents in a format Rubber knows how to translate into LaTeX. If one compilation fails, the whole process stops, including the compilation of the next documents on the command line, and <b>rubber</b> returns a non-zero exit code.</p>
<p>The command <b>rubber-pipe</b> does the same for one document but it reads the LaTeX source from standard input and dumps the compiled document on standard output.</p>
<p>Some information cannot be extracted from the LaTeX sources. This is the case, for instance, with the search paths (which can be specified in environment variables like TEXINPUTS), or the style to be used with Makeindex. To address this problem, one can add information for Rubber in the comments of the LaTeX sources, see section <b>DIRECTIVES</b>.</p> <h2>OPTIONS</h2>
<p>The options are used either to choose the action to be performed or to configure the building process. They are mostly the same in <b>rubber</b> and <b>rubber-pipe</b>. Options are parsed using GNU Getopt conventions.</p>
<dl> 
<dt><b>-b, --bzip2</b></dt> 
<dd>Compress the final document (in <i>bzip2</i> format). This is equivalent to saying <i>-o bzip2</i> after all other options.</dd> 
<dt><b>--clean</b></dt> 
<dd>Remove all files produced by the compilation, instead of building the document. This option is present in <b>rubber</b> only. It applies to the compilation as it would be done with the other options of the command line, i.e. saying &quot;rubber --clean foo&quot; will not delete foo.ps, while saying &quot;rubber --ps --clean foo&quot; will.</dd> 
<dt><b>-c, --command</b><i> &lt;command&gt;</i></dt> 
<dd>Execute the specified command (or directive) <i>before</i> parsing the input files. See section <b>DIRECTIVES</b> for details.</dd> 
<dt><b>-e, --epilogue</b><i> &lt;command&gt;</i></dt> 
<dd>Execute the specified command (or directive) <i>after</i> parsing the input files. See section <b>DIRECTIVES</b> for details.</dd> 
<dt><b>-f, --force</b></dt> 
<dd>Force at least one compilation of the source. This may be useful, for instance, if some unusual dependency was modified (e.g. a package in a system directory). This option is irrelevant in <b>rubber-pipe</b>.</dd> 
<dt><b>-z, --gzip</b></dt> 
<dd>Compress the final document (in <i>gzip</i> format). This is equivalent to saying <i>-o gz</i> after all other options.</dd> 
<dt><b>-h, --help</b></dt> 
<dd>Display the list of all available options and exit nicely.</dd> 
<dt><b>--inplace</b></dt> 
<dd>Go to the directory of the source files before compiling, so that compilation results are in the same place as their sources.</dd> 
<dt><b>--into</b><i> &lt;directory&gt;</i></dt> 
<dd>Go to the specified directory before compiling, so that all files are produced there and not in the current directory.</dd> 
<dt><b>--jobname</b><i> &lt;name&gt;</i></dt> 
<dd>Specify a job name different from the base file name. This changes the name of output files and only applies to the first target.</dd> 
<dt><b>-k, --keep</b></dt> 
<dd>This option is used in <b>rubber-pipe</b> only. With this option, the temporary files will not be removed after compiling the document and dumping the results on standard output. The temporary document is named rubtmpX.tex, where X is a number such that no file of that name exists initially.</dd> 
<dt><b>-n, --maxerr</b><i> &lt;num&gt;</i></dt> 
<dd>Set the maximum number of displayed errors. By default, up to 10 errors are reported, saying <i>-n -1</i> displays all errors.</dd> 
<dt><b>-m, --module</b><i> &lt;module&gt;</i><b>[:</b><i>&lt;args&gt;</i><b>]</b></dt> 
<dd>Use the specified module in addition to the document's packages. Arguments can be passed to the package by adding them after a colon, they correspond to the package options in LaTeX. The module is loaded <i>before</i> parsing the document's sources.</dd> 
<dt><b>--only</b><i> &lt;sources&gt;</i></dt> 
<dd>Compile the document partially, including only the specified sources. This works by inserting a call to \includeonly on the command line. The argument is a comma-separated list of file names.</dd> 
<dt><b>-o, --post</b> &lt;module&gt;<b>[:</b>&lt;args&gt;<b>]</b></dt> 
<dd>Use the specified module as a post-processor. This is similar to the <i>-m</i> options except that the module is loaded <i>after</i> parsing the document.</dd> 
<dt><b>-d, --pdf</b></dt> 
<dd>Produce PDF output. When this option comes after <i>--ps</i> (for instance in the form <i>-pd</i>) it is a synonym for <i>-o ps2pdf</i>, otherwise it acts as <i>-m pdftex</i>, in order to use pdfLaTeX instead of LaTeX.</dd> 
<dt><b>-p, --ps</b></dt> 
<dd>Process the DVI produced by the process through <b><a href="/docs/linux/man/1-dvips/">dvips</a></b>(1) to produce a PostScript document. This option is a synonym for <i>-o dvips</i>, it cannot come after <i>--pdf</i>.</dd> 
<dt><b>-q, --quiet</b></dt> 
<dd>Decrease the verbosity level. This is the reverse of <i>-v</i>.</dd> 
<dt><b>-r, --read</b><i> &lt;file&gt;</i></dt> 
<dd>Read additional directives from the specified file (see also the directive &quot;read&quot;).</dd> 
<dt><b>-S, --src-specials</b></dt> 
<dd>Enable generation of source specials if the compiler supports it. This is equivalent to setting the variable <i>src-specials</i> to <i>yes</i>.</dd> 
<dt><b>-s, --short</b></dt> 
<dd>Display LaTeX's error messages in a compact form (one error per line).</dd> 
<dt><b>-I, --texpath</b><i> &lt;directory&gt;</i></dt> 
<dd>Add the specified directory to TeX's search path.</dd> 
<dt><b>--synctex</b></dt> 
<dd>Enable SyncTeX support in the LaTeX run.</dd> 
<dt><b>--unsafe</b></dt> 
<dd>Permit the document to invoke arbitrary external programs. This is potentially dangerous, only use this option for documents coming from a trusted source.</dd> 
<dt><b>-v, --verbose</b></dt> 
<dd>Increase the verbosity level. Levels between 0 and 4 exist, the default level is 1 for <b>rubber</b> and 0 for <b>rubber-pipe</b>. Beware, saying <i>-vvv</i> makes Rubber speak a lot.</dd> 
<dt><b>--version</b></dt> 
<dd>Print the version number and exit nicely.</dd> 
<dt><b>-W, --warn</b><i> &lt;type&gt;</i></dt> 
<dd>Report information of the given type if there was no error during compilation. The available types are: <b>boxes</b> (overfull and underfull boxes), <b>refs</b> (undefined or multiply defined references), <b>misc</b> (other warnings) and <b>all</b> to report all warnings.</dd>
</dl> <h2>MODULES</h2>
<p>Rubber's action is influenced by modules. Modules take care of the particular features of packages and external programs.</p> <h3>Packages</h3>
<p>For every package that a document uses, Rubber looks for a module of the same name to perform the tasks that this package my require apart from the compilation by LaTeX. Modules can be added to the ones provided by default to include new features (this is the point of the module system). The standard modules are the following:</p>
<dl> 
<dt><b>asymptote</b></dt> 
<dd>Process the .asy files generated by the LaTeX package, then triggers a recompilation.</dd> 
<dt><b>beamer</b></dt> 
<dd>This module handles Beamer's extra files the same way as other tables of contents.</dd> 
<dt><b>bibtex, biblatex</b></dt> 
<dd>Takes care of processing the document's bibliography with BibTeX when needed. This module is automatically loaded if the document contains the macro \bibliography (see also in <b>DIRECTIVES</b> for options).</dd> 
<dt><b>combine</b></dt> 
<dd>The combine package is used to gather several LaTeX documents into a single one, and this module handles the dependencies in this case.</dd> 
<dt><b>epsfig</b></dt> 
<dd>This modules handles graphics inclusion for the documents that use the old style \psfig macro. It is actually an interface for the graphics module, see this one for details.</dd> 
<dt><b>glossaries</b></dt> 
<dd>Run makeglossaries and recompiles when the .glo file changes.</dd> 
<dt><b>graphics, graphicx</b></dt> 
<dd>These modules identify the graphics included in the document and consider them as dependencies for compilation. They also use standard rules to build these files with external programs. See the info documentation for details.</dd> 
<dt><b>hyperref</b></dt> 
<dd>Handle the extra files that this package produces in some cases.</dd> 
<dt><b>index, makeidx, nomencl</b></dt> 
<dd>Process the document's indexes and nomenclatures with <b><a href="/docs/linux/man/1-makeindex/">makeindex</a></b>(1) when needed (see section <b>DIRECTIVES</b> for options).</dd> 
<dt><b>ltxtable</b></dt> 
<dd>Add dependencies for files inserted via the ltxtable LaTeX package.</dd> 
<dt><b>minitoc, minitoc-hyper</b></dt> 
<dd>On cleaning, remove additional files that produced to make partial tables of contents.</dd> 
<dt><b>moreverb, verbatim</b></dt> 
<dd>Adds the files included with \verbatiminput and similar macros to the list of dependencies.</dd> 
<dt><b>multibib</b></dt> 
<dd>Handles the extra bibliographies that this package creates, and removes the extra files on cleaning.</dd> 
<dt><b>xr</b></dt> 
<dd>Add additional .aux files used for external references to the list of dependencies, so recompiling is automatic when referenced document are changed.</dd>
</dl> <h3>Pre-processing</h3>
<p>The following modules are provided for using programs that generate a LaTeX source from a different file format:</p>
<dl> 
<dt><b>cweb</b></dt> 
<dd>This module's purpose is to run <b><a href="/docs/linux/man/1-cweave/">cweave</a></b>(1) if needed before the compiling process to produce the LaTeX source. This module is automatically loaded if the file specified on the command line has <b>.w</b> as its suffix.</dd> 
<dt><b>lhs2TeX</b></dt> 
<dd>This module uses the <b>lhs2TeX</b> preprocessor to generate the LaTeX source from a Literate Haskell program. It is automatically triggered if the input file's name ends with <b>.lhs</b>.</dd>
</dl> <h3>Post-processing</h3>
<p>The following modules are provided to support different kinds of post-processings. Note that the order matters when using these modules: if you want to use a processing chain like</p>
<p>foo.tex -&gt; foo.dvi -&gt; foo.ps -&gt; foo.pdf -&gt; foo.pdf.gz</p><p>you have to load the modules <b>dvips</b>, <b>ps2pdf</b> and <b>gz</b> in that order, for instance using the command line</p><p>rubber -p -o ps2pdf -z foo.tex</p>
<dl> 
<dt><b>bzip2</b></dt> 
<dd>Produce a version of the final file compressed with <b><a href="/docs/linux/man/1-bzip2/">bzip2</a></b>(1).</dd> 
<dt><b>dvipdfm</b></dt> 
<dd>Runs <b><a href="/docs/linux/man/1-dvipdfm/">dvipdfm</a></b>(1) at the end of compilation to produce a PDF document.</dd> 
<dt><b>dvips</b></dt> 
<dd>Runs <b><a href="/docs/linux/man/1-dvips/">dvips</a></b>(1) at the end of compilation to produce a PostScript document. This module is also loaded by the command line option <i>--ps</i>.</dd> 
<dt><b>expand</b></dt> 
<dd>Produce an expanded LaTeX source by replacing \input macros by included files, bibliography macros by the bibliography produced by <b><a href="/docs/linux/man/1-bibtex/">bibtex</a></b>(1), and local classes and packages by their source. If the main file is <i>foo.tex</i> then then expanded file will be named <i>foo-final.tex</i>. See the info documentation for details.</dd> 
<dt><b>gz</b></dt> 
<dd>Produce a version of the final file compressed with <b><a href="/docs/linux/man/1-gzip/">gzip</a></b>(1).</dd> 
<dt><b>ps2pdf</b></dt> 
<dd>Assuming that the compilation produces a PostScript document (for instance using module <b>dvips</b>), convert this document to PDF using <b><a href="/docs/linux/man/1-ps2pdf/">ps2pdf</a></b>(1).</dd>
</dl> <h3>Compiler choice</h3>
<p>The following modules are used to change the LaTeX compiler:</p>
<dl> 
<dt><b>aleph</b></dt> 
<dd>Use the Aleph compiler instead of TeX, i.e. compiles the document using <b><a href="/docs/linux/man/1-lamed/">lamed</a></b>(1) instead of <b>latex</b>.</dd> 
<dt><b>omega</b></dt> 
<dd>Use the Omega compiler instead of TeX, i.e. compiles the document using <b><a href="/docs/linux/man/1-lambda/">lambda</a></b>(1) instead of <b>latex</b>. If the module <b>dvips</b> is used too, it will use <b><a href="/docs/linux/man/1-odvips/">odvips</a></b>(1) to translate the DVI file. Note that this module is triggered automatically when the document uses the package <b>omega</b>.</dd> 
<dt><b>pdftex</b></dt> 
<dd>Instructs Rubber to use <b><a href="/docs/linux/man/1-pdflatex/">pdflatex</a></b>(1) instead of <b><a href="/docs/linux/man/1-latex/">latex</a></b>(1) to compile the document. By default, this produces a PDF file instead of a DVI, but when loading the module with the option <b>dvi</b> (for instance by saying <i>-m pdftex:dvi</i>) the document is compiled into DVI using <b>pdflatex</b>. This module is also loaded by the command line option <i>--pdf</i>.</dd> 
<dt><b>vtex</b></dt> 
<dd>Instructs Rubber to use the VTeX compiler. By default this uses <b>vlatex</b> as the compiler to produce PDF output. With the option <b>ps</b> (e.g. when saying &quot;rubber -m vtex:ps foo.tex&quot;) the compiler used is <b>vlatexp</b> and the result is a PostScript file.</dd> 
<dt><b>xelatex</b></dt> 
<dd>Instructs Rubber to use <b><a href="/docs/linux/man/1-xelatex/">xelatex</a></b>(1) instead of <b>latex.</b></dd>
</dl> <h2>DIRECTIVES</h2>
<p>The automatic behavior of Rubber is based on searching for macros in the LaTeX sources. When this is not enough, directives can be added in the comments of the sources. A directive is a line like</p>
<p>% rubber: cmd args</p><p>The line must begin with a &quot;%&quot;, then any sequence of &quot;%&quot; signs and spaces, then the text &quot;rubber:&quot; followed by spaces and a command name, possibly followed by spaces and arguments.</p><h3>General directives</h3>
<dl> 
<dt><b>alias</b><i> &lt;name1&gt; &lt;name2&gt;</i></dt> 
<dd>Pretend that the LaTeX macro <i>name1</i> is equivalent to <i>name2</i>. This can be useful when defining wrappers around supported macros.</dd> 
<dt><b>clean</b><i> &lt;file&gt;</i></dt> 
<dd>Indicates that the specified file should be removed when cleaning using <i>--clean</i>.</dd> 
<dt><b>depend</b><i> &lt;file&gt;</i></dt> 
<dd>Consider the specified file as a dependency, so that its modification time will be checked.</dd> 
<dt><b>make</b><i> &lt;file&gt;</i><b> [</b><i>&lt;options&gt;</i><b>]</b></dt> 
<dd>Declare that the specified file has to be generated. Options can specify the way it should be produced, the available options are <b>from</b><i> &lt;file&gt;</i> to specify the source and <b>with</b><i> &lt;rule&gt;</i> to specify the conversion rule. For instance, saying &quot;make foo.pdf from foo.eps&quot; indicates that <i>foo.pdf</i> should be produced from <i>foo.eps</i>, with any conversion rule that can do it. See the info documentation for details on file conversion.</dd> 
<dt><b>module</b><i> &lt;module&gt;</i><b> [</b><i>&lt;options&gt;</i><b>]</b></dt> 
<dd>Loads the specified module, possibly with options. This is equivalent to the command-line option <i>--module</i>.</dd> 
<dt><b>onchange</b><i> &lt;file&gt; &lt;command&gt;</i></dt> 
<dd>Execute the specified shell command after compiling if the contents of the specified file have changed. The file name ends at the first space.</dd> 
<dt><b>path</b><i> &lt;directory&gt;</i></dt> 
<dd>Adds the specified directory to the search path for TeX (and Rubber). The name of the directory is everything that follows the spaces after &quot;path&quot;.</dd> 
<dt><b>produce</b><i> &lt;file&gt;</i></dt> 
<dd>Declares that the LaTeX run will create or update the specified file(s).</dd> 
<dt><b>read</b><i> &lt;file&gt;</i></dt> 
<dd>Read the specified file of directives. The file must contain one directive per line. Empty lines and lines that begin with &quot;%&quot; are ignored.</dd> 
<dt><b>rules</b><i> &lt;file&gt;</i></dt> 
<dd>Read extra conversion rules from the specified file. The format of this file is the same as that of <i>rules.ini</i>, see the info documentation for details.</dd> 
<dt><b>set</b><i> &lt;name&gt; &lt;value&gt;</i></dt> 
<dd>Set the value of a variable as a string. For details on the existing variables and their meaning, see the info documentation.</dd> 
<dt><b>setlist</b><i> &lt;name&gt; &lt;values&gt;</i></dt> 
<dd>Set the value of a variable as a (space-separated) list of strings. For details on the existing variables and their meaning, see the info documentation.</dd> 
<dt><b>shell_escape</b></dt> 
<dd>Mark the document as requiring external programs (shell-escape or write18). Rubber does not actually enable this unless called with the option --unsafe.</dd> 
<dt><b>synctex</b></dt> 
<dd>Enable SyncTeX support in the LaTeX run.</dd> 
<dt><b>watch</b><i> &lt;file&gt;</i></dt> 
<dd>Watch the specified file for changes. If the contents of this file has changed after a compilation, then another compilation is triggered. This is useful in the case of tables of contents, for instance.</dd>
</dl> <h3>Module-specific directives</h3>
<p>If a command has the form <i>foo.bar</i>, it is considered a command <i>bar</i> for the module <i>foo</i>. If this module is not registered when the directive is found, then the command is silently ignored. For the standard modules, the directives are the following:</p>
<dl> 
<dt><b>biblatex.path</b><i> &lt;directory&gt;</i></dt> 
<dd>Adds the specified directory to the search path for BibTeX databases (.bib files).</dd> 
<dt><b>bibtex.crossrefs</b><i> &lt;number&gt;</i></dt> 
<dd>Set the minimum number of <i>crossref</i> required for automatic inclusion of the referenced entry in the citation list. This sets the option <i>-min-crossrefs</i> when calling <b><a href="/docs/linux/man/1-bibtex/">bibtex</a></b>(1).</dd> 
<dt><b>bibtex.path</b><i> &lt;directory&gt;</i></dt> 
<dd>Adds the specified directory to the search path for BibTeX databases (.bib files).</dd> 
<dt><b>bibtex.stylepath</b><i> &lt;directory&gt;</i></dt> 
<dd>Adds the specified directory to the search path for BibTeX styles (.bst files).</dd> 
<dt><b>bibtex.tool</b><i> &lt;command&gt;</i></dt> 
<dd>Use a different bibliography tool instead of BibTeX.</dd> 
<dt><b>dvipdfm.options</b><i> &lt;options&gt;</i></dt> 
<dd>Pass the specified command-line switches to <b>dvipdfm</b>.</dd> 
<dt><b>dvips.options</b><i> &lt;options&gt;</i></dt> 
<dd>Pass the specified command-line switches to <b>dvips</b>.</dd> 
<dt><b>index.tool</b><i> (index) &lt;name&gt;</i></dt> 
<dd>Specifies which tool is to be used to process the index. The currently supported tools are <b><a href="/docs/linux/man/1-makeindex/">makeindex</a></b>(1) (the default choice) and <b>xindy</b>(1). The argument <i>index</i> is optional, it may be used to specify the list of indexes the command applies to. When present, it must be enclosed in parentheses; the list is comma-separated. When the argument is not present, the command applies to all indices.</dd> 
<dt><b>index.language</b><i> (index) &lt;language&gt;</i></dt> 
<dd>Selects the language used for sorting the index. This only applies when using <b>xindy</b>(1) as the indexing tool. The optional argument has the same semantics as above.</dd> 
<dt><b>index.modules</b><i> (index) &lt;module&gt;...</i></dt> 
<dd>Specify which modules to use when processing an index with <b>xindy</b>(1). The optional argument has the same semantics as above.</dd> 
<dt><b>index.order</b><i> (index) &lt;options&gt;</i></dt> 
<dd>Modifies the sorting options for the indexes. The arguments are words (separated by spaces) among <i>standard</i>, <i>german</i> and <i>letter</i>. This only applies when using <b><a href="/docs/linux/man/1-makeindex/">makeindex</a></b>(1). The optional argument has the same semantics as above.</dd> 
<dt><b>index.path</b><i> (index) &lt;directory&gt;</i></dt> 
<dd>Adds the specified directory to the search path for index styles (.ist files). The optional argument has the same semantics as above.</dd> 
<dt><b>index.style</b><i> (index) &lt;style&gt;</i></dt> 
<dd>Specifies the index style to be used. The optional argument has the same semantics as above.</dd> 
<dt><b>makeidx.language, .modules, .order, .path, .style, .tool</b></dt> 
<dd>These directives are the same as for the <b>index</b> module, except that they don't accept the optional argument.</dd> 
<dt><b>multibib.crossrefs, .path, .stylepath, .tool</b></dt> 
<dd>These directives are the same as for the <b>bibtex</b> module but they apply to bibliographies managed by the <b>multibib</b> package. They take an optional first argument, with the same convention as for the directives of the <b>index</b> module, which may be used to specify the list of bibliographies the command applies to.</dd>
</dl> <h2>BUGS</h2>
<p>There are surely a some...</p>
<p>This page documents Rubber version 1.6.7. The program and this man-page are maintained by Florian Schmaus &lt;flo@geekplace.eu&gt;. The homepage for Rubber can be found at https://gitlab.com/latex-rubber/rubber.</p> <h2>SEE ALSO</h2>
<p>The full documentation for <b>rubber</b> is maintained as a Texinfo manual. If the <b>info</b> and <b>rubber</b> programs are properly installed at your site, the command</p>
<dl> 
 
<dd><b>info rubber</b></dd>
</dl>
<p>should give you access to the complete manual.</p>
