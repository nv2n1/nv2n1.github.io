---

title: "kf5-config(1)"
name: "kf5-config"
section: "1"
letter: "k"
url: "/docs/linux/man/1-kf5-config/"
description: "kf5-config – Prints Qt(TM) and Frameworks installation paths"
---

<p>kf5-config – Prints Qt(TM) and Frameworks installation paths</p> <h2>SYNOPSIS</h2>
<pre><code>kf5-config [--expandvars] [--prefix] [--exec-prefix] [--libsuffix] [--localprefix] [--version] [--kde-version] [--types] [--path type] [--userpath type] [--install type] [--qt-prefix] [--qt-binaries] [--qt-libraries] [--qt-plugins]</code></pre><h2>DESCRIPTION</h2>
<p><b>kf5-config</b> is a command line program used to retrieve information about Frameworks installation or user paths.</p>
<p>Use this program to determine where the various aspects of the Frameworks installation reside on your system.</p>

<p><br/>
<b>Note</b>
</p><p><b>kf5-config</b> is mostly a deprecated replacement for kde4-config, while the recommended tool to use instead is <b>qtpaths</b> (which is shipped with Qt(TM)).</p>
 <h2>OPTIONS</h2>
<p><b>--expandvars</b></p>
<p>Expand ${prefix} and ${exec_prefix} in output.</p>
<p><b>--prefix</b></p>
<p>Compiled in prefix for Frameworks libraries.</p>
<p><b>--exec-prefix</b></p>
<p>Compiled in exec_prefix for Frameworks libraries.</p>
<p><b>--libsuffix</b></p>
<p>Compiled in library path suffix.</p>
<p><b>--localprefix</b></p>
<p>Prefix in $<b>HOME</b> used to write files.</p>
<p><b>--version</b></p>
<p>Version of Qt(TM) and compiled in version string for Frameworks libraries and <b>kf5-config</b>.</p>
<p><b>--kde-version</b></p>
<p>Compiled in version string for Frameworks libraries.</p>
<p><b>--types</b></p>
<p>Print a list of all available KDE resource types.</p>
<p><b>--path </b><b></b><i>type</i></p>
<p>Search path for the specified <i>type</i>.</p>
<p><b>--userpath </b><b></b><i>type</i></p>
<p>User paths for the types: desktop|document</p>
<p><b>--install </b><b></b><i>type</i></p>
<p>Prefix to install resource files to.</p>
<p><b>--qt-prefix</b></p>
<p>Installation prefix for Qt(TM).</p>
<p><b>--qt-binaries</b></p>
<p>Location of installed Qt(TM) binaries.</p>
<p><b>--qt-libraries</b></p>
<p>Location of installed Qt(TM) libraries.</p>
<p><b>--qt-plugins</b></p>
<p>Location of installed Qt(TM) plugins.</p> <h2>EXAMPLES</h2>
<p>Print the top-level Frameworks installation directory:</p>
<p>%<b> </b><b></b><b>kf5-config --prefix</b><b> </b></p>
<p>Print a list of all resource types:</p>
<p>%<b> </b><b></b><b>kf5-config --types</b><b> </b></p>
<p>Print the installed wallpaper path:</p>
<p>%<b> </b><b></b><b>kf5-config --path wallpaper</b><b> </b></p> <h2>SEE ALSO</h2>
<p>kf5options(7)</p> <h2>BUGS</h2>
<p>None known.</p> <h2>AUTHOR</h2>
<p><b>Stephan Kulow</b> &lt;coolo@kde.org&gt;</p>
<p>Author.</p>
