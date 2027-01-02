---
title: "mb-applet-launcher(1)"
name: "mb-applet-launcher"
section: "1"
letter: "m"
url: "/docs/linux/man/1-mb-applet-launcher/"
description: "mb-applet-launcher – an application launcher panel applet"
---

<p>mb-applet-launcher – an application launcher panel applet</p> <h2>SYNOPSIS</h2>
<pre><code>mb-applet-launcher [options] [action] image_file application</code></pre><h2>DESCRIPTION</h2>
<p><b>mb-applet-launcher</b> is a panel applet which can be used to start a given application. The applet displays the PNG or XPM file given on the command line as an icon, and when the user clicks on the icon the application is started.</p>
<p>Matchbox is a base environment for the X Window System running on non-desktop embedded platforms such as handhelds, set-top boxes, kiosks and anything else for which screen space, input mechanisms or system resources are limited.</p> <h2>OPTIONS</h2>
<dl> 
<dt><b>-display </b><i>display</i></dt> 
<dd>X display to connect to</dd> 
<dt><b>--title </b><i>title</i></dt> 
 
<dt><b>--no-animation</b></dt> 
<dd>Disable any animations</dd> 
<dt><b>--start, -s</b></dt> 
<dd>Start application immediately</dd> 
<dt>The default action is to iconize/uniconize the selected application. Other actions can be specified as command-line options:</dt> 
 
<dt><b>--kill, -k</b></dt> 
<dd>Destroy the application</dd> 
<dt><b>--respawn, -l</b></dt> 
<dd>Respawn multiple instances of the application</dd> 
<dt><b>--message, -m</b></dt> 
<dd>Display output from the application as a message from the panel</dd> 
<dt>Alternatively, a valid .desktop file can be given:</dt> 
 
<dt><b>--desktop </b><i>.desktop_file</i></dt> 
<dd>Any actions given with this option will have no effect. Similar behaviour can be achieved by including a `SingleInstance=True' key pair in the .desktop file.</dd>
</dl> <h2>AUTHOR</h2>
<p><b>mb-applet-launcher</b> was written by Matthew Allum &lt;mallum@o-hand.com&gt;.</p>
