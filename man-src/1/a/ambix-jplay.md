---
title: "ambix-jplay(1)"
name: "ambix-jplay"
section: "1"
letter: "a"
url: "/docs/linux/man/1-ambix-jplay/"
description: "ambix-jplay – AMBIsonics eXchange utility"
---

<p>ambix-jplay – AMBIsonics eXchange utility</p> <h2>SYNOPSIS</h2>
<pre><code>ambix-jplay [ options ] sound-file</code></pre><h2>DESCRIPTION</h2>
<p>Play back an ambix file via JACK</p> <h2>OPTIONS</h2>
<p><b>-b</b> N : Ring buffer size in frames (default=4096).</p>
<p><b>-c</b> N : ID of conversion algorithm (default=2, SRC_SINC_FASTEST).</p>
<p><b>-i</b> N : Initial disk seek in frames (default=0).</p>
<p><b>-m</b> N : Minimal disk read size in frames (default=32).</p>
<p><b>-q</b> N : Frames to request from ring buffer (default=64).</p>
<p><b>-r</b> N : Resampling ratio multiplier (default=1.0).</p>
<p><b>-t</b> : Jack transport awareness.</p>
<p><b>-V</b> : Print version information.</p>
<p><b>-h</b> : Print this help.</p> <h2>REPORTING BUGS</h2>
<p>Report bugs to: https://git.iem.at/ambisonics/libambix</p>
<p>Home page: http://ambisonics.iem.at/xchange/format</p>
