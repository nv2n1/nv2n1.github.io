---
title: "LaTeX::Driver(3)"
name: "latex-driver"
section: "3"
letter: "l"
url: "/docs/linux/man/3-latex-driver/"
description: "LaTeX::Driver – Latex driver"
---

<p>LaTeX::Driver – Latex driver</p> <h2>VERSION</h2>
<p>1.3.1</p> <h2>SYNOPSIS</h2>
<pre><code>    use LaTeX::Driver;
    $drv = LaTeX::Driver-&gt;new( source  =&gt; \$doc_text,
                               output  =&gt; $filename,
                               format  =&gt; 'pdf',
                               %other_params );
    $ok    = $drv-&gt;run;
    $stats = $drv-&gt;stats;</code></pre><h2>DESCRIPTION</h2>
<p>The LaTeX::Driver module encapsulates the details of invoking the Latex programs to format a LaTeX document. Formatting with LaTeX is complicated; there are potentially many programs to run and the output of those programs must be monitored to determine whether further processing is required.</p>
<p>This module runs the required commands in the directory specified, either explicitly with the &quot;dirname&quot; option or implicitly by the directory part of &quot;basename&quot;, or in the current directory. As a result of the processing up to a dozen or more intermediate files are created. These will be removed upon object destruction, given the &quot;cleanup&quot; argument to &quot;new&quot;.</p> <h2>SOURCE</h2>
<p>Source code can be found at &lt;https://github.com/fordmason/LaTeX-Driver&gt;</p>
<p>Feel free to fork and add your stuff!</p> <h2>SUBROUTINES/METHODS</h2>
<dl> 
<dt>new(%params)</dt> 
<dd>This is the constructor method. It creates a driver object on which the &quot;run&quot; method is used to format the document specified. The main arguments are &quot;source&quot; and &quot;output&quot;; the &quot;source&quot; argument is required to specify the input document; &quot;output&quot; is only mandatory if &quot;source&quot; is a scalar reference. <p>The full list of arguments is as follows:</p> </dd>
</dl> <dl> 
<dt>&quot;source&quot;</dt> 
<dd>This parameter is mandatory; it can either specify the name of the document to be formatted or be a reference to a scalar containing the document source.</dd> 
<dt>&quot;output&quot;</dt> 
<dd>specifies the output for the formatted document; this may either be a file name or be a scalar reference. In the latter case the contents of the formatted document file is copied into the scalar variable referenced.</dd> 
<dt>&quot;format&quot;</dt> 
<dd>the format of output required: one of &quot;dvi&quot; (TeX Device Independent format), &quot;ps&quot; (PostScript) or &quot;pdf&quot; (Adobe Portable Document Format). The follow special values are also accepted: &quot;pdf(ps)&quot; (generates PDF via PostScript, using &quot;dvips&quot; and &quot;ps2pdf&quot;), &quot;pdf(dvi)&quot; (generates PDF via dvi, using &quot;dvipdfm&quot;). If not specified then the format is determined from the name of the output document if specified, or defaults to PDF. <p>The following list of formats is supported</p> </dd>
</dl> <ul> <li>dvi</li> <li>ps</li> <li>postscript</li> <li>pdf</li> <li>pdf(pdflatex)</li> <li>pdf(xelatex)</li> <li>pdf(lualatex)</li> <li>pdf(dvi)</li> <li>pdf(ps)</li> <li>ps(pdf)</li> <li>ps(pdflatex)</li> <li>ps(xelatex)</li> <li>ps(lualatex)</li>
</ul> 
<dl> 
<dt>&quot;tmpdir&quot;</dt> 
<dd>Specifies whether the formatting should be done in a temporary directory in which case the source document is copied into the directory before formatting. This option can either take the value 1, in which case a temporary directory is automatically generated, or it is taken as the name of a subdirectory of the system temporary directory. A temporary directory is always created if the source document is specified as a scalar reference.</dd> 
<dt>&quot;paths&quot;</dt> 
<dd>Specifies a mapping of program names to full pathname as a hash reference. These paths override the paths determined at installation time.</dd> 
<dt>&quot;maxruns&quot;</dt> 
<dd>The maximum number of runs of the formatter program (defaults to 10).</dd> 
<dt>&quot;extraruns&quot;</dt> 
<dd>The number of additional runs of the formatter program after the document has stabilized.</dd> 
<dt>&quot;timeout&quot;</dt> 
<dd>Specifies a timeout in seconds within which any commands spawned should finish.</dd> 
<dt>&quot;cleanup&quot;</dt> 
<dd>Specifies whether temporary files and directories should be automatically removed when the object destructor is called. Accepted values are &quot;none&quot; (do no cleanup), &quot;logfiles&quot; (remove log files) and &quot;tempfiles&quot; (remove log and temporary files). By default the destructor will remove the entire contents of any automatically generated temporary directory, but will leave all other files intact.</dd> 
<dt>&quot;indexstyle&quot;</dt> 
<dd>The name of a &quot;makeindex&quot; index style file that should be passed to &quot;makeindex&quot;.</dd> 
<dt>&quot;indexoptions&quot;</dt> 
<dd>Specifies additional options that should be passed to &quot;makeindex&quot;. Useful options are: &quot;-c&quot; to compress intermediate blanks in index keys, &quot;-l&quot; to specify letter ordering rather than word ordering, &quot;-r&quot; to disable implicit range formation. Refer to <b><a href="/docs/linux/man/1-makeindex/">makeindex</a></b>(1) for full details.</dd> 
<dt>&quot;texinputs&quot;</dt> 
<dd>Specifies one or more directories to be searched for LaTeX files.</dd> 
<dt>&quot;DEBUG&quot;</dt> 
<dd>Enables debug statements if set to a non-zero value.</dd> 
<dt>&quot;DEBUGPREFIX&quot;</dt> 
<dd>Sets the debug prefix, which is prepended to debug output if debug statements. By default there is no prefix.</dd>
</dl> <p>The constructor performs sanity checking on the options and will die if the following conditions are detected:</p>
<ul> <li>no source is specified</li> <li>an invalid format is specified</li>
</ul> <p>The constructor method returns a driver object.</p> <dl> 
<dt>run()</dt> 
<dd>Format the document.</dd> 
<dt>&quot;stderr&quot;</dt> 
<dd>Holds the error output from subcommands, if the &quot;-capture_stderr&quot; option was passed to new().</dd> 
<dt>stats()</dt> 
<dd>Returns a reference to a hash containing stats about the processing that was performed, containing the following items:</dd>
</dl> <dl> 
<dt>&quot;pages&quot;</dt> 
<dd>number of pages in the formatted document</dd> 
<dt>&quot;bytes&quot;</dt> 
<dd>number of bytes in the formatted document</dd> 
<dt>&quot;runs&quot;</dt> 
<dd>hash of the number of times each of the programs was run</dd>
</dl> <p>Note: the return value will probably become an object in a future version of the module.</p> <dl> 
<dt>&quot;program_path($program_name, $opt_value)&quot;</dt> 
<dd>Get or set the path to the named program. Can be used as a class method to set the default path or as an object method to set the path for that instance of the driver object.</dd>
</dl>
<p>There are a number of other methods that are used internally by the driver. Calling these methods directly may lead to unpredictable results.</p>
<dl> 
<dt>&quot;run_latex&quot;</dt> 
<dd>Runs the formatter (&quot;latex&quot; or &quot;pdflatex&quot;).</dd> 
<dt>&quot;need_to_run_latex&quot;</dt> 
<dd>Determines whether the formatter needs to be run.</dd> 
<dt>&quot;reset_latex_required&quot;</dt> 
<dd>Reset the flags that indicate whether latex needs to be re-run (invoked prior to each iteration of running any necessary commands).</dd> 
<dt>&quot;run_bibtex&quot;</dt> 
<dd>Runs bibtex to generate the bibliography.</dd> 
<dt>&quot;need_to_run_bibtex&quot;</dt> 
<dd>Determines whether bibtex needs to be run.</dd> 
<dt>&quot;run_makeindex&quot;</dt> 
<dd>Runs makeindex to generate the index.</dd> 
<dt>&quot;need_to_run_makeindex&quot;</dt> 
<dd>Determines whether makeindex needs to be run.</dd> 
<dt>&quot;run_dvips&quot;</dt> 
<dd>Runs dvips to generate postscript output from an intermediate &quot;.dvi&quot; file.</dd> 
<dt>&quot;run_ps2pdf&quot;</dt> 
<dd>Runs ps2pdf to generate PDF output from an intermediate PostScript file.</dd> 
<dt>&quot;run_pdf2ps&quot;</dt> 
<dd>Runs pdf2ps to generate PostScript output from an intermediate PDF file.</dd> 
<dt>&quot;run_command&quot;</dt> 
<dd>Run a command in a controlled environment, allowing for operating system differences.</dd> 
<dt>&quot;copy_to_output&quot;</dt> 
<dd>Copy the output to its final destination.</dd> 
<dt>&quot;throw&quot;</dt> 
<dd>Throw an exception.</dd> 
<dt>&quot;debug&quot;</dt> 
<dd>Print a debug message - the caller should test $DEBUG to determine whether to invoke this function.</dd>
</dl> <h2>DIAGNOSTICS</h2>
<p>The following errors may be detected by the constructor method.</p>
<dl> 
<dt>not available on XXX</dt> 
<dd>The module is not supported on MacOS, OS/2 or VMS (or on a host of other operating systems but these are the only ones that are explicitly tested for).</dd> 
<dt>no source specified</dt> 
<dd>The &quot;source&quot; parameter should be specified as the name of a LaTeX source file or it should be a reference to a scalar variable holding the LaTeX source document.</dd> 
<dt>source is an invalid reference</dt> 
<dd>&quot;source&quot; is a reference, but not a reference to a scalar variable</dd> 
<dt>source file XXX.tex does not exist</dt> 
<dd>The source file specified does not exist</dd> 
<dt>output directory DIR does not exist</dt> 
<dd>An &quot;output&quot; parameter was specified as a scalar value, which was taken as the name of the output file, but the directory part of the path does not exist.</dd> 
<dt>invalid output format XXX</dt> 
<dd>An output format was specified, either explicitly or implicitly as the extension of the output file, but the output format specified is not supported.</dd> 
<dt>cannot create temporary directory</dt> 
<dd>The module could not create the temporary directory, which is used if the source is not specified as a filename, and the output is not to be left in the same directory as the source, or if a temporary directory name is specified explicitly.</dd> 
<dt>cannot create temporary latex file</dt> 
<dd>The module has determined that it needs to create a temporary file containing the source document but it cannot.</dd> 
<dt>cannot copy XXX.ext to temporary directory</dt> 
<dd>The module was trying to copy the specified source file to the temporary directory but couldn't. Perhaps you specified the temporary directory name explicitly but the directory does not exist or is not writeable.</dd>
</dl>
<p>The following errors may be detected when the driver's run() method is called:</p>
<dl> 
<dt>file XXX.tex does not exist</dt> 
<dd>The source file does not exist; it may have been removed between the time the constructor was called and the time that the driver was run.</dd> 
<dt>PROGRAM exited with errors: ERRORS</dt> 
<dd>The named program (&quot;latex&quot; or &quot;pdflatex&quot;) exited with the errors listed. You may have errors in your source file.</dd> 
<dt>bibtex FILE failed (EXITCODE)</dt> 
<dd>The &quot;bibtex&quot; program exited with errors. These are not fully parsed yet.</dd> 
<dt>failed to open BASEPATH.cit</dt> 
<dd>The driver generates its own temporary file listing the citations for a document, so that it can determine whether the citations have changed. This error indicates that it was unable to create the file.</dd> 
<dt>makeindex FILE failed (EXITCODE)</dt> 
<dd>The &quot;makeindex&quot; program exited with errors. These are not fully parsed yet.</dd> 
<dt>dvips FILE failed (EXITCODE)</dt> 
<dd>The &quot;dvips&quot; program exited with errors. These are not fully parsed yet.</dd> 
<dt>ps2pdf FILE failed (EXITCODE)</dt> 
<dd>The &quot;ps2pdf&quot; program exited with errors. These are not fully parsed yet.</dd> 
<dt>PROGNAME cannot be found, please specify its location</dt> 
<dd>The pathname for the specified program was not found in the modules configuration. The program may not have been found and the pathname not been explicitly specified when the module was installed.</dd> 
<dt>failed to copy FILE to OUTPUT</dt> 
<dd>The driver failed to copy the formatted file to the specified output location.</dd>
</dl> <h2>CONFIGURATION AND ENVIRONMENT</h2>
<p>When the using application configures Log::Any, this module will use it to log &quot;debug&quot; and &quot;trace&quot; level messages to the &quot;LaTeX::Driver&quot; category. Please note that the $DEBUG variable does not need to be set to enable this type of logging. When this type of logging is enabled, the value of $DEBUG is ignored.</p> <h2>DEPENDENCIES</h2>
<p>&quot;LaTeX::Driver&quot; depends on latex and friends being installed.</p> <h2>INCOMPATIBILITIES</h2>
<p>None known.</p> <h2>BUGS AND LIMITATIONS</h2>
<p>If you have any comments about this software I would be very grateful to hear them; please file your comments as issues at &lt;https://github.com/Template-Toolkit-Latex/LaTeX-Driver/issues&gt;.</p>
<p>Among the things I am aware of are:</p>
<dl> 
<dt>•</dt> 
<dd>I haven't worked out how I am going to deal with tex-related environment variables.</dd>
</dl> <h2>FUTURE DIRECTIONS</h2>
<ul> <li>Look at how path variables could be specified to the filter (&quot;TEXINPUTS&quot;, &quot;TEXINPUTS_latex&quot;, &quot;TEXINPUTS_pdflatex&quot;, &quot;BIBINPUTS&quot;, etc), and how these should interact with the system paths.</li> <li>Investigate pre- and post-processors and other auxiliary programs.</li>
</ul> <h2>BACKGROUND</h2>
<p>This module has its origins in the original &quot;latex&quot; filter that was part of Template Toolkit prior to version 2.16. That code was fairly simplistic; it created a temporary directory, copied the source text to a file in that directory, and ran either &quot;latex&quot; or &quot;pdflatex&quot; on the file once; if postscript output was requested then it would run &quot;dvips&quot; after running &quot;latex&quot;. This did not cope with documents that contained forward references, a table of contents, lists of figures or tables, bibliographies, or indexes.</p>
<p>The current module does not create a temporary directory for formatting the document; it is given the name and location of an existing LaTeX document and runs the latex programs in the directory specified (the Template Toolkit plugin will be modified to set up a temporary directory, copy the source text in, then run this module, extract the output and remove the temporary directory).</p> <h2>INTERNALS</h2>
<p>This section is aimed at a technical audience. It documents the internal methods and subroutines as a reference for the module's developers, maintainers and anyone interesting in understanding how it works. You don't need to know anything about them to use the module and can safely skip this section.</p> <h3>Formatting with LaTeX or PDFLaTeX</h3>
<p>LaTeX documents can be formatted with &quot;latex&quot; or &quot;pdflatex&quot;; the former generates a &quot;.dvi&quot; file (device independent - TeX's native output format), which can be converted to PostScript or PDF; the latter program generates PDF directly.</p>
<p>finds inputs in &quot;TEXINPUTS&quot;, &quot;TEXINPUTS_latex&quot;, &quot;TEXINPUTS_pdflatex&quot;, etc</p> <h3>Generating indexes</h3>
<p>The standard program for generating indexes is &quot;makeindex&quot;, is a general purpose hierarchical index generator. &quot;makeindex&quot; accepts one or more input files (&quot;.idx&quot;), sorts the entries, and produces an output (&quot;.ind&quot;) file which can be formatted.</p>
<p>The style of the generated index is specified by a style file (&quot;.ist&quot;), which is found in the path specified by the &quot;INDEXSTYLE&quot; environment variable.</p>
<p>An alternative to &quot;makeindex&quot; is &quot;xindy&quot;, but that program is not widespread yet.</p> <h3>Generating bibliographies with BiBTeX</h3>
<p>BiBTeX generates a bibliography for a LaTeX document. It reads the top-level auxiliary file (&quot;.aux&quot;) output during the running of latex and creates a bibliography file (&quot;.bbl&quot;) that will be incorporated into the document on subsequent runs of latex. It looks up the entries specified by \cite and \nocite commands in the bibliographic database files (.bib) specified by the \bibliography commands. The entries are formatted according to instructions in a bibliography style file (&quot;.bst&quot;), specified by the \bibliographystyle command.</p>
<p>Bibliography style files are searched for in the path specified by the &quot;BSTINPUTS&quot; environment variable; for bibliography files it uses the &quot;BIBINPUTS&quot; environment variable. System defaults are used if these environment variables are not set.</p> <h3>Running Dvips</h3>
<p>The &quot;dvips&quot; program takes a DVI file produced by TeX and converts it to PostScript.</p> <h3>Running ps2pdf</h3>
<p>The &quot;ps2pdf&quot; program invokes Ghostscript to converts a PostScript file to PDF.</p> <h3>Running on Windows</h3>
<p>Commands are executed with &quot;cmd.exe&quot;. The syntax is:</p>

<pre>   cmd /c &quot;cd $dir &amp;&amp; $program $args&quot;
</pre>
<p>This changes to the specified directory and executes the program there, without affecting the working directory of the the Perl process.</p>
<p>Need more information on how to set environment variables for the invoked programs.</p> <h3>Miscellaneous Information</h3>
<p>This is a placeholder for information not yet incorporated into the rest of the document.</p>
<p>May want to mention the kpathsea library, the &quot;kpsewhich&quot; program, the web2c TeX distribution, TeX live, tetex, TeX on Windows, etc.</p> <h2>AUTHOR</h2>
<pre>   Erik Huelsmann  &lt;erik@efficito.com&gt;  (current maintainer)
</pre> <h2>LICENSE AND COPYRIGHT</h2>
<pre>   Copyright (C) 2020  Erik Huelsmann.
   Copyright (C) 2014  Chris Travers.
   Copyright (C) 2009-2013 Ford &amp; Mason Ltd.
   Copyright (C) 2006-2007 Andrew Ford.
   Portions Copyright (C) 1996-2006 Andy Wardley.
</pre>
<p>This module is free software; you can redistribute it and/or modify it under the same terms as Perl itself.</p> <h2>SEE ALSO</h2>
<p>Template::Plugin::Latex, <b><a href="/docs/linux/man/1-latex/">latex</a></b>(1), <b><a href="/docs/linux/man/1-makeindex/">makeindex</a></b>(1), <b><a href="/docs/linux/man/1-bibtex/">bibtex</a></b>(1), <b><a href="/docs/linux/man/1-dvips/">dvips</a></b>(1), The dvips manual</p>
<p>There are a number of books and other documents that cover LaTeX:</p>
<ul> <li>The LaTeX Companion</li> <li>Web2c manual</li>
</ul>
