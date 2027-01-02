---
title: "render_speedtest(1)"
name: "render_speedtest"
section: "1"
letter: "r"
url: "/docs/linux/man/1-render_speedtest/"
description: "render_speedtest – Benchmark tile rendering with renderd."
---

<p>render_speedtest – Benchmark tile rendering with renderd.</p>
 <h2>SYNOPSIS</h2>
<pre><code>render_speedtest [options]</code></pre><h2>DESCRIPTION</h2>
<p>This manual page documents briefly the <b>render_speedtest</b> command.</p>
<p><b>render_speedtest</b> renders a bunch of tiles at various zoom levels to benchmark the speed of the rendering.</p> <h2>OPTIONS</h2>
<p>These programs follow the usual GNU command line syntax, with long options starting with two dashes (`-'). A summary of options is included below.</p>
<dl> 
<dt><b>-s</b>|--socket=SOCKET|HOSTNAME:PORT</dt> 
<dd>Specify the location of the renderd socket or hostname and port to connect to.</dd> 
<dt><b>-m</b>|--map=MAP</dt> 
<dd>Specify the rendering style to test. The default is &quot;default&quot;</dd> 
<dt><b>-n</b>|--num-threads=N</dt> 
<dd>The number of parallel request threads (default 1).</dd> 
<dt><b>-z</b>|--min-zoom=ZOOM</dt> 
<dd>Only render tiles greater or equal to this zoom level (default is 0).</dd> 
<dt><b>-Z</b>|--max-zoom=ZOOM</dt> 
<dd>Only render tiles less than or equal to this zoom level (default is 20).</dd> 
<dt><b>-h</b>|--help</dt> 
<dd>Print out a help text for render_speedtest</dd> 
<dt><b>-V</b>|--version</dt> 
<dd>Print out the version number for render_speedtest</dd>
</dl> <h2>SEE ALSO</h2>
<p><b>renderd(1)</b></p>
 <h2>AUTHOR</h2>
<p>render_speedtest was written by Jon Burgess and other OpenStreetMap project members.</p>
<p>This manual page was written by OpenStreetMap authors.</p>
