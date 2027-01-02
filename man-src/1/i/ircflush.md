---
title: "ircflush(1)"
name: "ircflush"
section: "1"
letter: "i"
url: "/docs/linux/man/1-ircflush/"
description: "ircflush – a little program that tricks another program in to line buffering its output"
---

<p>ircflush – a little program that tricks another program in to line buffering its output</p> <h2>SYNOPSIS</h2>
<pre><code>ircflush [program] [argumentstoprogram</code></pre><h2>DESCRIPTION</h2>
<p>What's the deal here? Well, it's like this. First we find an open tty/pty pair. Then we fork three processes. The first reads from stdin and sends the info to the master device. The next process reads from the master device and sends stuff to stdout. The last processes is the rest of the command line arguments exec'd. By doing all this, the exec'd process is fooled into flushing each line of output as it occurs.</p> <h2>OPTIONS</h2>
<dl> 
<dt><b>[ program ]</b></dt> 
 
<dt><b>[ arguments to program]</b></dt> 

</dl> <h2>AUTHOR</h2>
<pre>Michael Sandrof
</pre> <h2>SEE ALSO</h2>
<p><b>ircII</b>(1), <b>irc</b>(1)</p>
