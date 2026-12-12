---

title: "kpackagetool5(1)"
name: "kpackagetool5"
section: "1"
letter: "k"
url: "/docs/linux/man/1-kpackagetool5/"
description: "kpackagetool5 – Install, list, remove Plasma packages"
---

<p> kpackagetool5 &#8211; Install, list, remove Plasma packages </p>
<h2>SYNOPSIS</h2>
<dl>
<dt> <code>kpackagetool5</code> [<code>-v, --version</code>] [<code>-h, --help</code>] [<code>--hash</code><i> path</i>] [<code>-g, --global</code>] [<code>-t, --type</code><i> type</i>] [<code>-i, --install</code><i> path</i>] [<code>-s, --show</code><i> name</i>] [<code>-u, --upgrade</code><i> path</i>] [<code>-l, --list</code>] [<code>--list-types</code>] [<code>-r, --remove</code><i> name</i>] [<code>-p, --packageroot</code><i> path</i>] [<code>--generate-index</code>]</dt></dl>
<h2>DESCRIPTION</h2>
<p> <code>kpackagetool5</code></p>
<dd>is a command line tool to install, list, remove Plasma packages.</dd>
<h2>OPTIONS</h2>
<p> <code>-v, --version</code></p>
<dl>
<dd> Displays version information.</dd></dl>
<p> <code>-h, --help</code></p>
<dl>
<dd> Displays this help.</dd></dl>
<p> <code>--hash</code> <i> path</i></p>
<dl>
<dd> Generate a SHA1 hash for the package at &#8220;path&#8221;.</dd></dl>
<p> <code>-g, --global</code></p>
<dl>
<dd> For install or remove, operates on packages installed for all users.</dd></dl>
<p> <code>-t, --type</code> <i> type</i></p>
<dl>
<dd> The type of package, e.g. theme, wallpaper, plasmoid, dataengine, runner, layout-template, etc. [plasmoid].</dd></dl>
<p> <code>-i, --install</code> <i> path</i></p>
<dl>
<dd> Install the package at &#8220;path&#8221;.</dd></dl>
<p> <code>-s, --show</code> <i> name</i></p>
<dl>
<dd> Show information of package &#8220;name&#8221;.</dd></dl>
<p> <code>-u, --upgrade</code> <i> path</i></p>
<dl>
<dd> Upgrade the package at &#8220;path&#8221;.</dd></dl>
<p> <code>-l, --list</code></p>
<dl>
<dd> List installed packages.</dd></dl>
<p> <code>--list-types</code></p>
<dl>
<dd> Lists all known Package types that can be installed.</dd></dl>
<p> <code>-r, --remove</code> <i> name</i></p>
<dl>
<dd> Remove the package named &#8220;name&#8221;.</dd></dl>
<p> <code>-p, --packageroot</code> <i> path</i></p>
<dl>
<dd> Absolute path to the package root. If not supplied, then the standard data directories for this Plasma session will be searched instead.</dd></dl>
<p> <code>--generate-index</code> <i> path</i></p>
<dl>
<dd> Recreate the plugin index. To be used in conjunction with either the option <code>-t</code> or <code>-g</code>. Recreates the index for the given type or package root. Operates in the user directory, unless <code>-g</code> is used</dd></dl>
<h2>SEE ALSO</h2>
<p> More detailed user documentation is available from m[blue]<code>help:/plasma-desktop</code>m[] (either enter this URL into Konqueror, or run <code>khelpcenter</code><i>help:/plasma-desktop</i>).</p>
<h2>AUTHORS</h2>
<p> <code>kpackagetool5</code> was written by Aaron Seigo&lt;aseigo [at] kde.org&gt;. </p>
