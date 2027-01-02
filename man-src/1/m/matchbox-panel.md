---
title: "matchbox-panel(1)"
name: "matchbox-panel"
section: "1"
letter: "m"
url: "/docs/linux/man/1-matchbox-panel/"
description: "matchbox-panel – a desktop panel for resource-limited systems"
---

<p>matchbox-panel – a desktop panel for resource-limited systems</p> <h2>SYNOPSIS</h2>
<pre><code>matchbox-panel [options]</code></pre><h2>DESCRIPTION</h2>
<p><b>matchbox-panel</b> is a desktop panel, which can hold small `applets' such as a clock, system monitor and wireless monitor.</p>
<p>Matchbox is a base environment for the X Window System running on non-desktop embedded platforms such as handhelds, set-top boxes, kiosks and anything else for which screen space, input mechanisms or system resources are limited.</p> <h2>OPTIONS</h2>
<dl> 
<dt><b>-display </b><i>display</i></dt> 
<dd>X display to connect to</dd> 
<dt><b>-geometry </b><i>geometry</i></dt> 
<dd>Use <b>--size</b>/<b>--orientation</b> instead</dd> 
<dt><b>--id </b><i>int</i></dt> 
<dd>Panel number</dd> 
<dt><b>--size </b><i>int</i><b>, -s </b><i>int</i></dt> 
<dd>Width/height of panel in pixels</dd> 
<dt><b>--orientation </b><i>north|east|south|west</i></dt> 
 
<dt><b>--default-apps </b><i>app list</i><b>, -da </b><i>app list</i></dt> 
<dd>Comma-separated list of apps to add to a panel when no session starts</dd> 
<dt><b>--margin-start </b><i>+int</i></dt> 
<dd>Initial app offset in pixels (panel start)</dd> 
<dt><b>--margin-end </b><i>+int</i></dt> 
<dd>Initial app offset in pixels (panel end)</dd> 
<dt><b>--titlebar</b></dt> 
<dd>Request panel in titlebar</dd> 
<dt><b>--no-session, -ns</b></dt> 
<dd>Disable automatic session saving</dd> 
<dt><b>--no-menu, -nm</b></dt> 
<dd>Disable popup menu</dd> 
<dt><b>--no-flip, -nf</b></dt> 
<dd>Disable automatic panel rotation when display is rotated</dd> 
<dt><b>--overide-bubbles, -o</b></dt> 
<dd>Set override-redirect attribute on popup information windows</dd> 
<dt><b>--help</b></dt> 
<dd>help  </dd>
</dl> <h2>AUTHOR</h2>
<p><b>matchbox-panel</b> was written by Matthew Allum &lt;mallum@o-hand.com&gt;.</p>
