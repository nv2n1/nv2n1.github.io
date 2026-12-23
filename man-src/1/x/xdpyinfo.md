---

title: "xdpyinfo(1)"
name: "xdpyinfo"
section: "1"
letter: "x"
url: "/docs/linux/man/1-xdpyinfo/"
description: "xdpyinfo – display information utility for X"
---

<p>xdpyinfo – display information utility for X</p> <h2>SYNOPSIS</h2>
<pre><code>xdpyinfo [-display displayname] [-queryExtensions]
    [-ext extension-name] [-version]</code></pre><h2>DESCRIPTION</h2>
<p><i>Xdpyinfo</i> is a utility for displaying information about an X server. It is used to examine the capabilities of a server, the predefined values for various parameters used in communicating between clients and the server, and the different types of screens and visuals that are available.</p>
<p>By default, numeric information (opcode, base event, base error) about protocol extensions is not displayed. This information can be obtained with the <b>-queryExtensions</b> option. Use of this option on servers that dynamically load extensions will likely cause all possible extensions to be loaded, which can be slow and can consume significant server resources.</p>
<p>Detailed information about a particular extension is displayed with the <b>-ext</b> <i>extensionName</i> option. If <i>extensionName</i> is <b>all</b>, information about all extensions supported by both <i>xdpyinfo</i> and the server is displayed.</p>
<p>If <b>-version</b> is specified, xdpyinfo prints its version and exits, without contacting the X server.</p> <h2>ENVIRONMENT</h2>
<dl> 
<dt><b>DISPLAY</b></dt> 
<dd>To get the default host, display number, and screen.</dd>
</dl> <h2>SEE ALSO</h2>
<p><i><a href="/docs/linux/man/7-x/">X</a></i>(7), <i><a href="/docs/linux/man/1-xprop/">xprop</a></i>(1), <i><a href="/docs/linux/man/1-xrdb/">xrdb</a></i>(1), <i><a href="/docs/linux/man/1-xwininfo/">xwininfo</a></i>(1), <i><a href="/docs/linux/man/1-xrandr/">xrandr</a></i>(1), <i><a href="/docs/linux/man/1-xdriinfo/">xdriinfo</a></i>(1), <i><a href="/docs/linux/man/1-xvinfo/">xvinfo</a></i>(1), <i><a href="/docs/linux/man/1-glxinfo/">glxinfo</a></i>(1)</p> <h2>AUTHOR</h2>
<p>Jim Fulton, MIT X Consortium <br/> Support for the XFree86-VidModeExtension, XFree86-DGA, XFree86-Misc, and XKB extensions added by Joe Moss</p>
