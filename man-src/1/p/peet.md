---
title: "peet(1)"
name: "peet"
section: "1"
letter: "p"
url: "/docs/linux/man/1-peet/"
description: "peet – piped reverse tee: read from many file descriptors and copy to one"
---

<p>peet – piped reverse tee: read from many file descriptors and copy to one</p> <h2>SYNOPSIS</h2>
<pre><code>peet [-h] [-b size] [-w outfd] infd1 [infd2 ...]</code></pre><h2>DESCRIPTION</h2>
<p><b>peet</b> reads from many file descriptors and copies everything to one file descriptor. If no file descriptor is given ('-w' option), 1 (stdout) is used.</p>
<p><b>peet</b> without the -b option reads the data which is available on each fd and writes it out to the output file descriptor. For each input fd one read is executed. This reads maximum 4096 bytes at once. For each read one write is executed. This means that the output data might be scattered randomly between the different input streams.</p>
<p>When the -b option is specified, the number is seen as bytes in a block. A write is executed only of complete blocks on the input buffer.</p>
<p><b>peet</b> can be used with <b>pipexec(1)</b> to de-multiplex text based output.</p> <h2>OPTIONS</h2>
<dl> 
<dt><b>-h</b></dt> 
<dd>print help and version information</dd> 
<dt><b>-b num</b></dt> 
<dd>Reads always num bytes before writing them.</dd> 
<dt><b>-w outfd</b></dt> 
<dd>use the given outfd as output file descriptor. If this option is not specified, 1 (stdout) is used.</dd>
</dl> <h2>EXAMPLES</h2>
<p>Read from stdin (fd 0), and file descriptors 9 and 11 and write to stdout.</p>
<pre>    peet 0 9 11</pre>
<p>Using pipexec(1): start two commands, both write their log to stdout and use one instance of rotatelogs(1) to write the logs to disk into a common log file: (The file descriptors 8 and 11 are chosen by random.)</p>
<pre>    pipexec [ CMD1 /usr/bin/cmd1 ] [ CMD2 /usr/bin/cmd2 ] \
      [ PEET /usr/bin/peet 8 11 ] \
      [ RLOGS /usr/bin/rotatelogs /var/log/%Y%m%d_cmd.log ] \
      &quot;{CMD1:1&gt;PEET:8}&quot; &quot;{CMD2:1&gt;PEET:11}&quot; \
      &quot;{PEET:1&gt;RLOGS:0}&quot;</pre> <h2>SEE ALSO</h2>
<p><b>pipexec(1),</b> <b>peet(1),</b> <b>rotatelogs(1),</b> <b><a href="/docs/linux/man/1-tee/">tee</a>(1)</b></p> <h2>AUTHOR</h2>
<p>Written by Andreas Florath (andreas@florath.net)</p> <h2>COPYRIGHT</h2>
<p>Copyright © 2015,2023 by Andreas Florath (andreas@florath.net). License GPLv2+: GNU GPL version 2 or later &lt;http://gnu.org/licenses/gpl.html&gt;.</p>
