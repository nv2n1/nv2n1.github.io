---
title: "kcookiejar5(8)"
name: "kcookiejar5"
section: "8"
letter: "k"
url: "/docs/linux/man/8-kcookiejar5/"
description: "kcookiejar5 – Command line interface to the KDE HTTP cookie daemon"
---

<p>kcookiejar5 – Command line interface to the KDE HTTP cookie daemon</p> <h2>SYNOPSIS</h2>
<pre><code>kcookiejar5 [-h, --help] [-v, --version] [--shutdown] [--remove domain] [--remove-all] [--reload-config]</code></pre><h2>DESCRIPTION</h2>
<p><b>kcookiejar5</b> is a command line interface to the HTTP cookie store used by KDE, a D-Bus service to store/retrieve/clean cookies.</p> <h2>OPTIONS</h2>
<p><b>-h</b><b>--help</b></p>
<p>Show help about options.</p>
<p><b>-v</b><b>--version</b></p>
<p>Show version information.</p>
<p><b>--shutdown</b></p>
<p>Shut down cookie jar and the D-Bus service.</p>
<p><b>--remove</b> <i>domain</i></p>
<p>Removes cookies for <i>domain</i> from the cookie jar.</p>
<p><b>--remove-all</b></p>
<p>Removes all the cookies from the cookie jar.</p>
<p><b>--reaload-config</b></p>
<p>Reloads the configuration file.</p> <h2>USAGE</h2>
<p><b>kcookiejar5</b> is a command line tool to access the kded module which manages cookies in Konqueror and other KDE applications.</p>
<p>When started without parameters it loads the kded module to provide the D-Bus interface to store cookies.</p>
<p>When <b>kcookiejar5</b> is started with some parameters, it does additional tasks to the cookies jar it provides, like removing the cookies from one <i>domain</i>.</p> <h2>SEE ALSO</h2>
<p><i>kf5options</i>(7), <i>qt5options</i>(7)</p> <h2>BUGS</h2>
<p>Please use <b>KDE's bugtracker</b>[1] to report bugs.</p> <h2>AUTHORS</h2>
<p><b>Waldo Bastian</b> &lt;bastian@kde.org&gt;</p>
<p>Author.</p>
<p><b>Dawit Alemayehu</b> &lt;adawit@kde.org&gt;</p>
<p>Author.</p> <h2>NOTES</h2>
<dl> 
<dt> 1.</dt> 
<dd>KDE's bugtracker</dd>
</dl>
<p>https://bugs.kde.org</p>
