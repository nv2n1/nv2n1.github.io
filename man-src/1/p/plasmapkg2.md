---

title: "plasmapkg2(1)"
name: "plasmapkg2"
section: "1"
letter: "p"
url: "/docs/linux/man/1-plasmapkg2/"
description: "plasmapkg2 – Install, list, remove Plasma packages"
---

<p>plasmapkg2 – Install, list, remove Plasma packages</p> <h2>SYNOPSIS</h2>
<pre><code>plasmapkg2 [--hash path] [-g, --global] [-t, --type type] [-i, --install path] [-s, --show name] [-u, --upgrade path] [-l, --list] [--list-types] [-r, --remove name] [-p, --packageroot path]</code></pre><h2>DESCRIPTION</h2>
<p><b>plasmapkg2</b> is a command line tool to install, list, remove Plasma packages.</p> <h2>OPTIONS</h2>
<p><b>--hash</b> <i> path</i></p>
<p>Generate a SHA1 hash for the package at “path”.</p>
<p><b>-g, --global</b></p>
<p>For install or remove, operates on packages installed for all users.</p>
<p><b>-t, --type</b> <i> type</i></p>
<p>The type of package, e.g. theme, wallpaper, plasmoid, dataengine, runner, layout-template, etc. [plasmoid].</p>
<p><b>-i, --install</b> <i> path</i></p>
<p>Install the package at “path”.</p>
<p><b>-s, --show</b> <i> name</i></p>
<p>Show information of package “name”.</p>
<p><b>-u, --upgrade</b> <i> path</i></p>
<p>Upgrade the package at “path”.</p>
<p><b>-l, --list</b></p>
<p>List installed packages.</p>
<p><b>--list-types</b></p>
<p>Lists all known Package types that can be installed.</p>
<p><b>-r, --remove</b> <i> name</i></p>
<p>Remove the package named “name”.</p>
<p><b>-p, --packageroot</b> <i> path</i></p>
<p>Absolute path to the package root. If not supplied, then the standard data directories for this Plasma session will be searched instead.</p> <h2>SEE ALSO</h2>
<p>More detailed user documentation is available from <b>help:/plasma-desktop</b> (either enter this URL into Konqueror, or run <b></b><b>khelpcenter</b><b> </b><b></b><i>help:/plasma-desktop</i>).</p> <h2>AUTHORS</h2>
<p><b>plasmapkg2</b> was written by Aaron Seigo &lt;aseigo@kde.org&gt;.</p>
