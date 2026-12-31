---

title: "lyx(1)"
name: "lyx"
section: "1"
letter: "l"
url: "/docs/linux/man/1-lyx/"
description: "LyX – A Document Processor"
---

<p>LyX – A Document Processor</p> <h2>SYNOPSIS</h2>
<pre><code>lyx [ command-line switches ] [ name[.lyx] ... ]</code></pre><h2>DESCRIPTION</h2>
<p><b>LyX</b> is too complex to be described completely in the &quot;man&quot; page format. If your system is properly configured, you can access the full documentation within <b>LyX</b> under the Help menu.</p>
<p><b>LyX</b> is a document preparation system. It excels at letting you create complex technical and scientific articles with mathematics, cross-references, bibliographies, indices, etc. It is very good at documents of any length in which the usual processing abilities are required: automatic sectioning and pagination, spellchecking, and so forth. It can also be used to write a letter to your mom, though granted, there are probably simpler programs available for that. It is definitely not the best tool for creating banners, flyers, or advertisements, though with some effort all these can be done, too. Some examples of what it is used for: memos, letters, dissertations and theses, lecture notes, seminar notebooks, conference proceedings, software documentation, books (on PostgreSQL, remote sensing, cryptology, fictional novels, poetry, and even a children's book or two), articles in refereed scientific journals, scripts for plays and movies, business proposals... you get the idea.</p>
<p>Currently, <b>LyX</b> uses the Qt library as a toolkit. <b>LyX</b> should run everywhere, where this library runs. This is on all major Unix platforms as well as Windows and macOS (which actually is a unix platform).</p> <h2>OPTIONS</h2>
<p><b>LyX</b> supports the following command-line switches.</p>
<dl> 
<dt><b>-help</b></dt> 
<dd>summarizes LyX usage</dd> 
<dt><b>-version</b></dt> 
<dd>provides version information on the build of LyX.</dd> 
<dt><b>-sysdir</b><i> directory</i></dt> 
<dd>sets system directory. Normally not needed.</dd> 
<dt><b>-userdir</b><i> directory</i></dt> 
<dd>sets user directory. Needed if you want to use LyX with different lyxrc settings.</dd> 
<dt><b>-geometry</b><i> WxH+X+Y</i></dt> 
<dd>set geometry of the main window.</dd> 
<dt><b>-dbg</b><i> feature[,feature...]</i></dt> 
<dd>where feature is a name or number. Use &quot;<b>lyx -dbg</b>&quot; to see the list of available debug features.</dd> 
<dt><b> -x [--execute]</b> <i>command</i></dt> 
<dd>where command is a lyx command.</dd> 
<dt><b> -e [--export]</b> <i>fmt</i></dt> 
<dd>where fmt is the export format of choice (latex, pdflatex, luatex, xetex, xhtml, text, lyx, ps, pdf, ...). Note that the order of -e and -x switches matters.</dd> 
<dt><b> -E [--export-to]</b> <i>fmt </i><i>filename</i></dt> 
<dd>where fmt is the export format of choice (see --export), and filename is the destination filename. Note that any additional external file needed by filename (such as image files) will be exported as well to the folder containing filename (preserving the relative path embedded within the original LyX document, if any).</dd> 
<dt><b> -i [--import]</b> <i>fmt file.xxx</i></dt> 
<dd>where fmt is the import format of choice and file.xxx is the file to be imported.</dd> 
<dt><b> -f [--force-overwrite]</b> <i>what</i></dt> 
<dd>where what is is either &quot;<b>all</b>&quot;, &quot;<b>main</b>&quot; or &quot;<b>none</b>&quot;. Specify &quot;<b>all</b>&quot; to allow overwriting all files during a batch export, &quot;<b>main</b>&quot; to allow overwriting the main file only, or &quot;<b>none</b>&quot; to disallow overwriting any file. When this switch is followed by anything else other than &quot;<b>all</b>&quot;, &quot;<b>main</b>&quot; or &quot;<b>none</b>&quot;, the behavior is as if &quot;<b>all</b>&quot; was specified, but what follows is left on the command line for further processing.</dd> 
<dt><b> --ignore-error-message</b> <i>which</i></dt> 
<dd>allows you to ignore specific LaTeX error messages. Do not use for final documents! Currently supported values: &quot;<b>missing_glyphs</b>&quot; Fontspec &quot;missing glyphs&quot; error.</dd> 
<dt><b> -n [--no-remote]</b></dt> 
<dd>open documents passed as arguments in a new instance, even if another instance of LyX is already running.</dd> 
<dt><b> -r [--remote]</b></dt> 
<dd>by using the lyxpipe, ask an already running instance of LyX to open the documents passed as arguments and then exit. If the lyxpipe is not set up or is not working, a new instance is created and execution continues normally.</dd> 
<dt><b> -v [--verbose]</b></dt> 
<dd>print on terminal all spawned external commands.</dd> 
<dt><b>-batch</b></dt> 
<dd>causes LyX to run the given commands without opening a GUI window. Thus, something like: <br/> lyx -batch -x &quot;buffer-print printer default dvips&quot; myfile.lyx <br/> will cause LyX to print myfile.lyx to the default printer, using dvips and the default print settings (which, of course, have to have been configured already).  </dd>
</dl> <h2>QT OPTIONS</h2>
<p><b>LyX</b> is a Qt-based application and thus recognizes common options implemented by Qt itself (notably <b>-platform</b>, <b>-style</b>, <b>-geometry</b>, <b>-session</b>, <b>-display</b>, etc). Please consult Qt documentation for further details, e.g.:</p>
<p>https://doc.qt.io/qt-6/qapplication.html#QApplication <br/> https://doc.qt.io/qt-6/qguiapplication.html#supported-command-line-options</p>
 <h2>ENVIRONMENT</h2>
<dl> 
<dt><b>LYX_DIR_25x</b></dt> 
<dd>can be used to specify which system directory to use.</dd>
</dl>
<p>The system directory is determined by searching for the file &quot;chkconfig.ltx&quot;. Directories are searched in this order: <br/> 1) -sysdir command line parameter <br/> 2) LYX_DIR_25x environment variable <br/> 3) Maybe &lt;path of binary&gt;/TOP_SRCDIR/lib <br/> 4) &lt;path of binary&gt;/../share/&lt;name of binary&gt;/ <br/> 5) hardcoded lyx_dir (at build time: /usr/share/lyx)</p>
<dl> 
<dt><b>LYX_USERDIR_25x</b></dt> 
<dd>can be used to specify which user directory to use.</dd>
</dl>
<p>The user directory is, in order of precedence: <br/> 1) -userdir command line parameter <br/> 2) LYX_USERDIR_25x environment variable <br/> 3) $HOME/.&lt;name of binary&gt; if no explicit setting is made</p>

<dl> 
<dt><b>LYX_LOCALEDIR</b></dt> 
<dd>can be used to tell LyX where to look for the translations of its GUI strings in other languages.  </dd> 
<dt><b>LYX_FORCE_OVERWRITE</b></dt> 
<dd>can be used to change the default behavior when exporting from command line.</dd>
</dl>
<p>By default, LyX overwrites the main file when exporting from command line but not the ancillary files. This behavior can be changed by setting this environment variable, which relieves the need of using the -f switch. Allowed values are either &quot;<b>all</b>&quot;, &quot;<b>main</b>&quot; or &quot;<b>none</b>&quot;, with same meaning as for the -f switch.</p> <h2>FILES</h2>
<p><i>LIBDIR</i> is the system defaults directory. This was at the build time /usr/share/lyx. Most settings can be modified by user by following structure from system defaults in: ~/.lyx/</p>
<p>Most important files/directories:</p>
<pre>~/.lyx/preferences      Personal configuration file
~/.lyx/lyxrc.defaults   Personal autodetected configuration file
~/.lyx/*.dict           User-saved words from continuous spell-check
~/.lyx/session          Automatically generated session settings
~/.lyx/cache/           Document images converted for preview in editing window
<i>LIBDIR</i>/bind/        Keybindings
<i>LIBDIR</i>/citeengines/ Definitions for various citation tools
<i>LIBDIR</i>/doc/         Documentation in <b>LyX</b> format
<i>LIBDIR</i>/examples/    Example documents
<i>LIBDIR</i>/images/      Images used as icons or in popups
<i>LIBDIR</i>/kbd/         Keyboard mappings
<i>LIBDIR</i>/layouts/     Layout descriptions
<i>LIBDIR</i>/lyx2lyx/     Scripts for converting between major versions of .lyx files
<i>LIBDIR</i>/scripts/     Conversion scripts used in background
<i>LIBDIR</i>/templates/   Templates for documents
<i>LIBDIR</i>/ui/          Menus, context menus
<i>LIBDIR</i>/xtemplates/  Templates for conversion from external tools
<i>LIBDIR</i>/configure.py   Updates <b>LyX</b> if systen configuration has changed
<i>LIBDIR</i>/autocorrect    Database for autocorrection substitutions
<i>LIBDIR</i>/languages      Supported languages and associated definitions
<i>LIBDIR</i>/latexfonts     Internally supported fonts for typesetting
<i>LIBDIR</i>/layouttranslations Translations missing in LaTeX for typesetting 
<i>LIBDIR</i>/symbols        Symbols supported by mathed, xHTML/DocBook
<i>LIBDIR</i>/unicodesymbols Unicode -&gt; LaTeX commands database
<i>LIBDIR</i>/RELEASE-NOTES  Important changes for major <b>LyX</b> release

</pre>
 <h2>SEE ALSO</h2>
<p><a href="/docs/linux/man/1-tex2lyx/">tex2lyx</a>(1), <a href="/docs/linux/man/1-latex/">latex</a>(1).</p>
<p>Full documentation is in LyX manuals in either native <b>LyX</b> format or can be exported to PDF. Some versions can also be directly downloaded from https://wiki.lyx.org/LyX/Manuals.</p>
 <h2>BUGS/LIMITATIONS</h2>
<p>There are still some bugs in <b>LyX</b>. To report one, read if possible the Introduction found under the Help menu in LyX. You'll find detailed info on submitting bug reports there. If you can't do that, send details to the LyX Developers mailing list lyx-devel@lists.lyx.org, or use the LyX bug tracker at http://www.lyx.org/trac/wiki/BugTrackerHome. Don't forget to mention which version you are having problems with!</p>
<p><b>LaTeX</b> import is still not perfect and may produce buggy *.lyx files. Consult the <b>tex2lyx</b> documentation.</p>
 <h2>AUTHORS</h2>
<p>LyX is Copyright (C) 1995 by Matthias Ettrich, 1995-2025 LyX Team</p>
