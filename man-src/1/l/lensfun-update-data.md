---
title: "lensfun-update-data(1)"
name: "lensfun-update-data"
section: "1"
letter: "l"
url: "/docs/linux/man/1-lensfun-update-data/"
description: "lensfun-update-data – update Lensfun's database"
---

<p>lensfun-update-data - update Lensfun's database</p> <h2>SYNOPSIS</h2>
<pre><code>lensfun-update-data</code></pre><h2>DESCRIPTION</h2>
<p>Lensfun is a library that corrects flaws in photographic images introduced by the lens. It also contains a comprehensive database of cameras and lenses together with their characteristics to be able to apply automatic corrections of images taken with these devices. Lensfun is used by darktable, digiKam, rawstudio, GimpLensfun, UFRaw, and others.</p>
<p><b>lensfun-update-data</b> is a command-line program that updates Lensfun's database. It looks whether a new version is available online, and if this is the case, it fetches the latest version and installs it locally. If called as root, the database is installed system-wide, otherwise, it is installed in the user's directory.</p> <h2>FILES</h2>
<p><b>lensfun-update-data</b> will place the fetched database in <b>/var/lib/lensfun-updates/</b> (if called as root) or in <b>~/.local/share/lensfun/updates/</b> (otherwise). If necessary, it will create this directory. If there is already a database, it is replaced fully. If Lensfun detects a database in one of these directories, it will use that instead of the default location below <b>/usr/...</b>.</p> <h2>DIAGNOSTICS</h2>
<p><b>lensfun-update-data</b> prints log messages to stdout.</p>
<p>Exit status:</p>
<table style="border-style: solid;"> <tr style="border-bottom-style: solid;"> <td style="border-right-style: solid;">0</td> <td>if OK (updates were installed),</td> </tr> <tr style="border-bottom-style: solid;"> <td style="border-right-style: solid;">1</td> <td>if no newer version could be found,</td> </tr> <tr> <td style="border-right-style: solid;">3</td> <td>if no DB location responded validly.</td> </tr>
</table> <h2>REPORTING BUGS</h2>
<p>Report bugs at &lt;&lt;http://sourceforge.net/p/lensfun/bugs/&gt;&gt;.</p> <h2>COPYRIGHT</h2>
<p>Lensfun is Copyright © 2007 Andrew Zabolotny</p>
<p>License of the code: GNU Lesser General Public License, version 3</p>
<p>License of the database: Creative Commons Attribution-Share Alike 3.0 license</p> <h2>SEE ALSO</h2>
<p>g-lensfun-update-data(1), lensfun-add-adapter(1)</p> <h2>Author</h2>
<p>This manual page was written by Torsten Bronger &lt;bronger@physik.rwth-aachen.de&gt;</p>
