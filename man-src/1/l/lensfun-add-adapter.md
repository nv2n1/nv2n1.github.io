---
title: "lensfun-add-adapter(1)"
name: "lensfun-add-adapter"
section: "1"
letter: "l"
url: "/docs/linux/man/1-lensfun-add-adapter/"
description: "lensfun-add-adapter – add lens mount compatibilities to Lensfun's database"
---

<p>lensfun-add-adapter - add lens mount compatibilities to Lensfun's database</p> <h2>SYNOPSIS</h2>
<pre><code>lensfun-add-adapter
lensfun-add-adapter [--maker MAKER] [--model MODEL] [--mount MOUNT]
lensfun-add-adapter --remove-local-mount-config</code></pre><h2>DESCRIPTION</h2>
<p>Lensfun is a library that corrects flaws in photographic images introduced by the lens. It also contains a comprehensive database of cameras and lenses together with their characteristics to be able to apply automatic corrections of images taken with these devices. Lensfun is used by darktable, digiKam, rawstudio, GimpLensfun, UFRaw, and others.</p>
<p>Lensfun contains information about lens mounts of cameras and available mounts for lens models. This way, the calling application can offer the user a list with lenses that fit on their camera in order to pick one. Otherwise, you would see <i>all</i> lenses every time. This can be pretty overwhelming.</p>
<p>But if you bought an adapter for another mount system, you would want to see lenses of that mount system listed for your camera. So, you must tell Lensfun somehow that you own the adapter. You can do so by calling <b>lensfun-add-adapter</b>.</p>
<p>The easiest way to use it is to call it with no parameters. <b>lensfun-add-adapter</b> will then enter an interactive mode. First you have to enter your camera model. <b>lensfun-add-adapter</b> will use that to determine the destination mount. In particular, the extended lens lists will show up for every camera with that mount, not just the one you entered. Then, you have to select the mount of the lenses you can now put on your camera, using the adapter. That's it.</p>
<p>With the options <b>--maker</b>, <b>--model</b>, and <b>--mount</b>, you can avoid interactive mode by passing the nevcessary data explicitly. If you pass only maker/model or only mount, <b>lensfun-add-adapter</b> will enter interactive mode only for the missing data.</p>
<p>You can also use <b>lensfun-add-adapter</b> to reset your adapter configuration. Call it with the <b>--help</b> paremeter to see all functions.</p> <h2>OPTIONS</h2> <dl> 
<dt><b><b>--maker</b> <i>MAKER</i> <b>--model</b> <i>MODEL</i></b></dt> 
<dd>The exact maker and model of the camera the mount of which should be made compatible. You must provide these options only in combination rather than only one of them.</dd> 
<dt><b><b>--mount</b> <i>MOUNT</i></b></dt> 
<dd>The exact name of the mount of the lenses that should be made compatible.</dd> 
<dt><b><b>--remove-local-mount-config</b></b></dt> 
<dd>Resets the local mount configuration, i.e. the additional mount compatibilities that were created by this program. Effectively, it removes the file <b>_mount.xml</b> from the local Lensfun database of the current user.</dd>
</dl><h2>FILES</h2> <dl> 
<dt><b><b>~/.local/share/lensfun/_mounts.xml</b></b></dt> 
<dd>File with all mount compatibilities that were added by this program.</dd>
</dl><h2>DIAGNOSTICS</h2>
<p>Exit status:</p>
<table style="border-style: solid;"> <tr style="border-bottom-style: solid;"> <td style="border-right-style: solid;">0</td> <td>successful</td> </tr> <tr style="border-bottom-style: solid;"> <td style="border-right-style: solid;">1</td> <td>invalid command line arguments</td> </tr> <tr> <td style="border-right-style: solid;">2</td> <td>invalid input in interactive mode</td> </tr>
</table> <h2>REPORTING BUGS</h2>
<p>Report bugs at &lt;&lt;http://sourceforge.net/p/lensfun/bugs/&gt;&gt;.</p> <h2>COPYRIGHT</h2>
<p>Lensfun is Copyright © 2007 Andrew Zabolotny</p>
<p>License of the code: GNU Lesser General Public License, version 3</p>
<p>License of the database: Creative Commons Attribution-Share Alike 3.0 license</p> <h2>SEE ALSO</h2>
<p>lensfun-update-data(1)</p> <h2>Author</h2>
<p>This manual page was written by Torsten Bronger &lt;bronger@physik.rwth-aachen.de&gt;</p>
