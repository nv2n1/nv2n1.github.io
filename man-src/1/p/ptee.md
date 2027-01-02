---
title: "ptee(1)"
name: "ptee"
section: "1"
letter: "p"
url: "/docs/linux/man/1-ptee/"
description: "ptee – piped tee: read from one file descriptor and copy to many"
---

<p>ptee – piped tee: read from one file descriptor and copy to many</p> <h2>SYNOPSIS</h2>
<pre><code>ptee [-h] [-r infd] outfd1 [outfd2 ...]</code></pre><h2>DESCRIPTION</h2>
<p><b>ptee</b> reads from one file descriptor (0 / stdin by default) and copies everything to all given output file descriptors. ptee is a piped version of <a href="/docs/linux/man/1-tee/">tee</a>(1).</p>
<p><b>ptee</b> can be used with <b>pipexec(1)</b> to fit the output of one command into many other commands.</p> <h2>OPTIONS</h2>
<dl> 
<dt><b>-h</b></dt> 
<dd>print help and version information</dd> 
<dt><b>-r infd</b></dt> 
<dd>use the given infd as input file descriptor. If this is not specified, 0 (stdin) is used.</dd>
</dl> <h2>EXAMPLES</h2>
<p>Duplicate all data from stdin to stdout, stderr and fd 7:</p>
<pre>    ptee 1 2 7</pre>
<p>The command</p>
<pre>    tee output.txt</pre>
<p>is equivalent to the shell command</p>
<pre>    ptee 5 5&gt;output.txt</pre>
<p>Using pipexec(1): count all files in the file system and additionally count only those that have a uppercase 'A' in their name. The file system will be scanned only once. No temporary files are generated.</p>
<pre>    pipexec [ LS /bin/ls -R / ] [ PTEE /usr/bin/ptee 3 4 ] \
      [ WC1 /usr/bin/wc -l ] [ GREP /bin/grep A ] \
      [ WC2 /usr/bin/wc -l ] &quot;{LS:1&gt;PTEE:0}&quot; &quot;{PTEE:3&gt;WC1:0}&quot; \
      &quot;{PTEE:4&gt;GREP:0}&quot; &quot;{GREP:1&gt;WC2:0}&quot;</pre> <h2>SEE ALSO</h2>
<p><b>pipexec(1),</b> <b>peet(1),</b> <b><a href="/docs/linux/man/1-tee/">tee</a>(1)</b></p> <h2>AUTHOR</h2>
<p>Written by Andreas Florath (andreas@florath.net)</p> <h2>COPYRIGHT</h2>
<p>Copyright © 2015 by Andreas Florath (andreas@florath.net). License GPLv2+: GNU GPL version 2 or later &lt;http://gnu.org/licenses/gpl.html&gt;.</p>
