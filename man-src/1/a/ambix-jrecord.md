---
title: "ambix-jrecord(1)"
name: "ambix-jrecord"
section: "1"
letter: "a"
url: "/docs/linux/man/1-ambix-jrecord/"
description: "ambix-jrecord – AMBIsonics eXchange utility"
---

<p>ambix-jrecord – AMBIsonics eXchange utility</p> <h2>SYNOPSIS</h2>
<pre><code>ambix-jrecord [ options ] sound-file</code></pre><h2>DESCRIPTION</h2>
<p>Record an ambix file via JACK</p> <h2>OPTIONS</h2>
<p><b>-O</b> N : ambisonics order (default=1).</p>
<p><b>-X</b> s : sound-file holding adaptor matrix matrix to reconstruct full ambisonics set (forces AMBIX_EXTENDED format).</p>
<p><b>-x</b> N : Number of non-ambisonics ('extra') channels (forces AMBIX_EXTENDED format).</p>
<p><b>-b</b> N : Ring buffer size in frames (default=4096).</p>
<p><b>-m</b> N : Minimal disk read size in frames (default=32).</p>
<p><b>-t</b> N : Set a timer to record for N seconds (default=-1).</p>
<p><b>-V</b> : Print version information.</p>
<p><b>-h</b> : Print this help.</p> <h2>REPORTING BUGS</h2>
<p>Report bugs to: https://git.iem.at/ambisonics/libambix</p>
<p>Home page: http://ambisonics.iem.at/xchange/format</p>
