---
title: "sockdown(1)"
name: "sockdown"
section: "1"
letter: "s"
url: "/docs/linux/man/1-sockdown/"
description: "sockdown – shutdown(2) a socket"
---

<p>sockdown – <a href="/docs/linux/man/2-shutdown/">shutdown</a>(2) a socket</p>
<p>netpipes 4.2</p>
 <h2>SYNOPSIS</h2>
<pre><code>sockdown [ fd [how] ]</code></pre><h2>DESCRIPTION</h2>
<p><b>sockdown</b> performs the <a href="/docs/linux/man/2-shutdown/">shutdown</a>(2) system call on one of its file descriptors specified by <i>fd</i>. The possible values for <i>how</i> are</p>

<table style="border-style: solid;"> <tr style="border-left-style: solid;"> <td style="border-right-style: solid;">writeonly</td> <td style="border-right-style: solid;">convert to write-only file descriptor</td> </tr> <tr style="border-left-style: solid;"> <td style="border-right-style: solid;">0</td> <td style="border-right-style: solid;">convert to write-only file descriptor</td> </tr> <tr style="border-left-style: solid;"> <td style="border-right-style: solid;">writeonly</td> <td style="border-right-style: solid;">symbolic for same as above</td> </tr> <tr style="border-left-style: solid;"> <td style="border-right-style: solid;">1</td> <td style="border-right-style: solid;">convert to read-only file descriptor</td> </tr> <tr style="border-left-style: solid;"> <td style="border-right-style: solid;">readonly</td> <td style="border-right-style: solid;">symbolic for same as above</td> </tr> <tr style="border-left-style: solid;"> <td style="border-right-style: solid;">2</td> <td style="border-right-style: solid;">complete shutdown. no more reads or writes are allowed</td> </tr> <tr style="border-left-style: solid;"> <td style="border-right-style: solid;">totally</td> <td style="border-right-style: solid;">symbolic for same as above</td> </tr>
</table>

<p>The default <i>fd</i> is 1 (stdout) and the default <i>how</i> is 1.</p>
 <h2>EXAMPLES</h2>
<p>Imagine you have a machine that can perform a service (in this case conversion from ASCII to fancy postscript) :</p>

<pre>server$ faucet 3000 --in --out enscript -2rGhp -</pre>
<p>You may then connect to it with a hose. However, the first example enters deadlock :</p>

<pre>client$ hose server 3000 -in -out \
	sh -c &quot; cat blah.txt &amp; cat &gt; blah.ps &quot;</pre>
<p>The enscript blocks waiting for input from the socket because not all of the client processes have exited. While the cat blah.txt is finished, the cat &gt; blah.ps is not, and will not be finished until the remote enscript process finishes writing. The enscript process will not finish writing until it is finished reading, but that client-&gt;server half of the socket is still open and will not be closed until all the client processes are done. The result is deadlock.</p>
<p>So, we use sockdown to close half of the pipe</p>

<pre>client$ hose server 3000 -in -out \
	sh -c &quot; ( cat blah.txt ; sockdown ) &amp; cat &gt; blah.ps &quot;</pre>
<p>This way when the cat blah.txt is done, half of the socket is shut down and the remote enscript process runs out of input, causing it to flush its output and exit, so eventually the whole mess finishes cleanly.</p>
<p>Note: the &amp; on the hose is necessary to prevent another deadlock. If we simply used the ; to serialize the two cat processes it is possible that the enscript would fill up its write buffer before the first cat was done causing both processes to block and preventing the second cat from draining the pipe.</p>
<p>Of course, that idiomatic usage of hose is so useful that it is a special form:</p>

<pre>client$ hose server 3000 -slave &lt; blah.txt &gt; blah.ps</pre>
<p>Ian Stirling &lt;root@mauve.demon.co.uk&gt; informs me that <b>sockdown</b> can be used in Linux's /proc/<i>pid</i>/fd/ directories to tear down hung network connections. I have since used this myself on a wedged MOMspider. To try this, you have to know the PID of the program and the file descriptor of the wedged socket (can sometimes be found by running <b>strace</b> and see if the program is stuck in a <a href="/docs/linux/man/2-read/">read</a>(2) system call). If the PID is 991 and the socket's descriptor is 5, you do this as root:</p>

<pre>bash# sockdown 1 2 &gt; /proc/991/fd/5</pre>
 <h2>ERRORS</h2>
<p><b>Socket operation on non-socket</b></p>
<p><b>Invalid argument (seen on Solaris)</b> The <i>fd</i> you specified does not refer to a socket. This happens when you run sockdown by itself (it is unlikely that any of the file descriptors attached to an interactive shell are actually sockets) or if you goof up your faucet/hose command and forgot to <a href="/docs/linux/man/2-dup/">dup</a>(2) one of your descriptors.</p>
<p><b>Bad file number</b> You gave it a bad file number for <i>fd</i>. If you have enough skill to actually generate this error, you probably know what is wrong.</p>
<p>If you encounter any other errors, clue me in.</p>
 <h2>SEE ALSO</h2>
<p>netpipes (1) faucet (1), hose (1), getpeername (1), socket (2), shutdown (2),</p>
 <h2>NOTES</h2>
<p>Any normal human would assume a program this simple has to be bug free, but I am an experienced programmer.</p>
<p>Just avoid doing anything funky like passing <b>sockdown</b> strings and it should serve you well. You should not have to pass it any arguments unless you are doing something fairly funky.</p>
<p>Perhaps I should ditch the <b>shutdown -a</b> semantics on hose since a <b>sockdown 1 2</b> would do the job.</p>
 <h2>CREDITS</h2>
<p>Ian Stirling &lt;root@mauve.demon.co.uk&gt;, for the idea of using this program in /proc on a Linux machine.</p>
 <h2>COPYRIGHT</h2>
<p>Copyright (C) 1995-1998 Robert Forsman</p>
<p>This program is free software; you can redistribute it and/or modify it under the terms of the GNU General Public License as published by the Free Software Foundation; either version 2 of the License, or (at your option) any later version.</p>
<p>This program is distributed in the hope that it will be useful, but WITHOUT ANY WARRANTY; without even the implied warranty of MERCHANTABILITY or FITNESS FOR A PARTICULAR PURPOSE. See the GNU General Public License for more details.</p>
<p>You should have received a copy of the GNU General Public License along with this program; if not, write to the Free Software Foundation, Inc., 675 Mass Ave, Cambridge, MA 02139, USA.</p>
 <h2>AUTHOR</h2>
<p>Robert Forsman <br/> thoth@purplefrog.com <br/> Purple Frog Software <br/> http://web.purplefrog.com/~thoth/</p>
