---

title: "tex2lyx(1)"
name: "tex2lyx"
section: "1"
letter: "t"
url: "/docs/linux/man/1-tex2lyx/"
description: "tex2lyx – translate well-behaved LaTeX into LyX"
---

<p>tex2lyx – translate well-behaved LaTeX into LyX</p> <h2>SYNOPSIS</h2>
<p>The simplest way to use tex2lyx is via the File-&gt;Import-&gt;LaTeX (plain) menu item in LyX. That runs tex2lyx on the given file and loads the resulting file into LyX. You should try that first, and call it from the command line only if you need to use more complicated options.</p><p>tex2lyx [ -userdir userdir ] [ -systemdir systemdir ] [ -f ] [ -n ] [ -c textclass ] [ -e encoding ] [ -fixedenc encoding ] [ -m module1[,module2...]] [ -s sfile1[,sfile2...]] [ -skipchildren ] [ -roundtrip ] [ -copyfiles ] inputfile [ outputfile ]</p><h2>OPTIONS</h2>
<dl> 
<dt><b>-c</b></dt> 
<dd>Class. By default, when <b>tex2lyx</b> sees a \documentclass{foo} command, it creates a file of textclass “foo” and reads the LyX layout file for that class (something like /usr/local/share/lyx/layouts/foo.layout OR <b>HOME</b>/.lyx/layouts/foo.layout). Use <b>-c</b> to declare a different textclass (and read a different layout file).</dd>
<dd>This option is needed if the input file is a LaTeX fragment, with no preamble matter or \begin{document} command. LyX files created by <b>tex2lyx</b> from partial files can be included in an existing LyX file using the “Include LyX File” command from LyX's Insert menu.</dd></dl>
<dl> 
<dt><b>-m</b></dt> 
<dd>Module. Load the given modules. This is useful if <b>tex2lyx</b> does not automatically detect a given module, but you know the modules that provide some commands or environments that are used in the imported file. The modules are loaded in the given order. If a module <i>foo</i> depends on a module <i>bar</i>, <i>bar</i> must be given before <i>foo</i>.</dd> 
<dt><b>-f</b></dt> 
<dd>Force. <b>tex2lyx</b> will not run if the .lyx file it would generate already exists. Use the <b>-f</b> option (carefully) to clobber any existing files.</dd> 
<dt><b>-e</b></dt> 
<dd>Specify the default encoding using the LaTeX name as defined in the encodings file. <b>tex2lyx</b> will use this encoding, but switch if it finds any encoding changing commands in the input.</dd> 
<dt><b>-fixedenc</b></dt> 
<dd>Specify the encoding using the LaTeX name as defined in the encodings file. <b>tex2lyx</b> will ignore any encoding changing commands in the input.</dd> 
<dt><b>-q</b></dt> 
<dd>Quite mode. <b>tex2lyx</b> will not output any warning messages.</dd> 
<dt><b>-n</b></dt> 
<dd>Noweb. Translate a noweb (aka literate programming) file. This should be (almost?) equivalent to running “noweb2lyx foo.tex foo.lyx”. This option requires the <b>-c</b> option.</dd> 
<dt><b>-skipchildren</b></dt> 
<dd>Do not translate child documents included via \include and \input. This option is useful if the child documents are generated files and/or contain many commands that <b>tex2lyx</b> does not understand yet.</dd> 
<dt><b>-s</b></dt> 
<dd>Syntax files. Input (one or more quoted, comma-separated) syntax files to read in addition to the default. (see the section on <i>Syntax Files</i> for details).</dd> 
<dt><b>-sysdir</b></dt> 
<dd>Specify a system directory. Normally, you shouldn't need this. Your LyX system directory is chosen. Cf. the section FILES for details.</dd> 
<dt><b>-userdir</b></dt> 
<dd>Specify a user directory. Normally, you shouldn't need this. Your LyX user directory is chosen. Cf. the section FILES for details.</dd> 
<dt><b>-roundtrip</b></dt> 
<dd>Call LyX to re-export the created output file to LaTeX. If the output file name is not given it is determined automatically to avoid over-writing the input file by accident: If the input file is named <i>foo.tex</i> the output file will be named <i>foo.lyx.lyx</i>, and the re-exported file will be named <i>foo.lyx.tex</i>.</dd> 
<dt><b>-copyfiles</b></dt> 
<dd>Copy all included files <b>tex2lyx</b> is aware of to the output directory if the output file is located in a different directory than the input file. This is useful if you want to ensure that no included file is overwritten (either in roundtrip mode or by a later export from LyX). Please note that the resulting document may be uncompilable. This happens if it needs files that <b>tex2lyx</b> does not know about and therefore does not copy to the output directory.</dd> 
<dt><b>-help</b></dt> 
<dd>Help. Print out usage information and quit.</dd> 
<dt><b>-version</b></dt> 
<dd>Print out the version number and build information and quit.</dd>
</dl> <h2>DESCRIPTION</h2> <h3>Introduction</h3>
<p><b>tex2lyx</b> will create a LyX file with the specified name (or <i>dir/foo.lyx</i> if no name was given) from the LaTeX file <i>dir/foo.tex</i>.</p>
<p>Suffixes .tex, .ltx and .latex are supported. If <i>inputfile</i> does not exist and does not have one of these suffixes, <b>tex2lyx</b> will try to translate <i>inputfile.tex</i>. (This is similar to the behavior of LaTeX.)</p>
<p>The purpose of <b>tex2lyx</b> is to translate <i>well-behaved</i> LaTeX2e into LyX. If your LaTeX file doesn't compile---or if you do weird things, like redefining standard LaTeX commands---it may choke. LaTeX209 will often be translated correctly, but it's not guaranteed.</p>
<p><b>tex2lyx</b> lacks a few features. However, its main goals are:</p>
<ul> <li>Get through a well-behaved LaTeX2e file without crashing</li> <li>Translate a lot of that file.</li> <li>Localize the parts that can't be translated and copy them in TeX mode</li>
</ul>
<p>It achieves these main goals pretty well on most files.</p> <h3>Usage</h3>
<p>Here's a more lengthy description of what you should do to translate a LaTeX document into LyX.</p>
<dl> 
<dt>•</dt> 
<dd>Run <b>tex2lyx</b>.</dd>
<dd><b>tex2lyx</b> will inform you of its progress and give any warnings to stderr, so if you don't want any output at all, try (in csh) `tex2lyx foo.tex &gt;&amp; /dev/null'. You should NOT redirect standard output to <i>foo.lyx</i>.</dd></dl>
<dl> 
<dt>•</dt> 
<dd>Run LyX (version 2.1 or later) on the resulting .lyx file.</dd>
<dd>In theory, most of the file will have been translated, and anything that's untranslatable will be transferred to TeX code (ERT in LyX-speak). In theory, LyX will be able to read in the file, and to create printed documents from it, because all that untranslated ERT stuff will be passed directly back to LaTeX, which LyX uses as a backend. Unfortunately, reality doesn't always reflect theory. If <b>tex2lyx</b> crashes, or LyX cannot read the generated LyX file, see the BUGS section below.</dd></dl>
<dl> 
<dt>•</dt> 
<dd>Transform things have been inserted as TeX code manually to LyX features, if possible.</dd>
<dd>As mentioned above, you should be able to print out the LyX file even without doing this. However, changing a command in TeX code to the corresponding LyX object will allow you to take advantage of LyX's WYSIWYM editing.</dd> 
 
<dd><b>tex2lyx</b> is not guaranteed to create a LyX file which generates exactly the same output as the LaTeX file, although its goal is to achieve this. <b>tex2lyx</b> will generally err on the side of translating less to ensure that the resulting output files are accurate, even though this leads to more TeX code and less WYSIWYM.</dd></dl>
<dl> 
<dt>•</dt> 
<dd>PROOFREAD THE DOCUMENT!!</dd>
<dd>I'm sure you were planning on doing this anyway, but it's particularly important after translating a LaTeX document. <b>tex2lyx</b> is better at “macro-translating” (translating the whole document) than “micro-translating” (translating every little detail). For example, you may see extra spaces or deleted spaces. Space handling has improved, but it's not perfect.</dd></dl> <h3>What tex2lyx Can Handle</h3>
<p><b>tex2lyx</b> understands many LaTeX commands. It will translate:</p>
<ul> <li>regular text, including mini-commands like ~, `', \@, \TeX, as well as accented characters like \'{a}, and the special cases ?` and !`</li> <li>title commands like \author, \date, \title, \thanks and the abstract environment</li> <li>heading commands like \section including starred commands (\section*)</li> <li>Environments: quote, quotation, and verse; center, flushright, and flushleft</li> <li>itemize, enumerate, and description environments, and their \item commands. Also, well-behaved nested lists</li> <li>cross-referencing commands: \ref, \pageref, \label, and \cite</li> <li>\footnote and \margin</li> <li>font-changing commands including \em, \emph, \textit, and corresponding commands to change family, size, series, and shape</li>
</ul>
<dl> 
<dt>• </dt> 
<dd>\input{foo} (or \input{foo.blah}) and \include{foo}. Plain TeX \input command “\input foo.tex” is also supported.</dd>
</dl>
<ul> <li>tabular environment, and commands that go inside it like \hline, \cline, and \multicolumn (but see below)</li> <li>float environments table and table*, as well as \caption commands within them</li> <li>float environments figure and figure*, as well as graphics inclusion commands \epsf, \epsffile, \epsfbox, \epsfxsize, \epsfig, \psfig, and \includegraphics. Both the graphics and graphicx forms of \includegraphics are supported.</li> <li>thebibliography environment and \bibitem command, as well as BibTeX's \bibliography and \bibliographystyle commands</li> <li>miscellaneous commands: \hfill, \\, \noindent, \ldots...</li> <li>documentclass-specific environments (and some commands) which can be translated to LyX layouts</li> <li>arguments to certain untranslatable commands (e.g. \mbox)</li>
</ul>
<p>Some of this support may not be 100% yet. See below for details</p>
<p><b>tex2lyx</b> copies math (almost) verbatim from your LaTeX file. Luckily, LyX reads in LaTeX math, so (almost) any math which is supported by LyX should work just fine.</p>
<p><b>tex2lyx</b> will copy any preamble commands (i.e., anything before \begin{document}) verbatim. Fancy stuff you've got in your preamble should thus be conserved in printed documents, although it will not of course show up in the LyX window. Check Document-&gt;Settings-&gt;LaTeX Preamble to see the result.</p> <h3>What tex2lyx Can't Handle --- But it's OK</h3>
<ul> <li>some spacing commands (\hspace, \pagebreak and \linebreak)</li> <li>\centering, \raggedleft, \raggedright</li> <li>\verb and verbatim environment. <b>tex2lyx</b> is careful to copy <i>exactly</i> in this case, including comments and whitespace.</li> <li>unknown (e.g., user-defined) environments and commands</li>
</ul>
<p><b>tex2lyx</b> copies unknown commands, along with their arguments, verbatim into the LyX file. Also, if it sees a \begin{foo} where it doesn't recognize the “foo” environment, it will copy verbatim until it sees \end{foo} (unless you use the <b>-r</b> option). Most of these unknown commands won't cause <b>tex2lyx</b> to break; they'll merely require you to do some editing once you've loaded the file up in LyX. That should be less painful than editing either the .tex or the .lyx file using a text editor.</p> <h3>What tex2lyx Handles Badly --- aka BUGS</h3>
<p>Since <b>tex2lyx</b> is relatively new, it's got a number of problems. As it matures, these bugs will be squished.</p>
<ul> <li>“Exact” copying of unknown environments and commands isn't quite exact. This will yield ugly LyX, but in almost all cases the output will be the same. However, most parts of the file will be copied perfectly, including whitespace and comments. This includes: the LaTeX preamble, verbatim environments as well as \verb commands, and skip blocks.</li> <li><b>tex2lyx</b> translates only a subset of the document class options to native features. Other options are placed in the “options” field in the Document-&gt;Settings popup.</li>
</ul>
<dl> 
 
<dd>More importantly, <b>tex2lyx</b> doesn't translate \newcommands, unknown \usepackage commands and other unknown code in the preamble. It simply copies that into the LaTeX preamble. If you use special commands, e.g. to specify the text layout in a way that that is not understood by LyX, tex2lyx won't recognize it. Note that these settings will be overwritten if you modify the text layout in LyX's document settings. Better remove these special options from the LaTeX preamble (Document-&gt;Settings-&gt;LaTeX Preamble) and use the corresponding LyX document settings, if possible.</dd>
</dl>
<dl> 
<dt>•</dt> 
<dd>The foil document class has a couple of bugs. <b>tex2lyx</b> may do weird things with optional arguments to \foilhead commands. Also, it may handle \begin{dinglist} incorrectly (although the stuff in the environment should translate normally).</dd>
</dl>
<p>All known bugs of <b>tex2lyx</b> can be found on <i>http://www.lyx.org/trac/wiki/BugTrackerHome</i>.</p>
<p><b>tex2lyx</b> is rather robust. As mentioned above, it may not translate your file perfectly, but the result should be usable and it shouldn't crash. If you encounter problems---and the problem is not one of those mentioned above or on <i>http://www.lyx.org/trac/wiki/BugTrackerHome</i>---please report the issue as described in the section on <i>Bug Reports</i>.</p> <h3>What LyX Can't Handle</h3>
<p>LyX itself is missing a couple of features, such that even if <b>tex2lyx</b> translates things perfectly, LyX may still have trouble reading it. If you really need these features, you can export your final document as LaTeX, and put them back in. See <i>BUGS</i> for more details on these bugs.</p>
<ul> <li>For a number of commands (such as \\), LyX does not support the optional argument. <b>tex2lyx</b> will automatically discard the optional arguments with a warning to stdout. LyX also ignores the width argument for the thebibliography environment.</li> <li>LyX support for tables isn't perfect. For complicated tables, use a “skip” block, so that they will be copied in TeX mode.</li> <li>LyX allows figures to have sizes in the units known to TeX, such as in, cm, etc. It also translates percentages of \textwidth, \textheight, \columnwidth, but no other lengths (e.g. if you wanted to scale a figure to size \topmargin for some reason). <b>tex2lyx</b> will copy figures with untranslatable sizes in TeX mode. Again, you might be able to fix that within LyX.</li>
</ul> <h2>EXAMPLES</h2>
<p>tex2lyx <b>-f</b> <b>-r</b> “myenv” foo.tex</p>
<p>The above will create a file foo.lyx from foo.tex, overwriting if necessary. When it finds a \begin{myenv} ... \end{myenv} block, it will translate the stuff within the block, but copy the \begin and \end commands in TeX mode.</p>
<p>tex2lyx <b>-n</b> <b>-c</b> “literate-article” foo.tex</p>
<p>The above will change a noweb document into a LyX literate-article document. A user would do this if the noweb document had documentclass article.</p> <h2>NOTES</h2> <h3>Bug Reports</h3>
<p>Bugs should be reported to the LyX bug tracker at http://www.lyx.org/trac/wiki/BugTrackerHome. Additionally, you can post a message to the LyX developers' mailing list. Its address is currently lyx-devel@lists.lyx.org. If your message bounces, you can check the LyX home page, http://www.lyx.org/. If you are running <b>tex2lyx</b> on a huge file, please do not send all of the output in your bug report. Just include the last ten or twenty lines of output, along with the piece of the LaTeX file it crashed on. Or, even better, attach a small but complete file which causes the same problem as your original file.</p> <h3>Layout Files</h3>
<p><b>tex2lyx</b> reads a LyX layout file to know how to handle LaTeX environments and commands which get translated to LyX layouts. This file will include all “normal” non-math environments (i.e., including quote and itemize, but not tabular, minipage, and some other fancy environments), and commands like \section and \title. If you want to tex2lyx a class that doesn't have an existing layout file, then you'll have to create a layout file. But you have to do this anyway, in order to LyX the file, since LyX depends on layout files to know how to display and process its files. Check the LyX documentation for help with this task (which can be hard or easy, depending on the class you want to create a layout file for.) If your class is quite similar to a class that has a layout file, then consider using the <b>-c</b> option.</p> <h3>Syntax Files</h3>
<p><b>tex2lyx</b> always reads at least one syntax file, called the default syntax file. <b>tex2lyx</b> will read your personal syntax file if it exists; otherwise it will read the system-wide file. <b>tex2lyx</b> will read additional syntax files if you specify them with the <b>-s</b> option. (These extra files should have the same format as the default file, but will tend to be shorter, since they only have to specify extra commands not found in the default file.) A syntax file tells <b>tex2lyx</b> a few things.</p>
<p>First, it describes the syntax of each command, that is, how many required arguments and how many optional arguments the command takes. Knowing this makes it easier for <b>tex2lyx</b> to copy (in TeX mode) commands that it doesn't know how to translate. The syntax file simply has a command, followed by braces or brackets describing its arguments in the correct order. For example, a syntax file entry \bibitem[]{} means that the \bibitem command takes an optional argument followed by a required one, while the entry \bf means that the \bf command takes no arguments at all. When <b>tex2lyx</b> encounters a token that it doesn't know how to translate into LyX, it will copy the token---along with the correct number of arguments---exactly. If the token is not in the syntax file, then <b>tex2lyx</b> just copies as many arguments as it finds. This means that it may copy too much. But since the user can specify additional syntax files, that shouldn't happen often.</p>
<p>Some commands that cannot be translated to LyX, like \mbox, have as one of their arguments regular LaTeX text. If the string “translate” is put into an argument of an (untranslatable) command in the syntax file, then <b>tex2lyx</b> will translate that argument instead of copying it verbatim. So, for example, the default syntax file has \raisebox{}[][]{translate}. This means that the \raisebox command and the first argument (and optional arguments if they exist) are copied in TeX mode, but the last argument (which may contain math, complicated LaTeX, other untranslatable commands, etc.) will be translated into LyX. You can't use “translate” on optional arguments.</p>
<p>User-defined syntax files are allowed to define new commands and their syntax, or override the number of arguments for a command given in the default syntax file. (E.g., if you're using a style that gives an extra argument to some command...) However, this will only be useful for commands copied in TeX mode. Commands which are actually translated by <b>tex2lyx</b> (like \item) have their argument syntax hard-coded. The hard-coded commands are identified in the default syntax file.</p>
<p>Second, the syntax file describes any “regular environments”. Usually, an entire unknown environment will be copied in TeX mode. If you define a regular environment “foo”, though, then only the \begin{foo} and \end{foo} commands will be copied in TeX mode; the text within the environment will be treated (i.e., translated) by <b>tex2lyx</b> as regular LaTeX, rather than being copied into TeX mode. Don't try to declare “tabbing” and “picture” as regular environments, as the text within those environments will confuse <b>tex2lyx</b>; use this capability for new environments you create that have plain text or math or simple commands in them. You also can't declare unknown math environments (like equation*) as regular environments, either, since the LyX math editor won't understand them. The names of regular environments appear, whitespace-separated, between \begin{tex2lyxre} and \end{tex2lyxre} statements in the syntax file. (If you have a regular environment which you won't use very often, you can use the <b>-r</b> option rather than writing a syntax file.)</p> <h2>WARNINGS</h2>
<p>Always keep a copy of your original LaTeX files either under a different name or in a different directory. There are a couple ways in which using LyX could lead to overwriting the original LaTeX file.</p>
<p>If you import foo.tex to create foo.lyx, then edit foo.lyx and want to re-export it, note that it will overwrite the original foo.tex. (LyX will ask you if you want to overwrite it.)</p> <h2>ENVIRONMENT</h2>
<dl> 
<dt><b>LYX_DIR_25x</b></dt> 
<dd>can be used to specify which system directory to use.</dd>
</dl>
<p>The system directory is determined by searching for the file &quot;chkconfig.ltx&quot;. Directories are searched in this order: <br/> 1) -sysdir command line parameter <br/> 2) LYX_DIR_25x environment variable <br/> 3) Maybe &lt;path of binary&gt;/TOP_SRCDIR/lib <br/> 4) &lt;path of binary&gt;/../share/&lt;name of binary&gt;/ <br/> 5) hardcoded lyx_dir (at build time: /usr/share/lyx)</p>
<dl> 
<dt><b>LYX_USERDIR_25x</b></dt> 
<dd>can be used to specify which user directory to use.</dd>
</dl>
<p>The user directory is, in order of precedence: <br/> 1) -userdir command line parameter <br/> 2) LYX_USERDIR_25x environment variable <br/> 3) $HOME/.&lt;name of binary&gt; if no explicit setting is made</p> <h2>FILES</h2>
<p>If <i>LIBDIR</i> is the system-wide LyX directory and <i>MY_LYXDIR</i> is your personal LyX directory, then the following files are read by tex2lyx:</p>
<dl> 
<dt><i>MY_LYXDIR</i>/layouts/*.layout</dt> 
<dd>User's personal layout files for document classes</dd> 
<dt><i>MY_LYXDIR</i>/syntax.default</dt> 
<dd>User's personal syntax file</dd> 
<dt><i>MY_LYXDIR</i>/encodings</dt> 
<dd>User's personal encoding definition file</dd> 
<dt><i>LIBDIR</i>/layouts/*.layout</dt> 
<dd>System-wide layout files for document classes</dd> 
<dt><i>LIBDIR</i>/lib/syntax.default</dt> 
<dd>System-wide LaTeX syntax file</dd> 
<dt><i>LIBDIR</i>/lib/encodings</dt> 
<dd>System-wide encoding definition file</dd>
</dl> <h2>SEE ALSO</h2>
<p><i><a href="/docs/linux/man/1-lyx/">lyx</a></i>(1), <i><a href="/docs/linux/man/1-latex/">latex</a></i>(1)</p> <h2>AUTHORS</h2>
<p>tex2lyx is Copyright (c) 2003ff. by the LyX Team (lyx-devel@lists.lyx.org)</p>
