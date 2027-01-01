---
title: "deb-gir-tool(1)"
name: "deb-gir-tool"
section: "1"
letter: "d"
url: "/docs/linux/man/1-deb-gir-tool/"
description: "deb-gir-tool – Debian packaging helper for GObject-Introspection GIR XML"
---

<p>deb-gir-tool – Debian packaging helper for GObject-Introspection GIR XML</p> <h2>SYNOPSIS</h2>
<p>deb-gir-tool COMMAND [--upstream-paths] [--verbose] [--zero-terminated] [OPTION...]</p><p>deb-gir-tool print-search-path [COMMON_OPTION...]</p><p>deb-gir-tool find [--if-exists] [--target-directory=DIR] [--with-dependencies] [COMMON_OPTION...] NAMESPACE-VER [NAMESPACE-VER...]</p><h2>DESCRIPTION</h2>
<p><b>deb-gir-tool</b> manipulates GObject-Introspection GIR XML files (<b>.gir</b> files) in various ways that can be helpful during Debian packaging.</p>
<p>This tool is Debian-specific and should not be assumed to be present on non-Debian-derived operating systems.</p>
<p>On Debian and Debian derivatives, depend or build-depend on &quot;gobject-introspection (&gt;= 1.86.0-3~)&quot; for access to this tool.</p> <h2>COMMON OPTIONS</h2>
<p>These options are accepted by all commands.</p>
<dl> 
<dt><b>--upstream-paths</b></dt> 
<dd>By default, <b>deb-gir-tool</b> only shows or searches paths that are appropriate for GIR XML packaged in <b>.deb</b> packages, currently <i>/usr/share/gir-1.0</i> and <i>/usr/lib/${DEB_HOST_MULTIARCH}/gir-1.0</i>. With the <b>--upstream-paths</b> option, instead <b>deb-gir-tool</b> mimics the behaviour of upstream tools like <b><a href="/docs/linux/man/1-gi-compile-repository/">gi-compile-repository</a></b>(1) and <b><a href="/docs/linux/man/1-g-ir-scanner/">g-ir-scanner</a></b>(1), showing or searching all search paths including those configured locally by the user or the sysadmin.</dd> 
<dt><b>--verbose</b>, <b>-v</b></dt> 
<dd>Show more informational output on standard error. &quot;deb-gir-tool find --verbose --with-dependencies&quot; shows which dependencies were a result of which modules, and &quot;deb-gir-tool find --verbose --target-directory=DIR&quot; shows which files it has copied. <p>If repeated, enable debug-level logging on standard error.</p> </dd> 
<dt><b>--zero-terminated</b>, <b>-z</b></dt> 
<dd>For commands that normally output a series of items one per line, terminate each item with a zero byte instead of a newline, like &quot;sed -z&quot;.</dd>
</dl> <h2>COMMANDS</h2> <h3>find</h3>
<p>Locate GIR XML and act on each file found. By default, each filename found is printed on standard output followed by a newline, or a zero byte if the <b>--zero-terminated</b> option was used. Each namespace/version pair found is only shown or copied once, even if it appears on the command-line more than once.</p>
<p>This command requires one or more non-option arguments, each consisting of a namespace, a dash and an API version number, for example <b>GLib-2.0</b>, <b>Gtk-4.0</b> or <b>Adw-1</b>.</p>
<p><i>ADDITIONAL OPTIONS</i></p>
<dl> 
<dt><b>--if-exists</b></dt> 
<dd>Silently ignore any nonexistent namespaces or versions specified.</dd> 
<dt><b>--keep</b></dt> 
<dd>If the destination for copying already exists, skip copying instead of failing with an error. This is only useful in conjunction with <b>--target-directory</b>.</dd> 
<dt><b>--overwrite</b></dt> 
<dd>Overwrite files instead of failing with an error. This is only useful in conjunction with <b>--target-directory</b>.</dd> 
<dt><b>--target-directory</b> <i>DIR</i></dt> 
<dd>Instead of printing XML files' names on standard output, copy the XML files to the given <i>DIR</i>.</dd> 
<dt><b>--with-dependencies</b></dt> 
<dd>In addition to the modules given on the command-line, load each GIR XML file to find its dependencies, and show or copy those too. This is done recursively: the dependencies of dependencies are included.</dd>
</dl> <h3>print-search-path</h3>
<p>Output the directories that would be searched for GIR XML on standard output. Each directory name is followed by a newline, or a zero byte if the <b>--zero-terminated</b> option was used.</p>
<p>This command does not accept any non-option arguments or additional options.</p> <h2>ENVIRONMENT</h2>
<dl> 
<dt>DEB_HOST_MULTIARCH</dt> 
<dd>If set, search paths that would be appropriate for the given architecture, instead of the architecture for which <b>deb-gir-tool</b> was compiled. If it is run from <b>debian/rules</b> this will typically happen automatically.</dd> 
<dt>DEBUG_INVOCATION</dt> 
<dd>If set to a non-empty value, show verbose log messages on standard error, similar to &quot;-v -v&quot;.</dd> 
<dt>G_MESSAGES_DEBUG</dt> 
<dd>If set to a non-empty list of space-separated log domains, show verbose log messages on standard error for the given log domains (see GLib documentation for details). A value of <b>all</b> is typical.</dd> 
<dt>GI_GIR_PATH</dt> 
<dd>Colon-separated list of paths to prepend to the search path if the <b>--upstream-paths</b> option was used.</dd> 
<dt>XDG_DATA_HOME, XDG_DATA_DIRS</dt> 
<dd>Used to form the search path according to the freedesktop.org Base Directory specification if the <b>--upstream-paths</b> option was used.</dd>
</dl> <h2>OUTPUT</h2>
<p>Machine-readable output is emitted on standard output. See the description of each command for details of the format.</p>
<p>Human-readable diagnostic information may be emitted on standard error. It should not be parsed.</p> <h2>EXIT STATUS</h2>
<dl> 
<dt>0</dt> 
<dd>The tool ran successfully.</dd> 
<dt>1</dt> 
<dd>An error occurred.</dd> 
<dt>2</dt> 
<dd>The command-line arguments were invalid or not understood.</dd>
</dl> <h2>EXAMPLES</h2>
<p>Show the absolute path where <b><a href="/docs/linux/man/1-gi-compile-repository/">gi-compile-repository</a></b>(1) would find <b>GLib-2.0.gir</b> if referenced as a dependency:</p>

<pre>    deb-gir-tool find --upstream-paths GLib-2.0
</pre>
<p>Show where <b>arm-linux-gnueabi-gi-compile-repository</b>(1), the version of <b><a href="/docs/linux/man/1-gi-compile-repository/">gi-compile-repository</a></b>(1) for the <b>armel</b> architecture, would find <b>GLib-2.0.gir</b>, ignoring local configuration and using only standard OS paths:</p>

<pre>    dpkg-architecture -aarmel -c deb-gir-tool find GLib-2.0
</pre>
<p>Copy <b>Adw-1.gir</b> and all of its recursive dependencies such as <b>Gtk-4.0.gir</b> and <b>GLib-2.0.gir</b> to the current working directory:</p>

<pre>    deb-gir-tool find -v --with-dependencies --target-directory=. Adw-1
</pre> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/1-gi-compile-repository/">gi-compile-repository</a></b>(1), <b>g-ir-compile</b>(1), <b><a href="/docs/linux/man/1-g-ir-scanner/">g-ir-scanner</a></b>(1)</p>
