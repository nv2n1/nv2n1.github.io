---

title: "kpackagetool5(1)"
name: "kpackagetool5"
section: "1"
letter: "k"
url: "/docs/linux/man/1-kpackagetool5/"
description: "kpackagetool5 – Install, list, remove Plasma packages"
---

<p>kpackagetool5 – Install, list, remove Plasma packages</p> <h2>SYNOPSIS</h2>
<pre><code>kpackagetool5 [-v, --version] [-h, --help] [--hash path] [-g, --global] [-t, --type type] [-i, --install path] [-s, --show name] [-u, --upgrade path] [-l, --list] [--list-types] [-r, --remove name] [-p, --packageroot path] [--generate-index]</code></pre><h2>DESCRIPTION</h2>
<p><b>kpackagetool5</b> is a command line tool to install, list, remove Plasma packages.</p> <h2>OPTIONS</h2>
<p><b>-v, --version</b></p>
<p>Displays version information.</p>
<p><b>-h, --help</b></p>
<p>Displays this help.</p>
<p><b>--hash</b> <i> path</i></p>
<p>Generate a SHA1 hash for the package at “path”.</p>
<p><b>-g, --global</b></p>
<p>For install or remove, operates on packages installed for all users.</p>
<p><b>-t, --type</b> <i> type</i></p>
<p>The type of package, corresponding to the service type of the package plugin, e.g. KPackage/Generic, Plasma/Theme, Plasma/Wallpaper, Plasma/Applet, etc.</p>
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
<p>Absolute path to the package root. If not supplied, then the standard data directories for this Plasma session will be searched instead.</p>
<p><b>--generate-index</b> <i> path</i></p>
<p>Recreate the plugin index. To be used in conjunction with either the option <b>-t</b> or <b>-g</b>. Recreates the index for the given type or package root. Operates in the user directory, unless <b>-g</b> is used.</p> <h2>SEE ALSO</h2>
<p>More detailed user documentation is available from <b>help:/plasma-desktop</b> (either enter this URL into Konqueror, or run <b></b><b>khelpcenter</b><b> </b><b></b><i>help:/plasma-desktop</i>).</p> <h2>AUTHORS</h2>
<p><b>kpackagetool5</b> was written by Aaron Seigo &lt;aseigo@kde.org&gt;.</p>
