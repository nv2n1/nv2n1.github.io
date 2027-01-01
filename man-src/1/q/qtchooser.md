---

title: "qtchooser(1)"
name: "qtchooser"
section: "1"
letter: "q"
url: "/docs/linux/man/1-qtchooser/"
description: "qtchooser – a wrapper used to select between Qt development binary versions"
---

<p>qtchooser – a wrapper used to select between Qt development binary versions</p> <h2>SYNOPSIS</h2>
<pre><code>qtchooser -list-versions
qtchooser -print-env [-qt=version]
qtchooser -run-tool=tool [-qt=version] [program_arguments]
&lt;executable_name&gt; [-qt=version] [program_arguments]</code></pre><h2>DESCRIPTION</h2>
<p>Qt is a cross-platform C++ application framework. Qt's primary feature is its rich set of widgets that provide standard GUI functionality.</p>
<p>The Qt Chooser provides a wrapper to switch between versions of Qt development binaries when multiple versions like 4 and 5 are installed or local Qt builds are to be used.</p>
<p>It is commonly used via a symlink from an <i>executable_name</i> like qmake.</p> <h2>OPTIONS</h2>
<p>The options which apply to the <b>qtchooser</b> command are:</p>
<p><b>-list-versions</b></p>
<p>Lists available Qt versions from the configuration files</p>
<p><b>-print-env</b></p>
<p>Prints environment information</p>
<p><b>-qt=</b><i>version</i></p>
<p>Selects <i>version</i> as the Qt version to be used</p>
<p><b>-run-tool=</b><i>tool</i></p>
<p>Runs the selected <i>tool</i>.</p> <h2>ENVIRONMENT</h2>
<dl> 
<dt><b>QTCHOOSER_NO_GLOBAL_DIR</b></dt> 
<dd>If qtchooser has been built with <b>QTCHOOSER_GLOBAL_DIR</b> (predefined search paths for qtchooser's configuration files, useful in some distros), setting this variable will override its effect.</dd>
</dl><dl> 
<dt><b>QT_SELECT</b></dt> 
<dd>Same as <b>-qt=</b><i>version</i>. If set, the selected configuration is used and binaries symlinked to qtchooser will be executed without additional parameters.</dd>
</dl><dl> 
<dt><b>XDG_CONFIG_HOME</b></dt> 
 
<dt><b>XDG_CONFIG_DIRS</b></dt> 
<dd>Used as specified in &lt;<b>http://standards.freedesktop.org/basedir-spec/basedir-spec-latest.html</b>&gt;</dd>
</dl> <h2>FILES</h2>
<dl> 
<dt><i>/etc/xdg/qtchooser/*.conf</i></dt> 
<dd>System-wide configuration files. Each has two lines, the first is the path to the binaries and the second is the path to the Qt libraries. If a <i>default.conf</i> is provided, the settings from it will be automatically used in case nothing else is selected.</dd> 
<dt><i><b>$HOME</b>/.config/qtchooser/*.conf</i></dt> 
<dd>User configuration files.  </dd>
</dl> <h2>AUTHOR</h2>
<p>qtchooser was written by Thiago Macieira from Intel.</p>
<p>This manual page was written by Timo Jyrinki &lt;timo@debian.org&gt;, for the Debian project (but may be used by others).</p>
