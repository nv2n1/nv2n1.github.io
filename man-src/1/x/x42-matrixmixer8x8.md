---
title: "x42-matrixmixer8x8(1)"
name: "x42-matrixmixer8x8"
section: "1"
letter: "x"
url: "/docs/linux/man/1-x42-matrixmixer8x8/"
description: "x42-matrixmixer8x8 – JACK Matrix Mixer"
---

<p>x42-matrixmixer8x8 – JACK Matrix Mixer</p> <h2>SYNOPSIS</h2>
<pre><code>x42-matrixmixer8x8 [ OPTIONS ]</code></pre><h2>DESCRIPTION</h2>
<p>x42-matrixmixer8x8 - JACK Matrix Mixer 8x8</p>
<p>This is a standalone JACK application of the LV2 plugin: &quot;Matrix Mixer 8x8&quot;.</p>
<p>Usage: All control elements are operated in using the mouse:</p>
<dl> 
<dt>Click+Drag</dt> 
<dd>left/down: decrease, right/up: increase value. Hold the Ctrl key to increase sensitivity.</dd> 
<dt>Shift+Click</dt> 
<dd>reset to default value</dd> 
<dt>Scroll-wheel</dt> 
<dd>up/down by 1 step (smallest possible adjustment for given setting). Rapid continuous scrolling increases the step-size.</dd>
</dl>
<p>The application can be closed by sending a SIGTERM (CTRL+C) on the command-line of by closing the window.</p> <h2>OPTIONS</h2>
<dl> 
<dt><b>-h</b>, <b>--help</b></dt> 
<dd>Display this help and exit</dd> 
<dt><b>-j</b>, <b>--jack-name</b> &lt;name&gt;</dt> 
<dd>Set the JACK client name (defaults to plugin-name)</dd> 
<dt><b>-G</b>, <b>--nogui</b></dt> 
<dd>run headless, useful for OSC remote ctrl.</dd> 
<dt><b>-O</b> &lt;port&gt;, <b>--osc</b> &lt;port&gt;</dt> 
<dd>Listen for OSC messages on the given UDP port</dd> 
<dt><b>-p</b> &lt;idx&gt;:&lt;val&gt;, <b>--port</b> &lt;idx&gt;:&lt;val&gt;</dt> 
<dd>Set initial value for given control port</dd> 
<dt><b>-P</b>, <b>--portlist</b></dt> 
<dd>Print control port list on startup</dd> 
<dt><b>--osc-doc</b></dt> 
<dd>Print available OSC commands and exit</dd> 
<dt><b>-V</b>, <b>--version</b></dt> 
<dd>Print version information and exit</dd>
</dl>
<p>See also: &lt;http://gareus.org/oss/lv2/matrixmixer#i8o8&gt; Website: &lt;http://x42-plugins.com/&gt;</p> <h2>COPYRIGHT</h2>
<p>Copyright © GPL 2013-2019 Robin Gareus &lt;robin@gareus.org&gt; <br/> This is free software; see the source for copying conditions. There is NO warranty; not even for MERCHANTABILITY or FITNESS FOR A PARTICULAR PURPOSE.</p>
