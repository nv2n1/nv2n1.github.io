---
title: "matchbox-remote(1)"
name: "matchbox-remote"
section: "1"
letter: "m"
url: "/docs/linux/man/1-matchbox-remote/"
description: "matchbox-remote – communicate with matchbox-window-manager process"
---

<p>matchbox-remote – communicate with matchbox-window-manager process</p> <h2>SYNOPSIS</h2>
<pre><code>matchbox-remote [options]</code></pre><h2>OPTIONS</h2>
<dl> 
<dt><b>-t</b> &lt;matchbox theme name&gt;</dt> 
<dd>Switch Matchbox theme</dd> 
<dt><b>-r</b></dt> 
<dd>Output current Matchbox theme</dd> 
<dt><b>-exit</b></dt> 
<dd>Request Matchbox to exit</dd> 
<dt><b>-next</b></dt> 
<dd>Page to next window</dd> 
<dt><b>-prev</b></dt> 
<dd>Page to previous window</dd>
</dl>
<p><b>-desktop</b> Toggle desktop visibility</p>
<dl> 
<dt><b>-menu</b></dt> 
<dd>Activate mb-applet-menu-launcher</dd> 
<dt><b>-panel-toggle</b> [panel id]</dt> 
<dd>Toggle panel visibility</dd> 
<dt><b>-input-toggle</b></dt> 
<dd>Toggle input method (requires input manager)</dd> 
<dt><b>-composite-toggle</b></dt> 
<dd>Toggle compositing engine (if enabled)</dd> 
<dt><b>-keys-reload</b></dt> 
<dd>Reload keyboard shortcut configuration (if enabled)</dd> 
<dt><b>-h</b></dt> 
<dd>Output help</dd>
</dl> <h2>DESCRIPTION</h2>
<p><b>matchbox-remote</b> connects to a running <b>matchbox-window-manager</b> process to get information about its state or send it instructions.</p>
<p><b>matchbox-window-manager</b> is a window manager for the X Window System running on non-desktop embedded platforms such as handhelds, set-top boxes, kiosks and anything else for which screen space, input mechanisms or system resources are limited.</p>

 <h2>AUTHOR</h2>
<p><b>matchbox-remote</b> was written by Matthew Allum &lt;mallum@o-hand.com&gt;.</p>
