---
title: "uulog(1)"
name: "uulog"
section: "1"
letter: "u"
url: "/docs/linux/man/1-uulog/"
description: "uulog – Display the UUCP log file."
---

<p>uulog – Display the UUCP log file.</p> <h2>SYNOPSIS</h2>
<pre><code>uulog [-n number] [-sf system] [-u user] [-DSF] [-I file] [-X debug]</code></pre><h2>DESCRIPTION</h2>
<p><i>Uulog</i> is a program that displays the log file for the Taylor UUCP service.</p> <h2>OPTIONS</h2>
<dl> 
<dt><b>-n</b>, <b>--lines</b> <i>number</i></dt> 
<dd>Show the given number of lines from the end of the log.</dd> 
<dt><b>-s</b>, <b>--system</b> <i>system</i></dt> 
<dd>Print entries for the named system.</dd> 
<dt><b>-f</b> <i>system</i>, <b>--follow</b>=<i>system</i></dt> 
<dd>Follow entries for the named system.</dd> 
<dt><b>-u</b>, <b>--user</b> <i>user</i></dt> 
<dd>Print entries for the named user.</dd> 
<dt><b>-F</b>, <b>--follow</b></dt> 
<dd>Follow entries for any system.</dd> 
<dt><b>-S</b>, <b>--statslog</b></dt> 
<dd>Show the statistics file.</dd> 
<dt><b>-D</b>, <b>--debuglog</b></dt> 
<dd>Show the debugging file.</dd> 
<dt><b>-X</b>, <b>--debug</b> <i>debug</i></dt> 
<dd>Set the debugging level.</dd> 
<dt><b>-I</b>, <b>--config</b> <i>file</i></dt> 
<dd>Set the configuration file to use.</dd> 
<dt><b>-v</b>, <b>--version</b></dt> 
<dd>Print the software version and exit.</dd> 
<dt><b>--help</b></dt> 
<dd>Print a help screen and exit.</dd>
</dl> <h2>BUGS</h2>
<p>According to comments in the source, this is a pretty bad implementation of uulog. It only takes a single -s and/or -u switch.</p> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/1-uucp/">uucp</a>(1)</b></p> <h2>AUTHOR</h2>
<p>This manual page is a quick write-up for Debian done by Kevin Kreamer &lt;kkreamer@etherhogz.org&gt;, by making a manpage out of <b>uulog</b> <i>--help</i>.</p>
