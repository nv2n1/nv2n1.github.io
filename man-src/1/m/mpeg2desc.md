---

title: "mpeg2desc(1)"
name: "mpeg2desc"
section: "1"
letter: "m"
url: "/docs/linux/man/1-mpeg2desc/"
description: "mpeg2desc – multiplex audio/video streams"
---

<p>mpeg2desc – multiplex audio/video streams</p> <h2>SYNOPSIS</h2>
<pre><code>mpeg2desc [ -a stream ] [ -v stream ] [ -o FILE ] [ -s ] [ -m ] [ -h ] [ &lt; movie.mpg ... ]</code></pre><h2>DESCRIPTION</h2>
<p><b>mpeg2desc</b> multiplexes audio and video streams</p> <h2>OPTIONS</h2>
<dl> 
<dt><b>-a </b><i>stream</i><b></b></dt> 
<dd>Output audio <i>stream</i> (0 .. 31) to stdout</dd> 
<dt><b>-v </b><i>stream</i><b></b></dt> 
<dd>Output video <i>stream</i> (0 .. 15) to stdout</dd> 
<dt><b>-o </b><i>FILE</i><b></b></dt> 
<dd>output the previous stream to <i>FILE</i> instead of stdout</dd> 
<dt><b>-s</b></dt> 
<dd>skip to first valid header -- ensures mplex can handle output</dd> 
<dt><b>-m</b></dt> 
<dd>output mplex offset to stdout</dd> 
<dt><b>-u</b></dt> 
<dd>do not output messages about unrecognized headers</dd> 
<dt><b>-h</b></dt> 
<dd>show short help</dd>
</dl> <h2>USAGE</h2>
<p><b>mpeg2desc</b> mpeg2desc [options] &lt; movie.mpg</p> <h2>CAVEATS</h2>
<p>None.</p> <h2>BUGS</h2>
<p>None.</p> <h2>AUTHOR</h2>
<p>MarcLeemanThis manual page was written by Marc Leeman &lt;marc.leeman@gmail.com&gt;, for the Debian GNU/Linux system (but may be used by others).</p>
