---
title: "x42-scope(1)"
name: "x42-scope"
section: "1"
letter: "x"
url: "/docs/linux/man/1-x42-scope/"
description: "x42-scope – JACK/LV2 Oscilloscope"
---

<p>x42-scope – JACK/LV2 Oscilloscope</p> <h2>SYNOPSIS</h2>
<pre><code>x42-scope</code></pre><h2>DESCRIPTION</h2>
<p>x42-scope is a four channel oscilloscope for use with the JACK Audio Connection Kit.</p>
<p>It is equivalent to using the 'http://gareus.org/oss/lv2/sisco#4chan' LV2 plugin except that it is a standalone version, not depending on any LV2-host.</p>
<p>x42-scope/SiSco implements a classic oscilloscope display with time on the X-axis and signal level on the Y-axis. The minimum time-scale is 50 micro-seconds per grid, yielding a maximum resolution of 960kHz at 48SPS.</p> <h2>USAGE</h2>
<p>x42-scope takes no options. It can be closed by sending a SIGTERM (CTRL+C) on the command-line of by closing the window. All control elements are operated in using the mouse:</p>
<dl> 
<dt><b>Click+Drag</b></dt> 
<dd>left/down: decrease, right/up: increase value. Hold the Ctrl key to increase sensitivity.</dd> 
<dt><b>Shift+Click</b></dt> 
<dd>reset to default value</dd> 
<dt><b>Scroll-wheel</b></dt> 
<dd>up/down by 1 step (smallest possible adjustment for given setting). Rapid continuous scrolling increases the step-size.</dd>
</dl>
<p>Detailed documentation of operational can be found at http://x42.github.io/sisco.lv2/</p> <h2>REPORTING BUGS</h2>
<p>Report bugs to Robin Gareus &lt;robin@gareus.org&gt; <br/> Issue Tracker: https://github.com/x42/sisco.lv2/issues</p> <h2>COPYRIGHT</h2>
<p>Copyright © GPL 2013 Robin Gareus &lt;robin@gareus.org&gt;</p>
