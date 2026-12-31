---

title: "moggsplit(1)"
name: "moggsplit"
section: "1"
letter: "m"
url: "/docs/linux/man/1-moggsplit/"
description: "moggsplit – split Ogg logical streams"
---

<p>moggsplit - split Ogg logical streams</p> <h2>SYNOPSIS</h2>
<pre><code>moggsplit filename ...</code></pre><h2>DESCRIPTION</h2>
<p><b>moggsplit</b> splits a multiplexed Ogg stream into separate files. For example, it can separate an OGM into separate Ogg DivX and Ogg Vorbis streams, or a chained Ogg Vorbis file into two separate files.</p> <h2>OPTIONS</h2> <dl> 
<dt><b>--extension</b></dt> 
<dd>Use the supplied extension when generating new files; the default is <b>ogg</b>.</dd> 
<dt><b>--pattern</b></dt> 
<dd>Use the supplied pattern when generating new files. This is a Python keyword format string with three variables, <i>base</i> for the original file's base name, <i>stream</i> for the stream's serial number, and ext for the extension give by <b>--extension</b>. <p>The default is <b>%(base)s-%(stream)d.%(ext)s</b>.</p> </dd> 
<dt><b>--m3u</b></dt> 
<dd>Generate an m3u playlist along with the newly generated files. Useful for large chained Oggs.</dd>
</dl><h2>AUTHOR</h2>
<p>Joe Wreschnig</p>
