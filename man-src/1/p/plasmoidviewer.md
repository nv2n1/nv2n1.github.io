---
title: "plasmoidviewer(1)"
name: "plasmoidviewer"
section: "1"
letter: "p"
url: "/docs/linux/man/1-plasmoidviewer/"
description: "plasmoidviewer – Run Plasma widgets in their own window"
---

<p>plasmoidviewer – Run Plasma widgets in their own window</p> <h2>SYNOPSIS</h2>
<pre><code>plasmoidviewer [-v, --version] [-c, --containmentname] [-a, --appletname] [-f, --formfactorname] [-l, --locationname] [-x, --xPositionxPosition] [-y, --yPositionyPosition] [-s, --sizewidthXheight] [-p, --pixmapcachesize] [-t, --themename] [-h, --help] [args]</code></pre><h2>DESCRIPTION</h2>
<p><b>plasmoidviewer</b> is a graphical tool allowing developers to test Plasma applets.</p>
<p>Only installed applets will be found. <b>kbuildsycoca5</b> may need to be run for newly-installed applets to be found.</p> <h2>OPTIONS</h2>
<p><b>-v, --version</b></p>
<p>Displays version information.</p>
<p><b>-c, --containment </b><b></b><i>name</i></p>
<p>The name of the containment plugin.</p>
<p><b>-a, --applet </b><b></b><i>name</i></p>
<p>The name of the applet plugin.</p>
<p><b>-f, --formfactor </b><b></b><i>name</i></p>
<p>The formfactor to use (horizontal, vertical, mediacenter, planar or application).</p>
<p><b>-l, --location </b><b></b><i>name</i></p>
<p>The location constraint to start the Containment with (floating, desktop, fullscreen, topedge, bottomedge, leftedge, rightedge).</p>
<p><b>-x, --xPosition </b><b></b><i>xPosition</i></p>
<p>Set the x position of the plasmoidviewer on the Plasma desktop.</p>
<p><b>-y, --yPosition </b><b></b><i>yPosition</i></p>
<p>Set the y position of the plasmoidviewer on the Plasma desktop.</p>
<p><b>-s, --size </b><b></b><i>widthXheight</i></p>
<p>Set the window size of the plasmoidview.</p>
<p><b>-p, --pixmapcache </b><b></b><i>size</i></p>
<p>The size in KB to set the pixmap cache to.</p>
<p><b>-t, --theme </b><b></b><i>name</i></p>
<p>The name of the theme which the shell will use.</p>
<p><b>-h, --help</b></p>
<p>Displays this help.</p>
<p><b></b><i>args</i></p>
<p>Data that should be passed to the applet as 'externalData' event.</p> <h2>SEE ALSO</h2>
<p>More detailed user documentation is available from <b>help:/plasma-desktop</b> (either enter this URL into Konqueror, or run <b></b><b>khelpcenter</b><b> </b><b></b><i>help:/plasma-desktop</i>).</p> <h2>AUTHORS</h2>
<p><b>plasmoidviewer</b> was written by Aaron Seigo &lt;aseigo@kde.org&gt;.</p>
