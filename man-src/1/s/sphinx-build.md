---

title: "sphinx-build(1)"
name: "sphinx-build"
section: "1"
letter: "s"
url: "/docs/linux/man/1-sphinx-build/"
description: "sphinx-build – Sphinx documentation generator tool"
---

<p>sphinx-build – Sphinx documentation generator tool</p> <h2>SYNOPSIS</h2>
<pre><code>sphinx-build [options] &lt;sourcedir&gt; &lt;outputdir&gt; [filenames ...]</code></pre><h2>DESCRIPTION</h2>
<p><b>sphinx-build</b> generates documentation from the files in <b>&lt;sourcedir&gt;</b> and places it in the <b>&lt;outputdir&gt;</b>.</p>
<p><b>sphinx-build</b> looks for <b>&lt;sourcedir&gt;/conf.py</b> for the configuration settings. <b><a href="/docs/linux/man/1-sphinx-quickstart/">sphinx-quickstart</a>(1)</b> may be used to generate template files, including <b>conf.py</b>.</p>
<p><b>sphinx-build</b> can create documentation in different formats. A format is selected by specifying the builder name on the command line; it defaults to HTML. Builders can also perform other tasks related to documentation processing. For a list of available builders, refer to Builders.</p>
<p>By default, everything that is outdated is built. Output only for selected files can be built by specifying individual filenames.</p> <h2>OPTIONS</h2> <dl> 
<dt><b>-M buildername</b></dt> 
<dd>Select a builder, using the <i>make-mode</i>. See Builders for a list of all of Sphinx's built-in builders. Extensions can add their own builders. <p><b>Important:</b></p> </dd>
</dl> <p>Sphinx only recognizes the <b>-M</b> option if it is used first, along with the source and output directories, before any other options are passed. For example:</p> 
<pre>sphinx-build -M html ./source ./build --fail-on-warning
</pre>
<p>The <i>make-mode</i> provides the same build functionality as a default Makefile or Make.bat, and provides the following additional build pipelines:</p> <dl> 
<dt><b><i>latexpdf</i></b></dt> 
<dd>Build LaTeX files and run them through <b>pdflatex</b>, or as per <b>latex_engine</b> setting. If <b>language</b> is set to <b>'ja'</b>, will use automatically the <b>platex/dvipdfmx</b> latex to PDF pipeline.</dd> 
<dt><b><i>info</i></b></dt> 
<dd>Build Texinfo files and run them through <b>makeinfo</b>.</dd> 
<dt><b><i>help</i></b></dt> 
<dd>Output a list of valid builder targets, and exit.</dd>
</dl>
<p><b>Note:</b></p> <p>The default output directory locations when using <i>make-mode</i> differ from the defaults when using <b>-b</b>.</p>
<ul> <li>doctrees are saved to <b>&lt;outputdir&gt;/doctrees</b></li> <li>output files are saved to <b>&lt;outputdir&gt;/&lt;builder name&gt;</b></li>
</ul>
<p>Added in version 1.2.1.</p>
<dl> 
<dt><b>-b buildername, --builder buildername</b></dt> 
<dd>Selects a builder. <p>See Builders for a list of all of Sphinx's built-in builders. Extensions can add their own builders.</p> <p>Changed in version 7.3: Add <b>--builder</b> long option.</p>  </dd>
</dl><dl> 
<dt><b>-a, --write-all</b></dt> 
<dd>If given, always write all output files. The default is to only write output files for new and changed source files. (This may not apply to all builders.) <p><b>Note:</b></p> </dd>
</dl> <p>This option does not re-read source files. To read and re-process every file, use <b>--fresh-env</b> instead.</p><p>Changed in version 7.3: Add <b>--write-all</b> long option.</p>
<dl> 
<dt><b>-E, --fresh-env</b></dt> 
<dd>Don't use a saved environment (the structure caching all cross-references), but rebuild it completely. The default is to only read and parse source files that are new or have changed since the last run. <p>Changed in version 7.3: Add <b>--fresh-env</b> long option.</p>  </dd>
</dl><dl> 
<dt><b>-t tag, --tag tag</b></dt> 
<dd>Define the tag <i>tag</i>. This is relevant for <b>only</b> directives that include their content only if certain tags are set. See including content based on tags for further detail. <p>Added in version 0.6.</p>  <p>Changed in version 7.3: Add <b>--tag</b> long option.</p>  </dd>
</dl><dl> 
<dt><b>-d path, --doctree-dir path</b></dt> 
<dd>Since Sphinx has to read and parse all source files before it can write an output file, the parsed source files are cached as &quot;doctree pickles&quot;. Normally, these files are put in a directory called <b>.doctrees</b> under the build directory; with this option you can select a different cache directory (the doctrees can be shared between all builders). <p>Changed in version 7.3: Add <b>--doctree-dir</b> long option.</p>  </dd>
</dl><dl> 
<dt><b>-j N, --jobs N</b></dt> 
<dd>Distribute the build over <i>N</i> processes in parallel, to make building on multiprocessor machines more effective. This feature only works on systems supporting &quot;fork&quot;. Windows is not supported. Note that not all parts and not all builders of Sphinx can be parallelized. If <b>auto</b> argument is given, Sphinx uses the number of CPUs as <i>N</i>. Defaults to 1. <p>Added in version 1.2: This option should be considered <i>experimental</i>.</p>  <p>Changed in version 1.7: Support <b>auto</b> argument.</p>  <p>Changed in version 6.2: Add <b>--jobs</b> long option.</p>  </dd>
</dl><dl> 
<dt><b>-c path, --conf-dir path</b></dt> 
<dd>Don't look for the <b>conf.py</b> in the source directory, but use the given configuration directory instead. Note that various other files and paths given by configuration values are expected to be relative to the configuration directory, so they will have to be present at this location too. <p>Added in version 0.3.</p>  <p>Changed in version 7.3: Add <b>--conf-dir</b> long option.</p>  </dd>
</dl><dl> 
<dt><b>-C, --isolated</b></dt> 
<dd>Don't look for a configuration file; only take options via the <b>--define</b> option. <p>Added in version 0.5.</p>  <p>Changed in version 7.3: Add <b>--isolated</b> long option.</p>  </dd>
</dl><dl> 
<dt><b>-D setting=value, --define setting=value</b></dt> 
<dd>Override a configuration value set in the <b>conf.py</b> file. The value must be a number, string, list or dictionary value. <p>For lists, you can separate elements with a comma like this: <b>-D</b> <b>html_theme_path=path1,path2</b>.</p> <p>For dictionary values, supply the setting name and key like this: <b>-D latex_elements.docclass=scrartcl</b>.</p> <p>For boolean values, use <b>0</b> or <b>1</b> as the value.</p> <p>Changed in version 0.6: The value can now be a dictionary value.</p>  <p>Changed in version 1.3: The value can now also be a list value.</p>  <p>Changed in version 7.3: Add <b>--define</b> long option.</p>  </dd>
</dl><dl> 
<dt><b>-A name=value, --html-define name=value</b></dt> 
<dd>Make the <i>name</i> assigned to <i>value</i> in the HTML templates. <p>Added in version 0.5.</p>  <p>Changed in version 7.3: Add <b>--html-define</b> long option.</p>  </dd>
</dl><dl> 
<dt><b>-n, --nitpicky</b></dt> 
<dd>Run in nitpicky mode. Currently, this generates warnings for all missing references. See the config value <b>nitpick_ignore</b> for a way to exclude some references as &quot;known missing&quot;. <p>Changed in version 7.3: Add <b>--nitpicky</b> long option.</p>  </dd>
</dl><dl> 
<dt><b>-N, --no-color</b></dt> 
<dd>Do not emit colored output. <p>Changed in version 1.6: Add <b>--no-color</b> long option.</p>  </dd>
</dl><dl> 
<dt><b>--color</b></dt> 
<dd>Emit colored output. Auto-detected by default. <p>Added in version 1.6.</p>  </dd>
</dl><dl> 
<dt><b>-v, --verbose</b></dt> 
<dd>Increase verbosity (log-level). This option can be given up to three times to get more debug logging output. It implies <b>-T</b>. <p>Added in version 1.2.</p>  <p>Changed in version 7.3: Add <b>--verbose</b> long option.</p>  </dd>
</dl><dl> 
<dt><b>-q, --quiet</b></dt> 
<dd>Do not output anything on standard output, only write warnings and errors to standard error. <p>Changed in version 7.3: Add <b>--quiet</b> long option.</p>  </dd>
</dl><dl> 
<dt><b>-Q, --silent</b></dt> 
<dd>Do not output anything on standard output, also suppress warnings. Only errors are written to standard error. <p>Changed in version 7.3: Add <b>--silent</b> long option.</p>  </dd>
</dl><dl> 
<dt><b>-w file, --warning-file file</b></dt> 
<dd>Write warnings (and errors) to the given file, in addition to standard error. <p>Changed in version 7.3: ANSI control sequences are stripped when writing to <i>file</i>.</p>  <p>Changed in version 7.3: Add <b>--warning-file</b> long option.</p>  </dd>
</dl><dl> 
<dt><b>-W, --fail-on-warning</b></dt> 
<dd>Turn warnings into errors. This means that <b>sphinx-build</b> exits with exit status 1 if any warnings are generated during the build. <p>Changed in version 7.3: Add <b>--fail-on-warning</b> long option.</p>  <p>Changed in version 8.1: <b>sphinx-build</b> no longer exits on the first warning, but instead runs the entire build and exits with exit status 1 if any warnings were generated. This behaviour was previously enabled with <b>--keep-going</b>.</p>  </dd>
</dl><dl> 
<dt><b>--keep-going</b></dt> 
<dd>From Sphinx 8.1, <b>--keep-going</b> is always enabled. Previously, it was only applicable whilst using <b>--fail-on-warning</b>, which by default exited <b>sphinx-build</b> on the first warning. Using <b>--keep-going</b> runs <b>sphinx-build</b> to completion and exits with exit status 1 if errors are encountered. <p>Added in version 1.8.</p>  <p>Changed in version 8.1: <b>sphinx-build</b> no longer exits on the first warning, meaning that in effect <b>--keep-going</b> is always enabled. The option is retained for compatibility, but may be removed at some later date.</p>  </dd>
</dl><dl> 
<dt><b>-T, --show-traceback</b></dt> 
<dd>Display the full traceback when an unhandled exception occurs. Otherwise, only a summary is displayed and the traceback information is saved to a file for further analysis. <p>Added in version 1.2.</p>  <p>Changed in version 7.3: Add <b>--show-traceback</b> long option.</p>  </dd>
</dl><dl> 
<dt><b>-P, --pdb</b></dt> 
<dd>(Useful for debugging only.) Run the Python debugger, <b>pdb</b> &lt;/usr/share/doc/python3-doc/html/library/pdb.html#module-pdb&gt;, if an unhandled exception occurs while building. <p>Changed in version 7.3: Add <b>--pdb</b> long option.</p>  </dd>
</dl><dl> 
<dt><b>--exception-on-warning</b></dt> 
<dd>Raise an exception when a warning is emitted during the build. This can be useful in combination with <b>--pdb</b> to debug warnings. <p>Added in version 8.1.</p>  </dd>
</dl><dl> 
<dt><b>-h, --help, --version</b></dt> 
<dd>Display usage summary or Sphinx version. <p>Added in version 1.2.</p>  </dd>
</dl><p>You can also give one or more filenames on the command line after the source and build directories. Sphinx will then try to build only these output files (and their dependencies).</p> <h2>ENVIRONMENT VARIABLES</h2>
<p>The <b>sphinx-build</b> refers following environment variables:</p> <dl> 
<dt><b>MAKE</b></dt> 
<dd>A path to make command. A command name is also allowed. <b>sphinx-build</b> uses it to invoke sub-build process on make-mode.</dd>
</dl><p>Makefile Options</p>
<p>The <b>Makefile</b> and <b>make.bat</b> files created by <b>sphinx-quickstart</b> usually run <b>sphinx-build</b> only with the <b>-b</b> and <b>-d</b> options. However, they support the following variables to customize behavior:</p> <dl> 
<dt><b>PAPER</b></dt> 
<dd>This sets the <b>'papersize'</b> key of <b>latex_elements</b>: i.e. <b>PAPER=a4</b> sets it to <b>'a4paper'</b> and <b>PAPER=letter</b> to <b>'letterpaper'</b>. <p><b>Note:</b></p> </dd>
</dl> <p>Usage of this environment variable got broken at Sphinx 1.5 as <b>a4</b> or <b>letter</b> ended up as option to LaTeX document in place of the needed <b>a4paper</b>, resp. <b>letterpaper</b>. Fixed at 1.7.7.</p><dl> 
<dt><b>SPHINXBUILD</b></dt> 
<dd>The command to use instead of <b>sphinx-build</b>.</dd>
</dl><dl> 
<dt><b>BUILDDIR</b></dt> 
<dd>The build directory to use instead of the one chosen in <b>sphinx-quickstart</b>.</dd>
</dl><dl> 
<dt><b>SPHINXOPTS</b></dt> 
<dd>Additional options for <b>sphinx-build</b>. These options can also be set via the shortcut variable <b>O</b> (capital 'o').</dd>
</dl><dl> 
<dt><b>NO_COLOR</b></dt> 
<dd>When set (regardless of value), <b>sphinx-build</b> will not use color in terminal output. <b>NO_COLOR</b> takes precedence over <b>FORCE_COLOR</b>. See no-color.org &lt;https://no-color.org/&gt; for other libraries supporting this community standard. <p>Added in version 4.5.0.</p>  </dd>
</dl><dl> 
<dt><b>FORCE_COLOR</b></dt> 
<dd>When set (regardless of value), <b>sphinx-build</b> will use color in terminal output. <b>NO_COLOR</b> takes precedence over <b>FORCE_COLOR</b>. <p>Added in version 4.5.0.</p>  </dd>
</dl><h2>DEPRECATION WARNINGS</h2>
<p>If any deprecation warning like <b>RemovedInSphinxXXXWarning</b> are displayed when building a user's document, some Sphinx extension is using deprecated features. In that case, please report it to author of the extension.</p>
<p>To disable the deprecation warnings, please set <b>PYTHONWARNINGS=</b> environment variable to your environment. For example:</p> <ul> <li><b>PYTHONWARNINGS= make html</b> (Linux/Mac)</li> <li><b>export PYTHONWARNINGS=</b> and do <b>make html</b> (Linux/Mac)</li> <li><b>set PYTHONWARNINGS=</b> and do <b>make html</b> (Windows)</li> <li>modify your Makefile/make.bat and set the environment variable</li>
</ul><h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/1-sphinx-quickstart/">sphinx-quickstart</a>(1)</b></p> <h2>Copyright</h2>
<p>2007-2026, the Sphinx developers</p>
