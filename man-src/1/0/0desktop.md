---
title: "0desktop(1)"
name: "0desktop"
section: "1"
letter: "0"
url: "/docs/linux/man/1-0desktop/"
description: "0desktop – add programs to the desktop environment"
---

<p>0desktop – add programs to the desktop environment</p>
 <h2>SYNOPSIS</h2>
<pre><code>0destkop [ URI ]</code></pre><h2>DESCRIPTION</h2>
<p>0desktop can be used to create launchers for 0install applications in desktop environments supporting the freedesktop.org menu specification (e.g. GNOME and KDE).</p>

<p>If the URI of a 0install application is given, this application is added. On success, a launcher is added to the user's menu which, when invoked, runs the application using the command &quot;0launch URI&quot;.</p>

<p>Without a URI, a dialog box is displayed listing the user's current applications and allowing new ones to be added.</p>
 <h2>FILES</h2>
<dl> 
<dt>~/.local/share/applications</dt> 
<dd>Default directory in which the .desktop file for the new launcher is created.  </dd>
</dl> <h2>LICENSE</h2>
<p>Copyright (C) 2013 Thomas Leonard.</p>

<p>You may redistribute copies of this program under the terms of the GNU Lesser General Public License.</p>
 <h2>BUGS</h2>
<p>Please report bugs to the developer mailing list:</p>
<p>http://0install.net/support.html</p>
 <h2>AUTHOR</h2>
<p>Zero Install was created by Thomas Leonard.</p>
 <h2>SEE ALSO</h2>
<p>0install(1)</p>
<p>The 0install web-site:</p>
<p><b>http://0install.net</b></p>
