---
title: "hose(1)"
name: "hose"
section: "1"
letter: "h"
url: "/docs/linux/man/1-hose/"
description: "hose – the client end of a BSD network pipe"
---

<p>hose – the client end of a BSD network pipe</p>
<p>netpipes 4.2</p>
 <h2>SYNOPSIS</h2>
<pre><code>hose hostname port (--in|--out|--err|--fd n|--slave|--netslave|--netslave1|--netslave2) [--verbose] [--unix] [--localport port] [--localhost addr] [--retry n] [--delay n] [--shutdown [r|w][a] ] [--noreuseaddr] [-[i][o][e][#3[,4[,5...]]][s][v][u]] [-p local-port] [-h local-host] command args</code></pre><h2>DESCRIPTION</h2>
<p><b>hose</b> attempts to provide the functionality of pipes over the network. It behaves as the client end of a server-client connection. When used with <b>faucet(1)</b> it can function as a replacement for</p>

<pre>tar -cf - . | rsh other &quot;cd destdir; tar -xf -&quot;</pre>
<p><b>faucet</b> and <b>hose</b> are especially useful when you don't have easy non-interactive access to the destination machine.</p>
 <h2>OPTIONS</h2>
<p><b>hose</b> creates a BSD socket and, if the <b>--localport</b> option is used, binds it to the port number (or service name) specified immediately afterwards. If <b>--localhost</b> is also specified then its argument is a local address to bind to. ( <b>--localhost</b> is only useful on machines with multiple IP addresses.)</p>
<p><b>hose</b> then tries to connect to the foreign machine <i>hostname</i> with foreign port <i>port.</i></p>
<p>If successful <b>hose</b> redirects the socket to stdin, stdout, stderr, and/or arbitrary file descriptors according to the <b>--in --out --err --fd <i>n</i></b> flags. <b>hose</b> also automagically shuts down the unused half of the connection if only <b>--in</b> is specified or if only <b>--out</b> and/or <b>--err</b> are specified. See the <b>--shutdown</b> option for more information.</p>
<p><b>hose</b> then exec(2)s a <i>command</i> with <i>args</i>.</p>
<p>However, the <b>--slave</b> flag turns <b>hose</b> into a primitive sort of telnet. The <i>command</i> is ignored. Instead, <b>hose</b> goes into a loop where it copies bytes from stdin to the socket, and bytes from the socket to stdout. This is actually more useful than telnet because telnet tries to perform interpretation on the byte stream and generally gets in your way. <b>hose</b> just passes bytes without mucking with them.</p>
<p>The <b>--netslave*</b> options are variants on the <b>--slave</b> theme. Whereas <b>--slave</b> will continue to forward data in one direction even after the other has encountered EOF, <b>--netslave</b> variants are more aggressive in closing the entire socket. Before closing the socket, it attempts to flush any data already in its own buffer. <b>--slave</b> performs the <a href="/docs/linux/man/2-shutdown/">shutdown</a>(2) system call when it encounters EOF on one direction, but the <b>--netslave</b> variants don't because some network daemons are confused by it.</p>
<p><b>--netslave</b> closes down the connection when it encounters EOF in either direction.</p>
<p><b>--netslave1</b> closes down the connection when it encounters EOF while reading stdin. Any data unread on the socket will be ignored. If it merely encounters EOF on the socket, it will continue to read from stdin.</p>
<p><b>--netslave2</b> closes down the connection when it encounters EOF while reading from the socket. Any data unread on stdin will be ignored. If it merely encounters EOF on stdin, it will continue to read from the socket. This mode can be useful with some web servers.</p>
<p>The <b>--verbose</b> flag specifies that <b>hose</b> should print information about the host it connects to. This information includes the numeric host address, host names, and foreign port numbers.</p>
<p>The <b>--unix</b> flag specifies that the <i>port</i> is not an internet port number or service name, but instead it is a filename for a UNIX domain socket. This option may be simulated by using <b>-unix-</b> as the host name to connect to, or by renaming the <b>hose</b> program to <b>uhose</b>.</p>
<p><b>--retry</b> <i>n</i> allows the user to specify that <b>hose</b> should retry the <a href="/docs/linux/man/2-connect/">connect</a>(2) call for <i>n</i> times (or forever if <i>n</i> is negative). <b>--delay</b> <i>n</i> specifies how many seconds to delay between tries.</p>
<p><b>--shutdown</b> is used to control two behaviors. The first set is controlled by the `r' and `w' flags. If the `r' is present, then <b>hose</b> will close half the connection to make it a read-only socket. If the child tries to write, it will fail. If the remote connection tries to read, it will percieve the socket as closed. If instead the `w' is present, then <b>hose</b> will close the other half of the connection to make it a write-only socket. If the child tries to read, it will percieve the socket as closed. If the remote connection tries to write, it will fail. The default behavior is to leave both halves open, however the shutdown of half of the connection is automagically done by certain combinations of the <b>--in</b>, <b>--out</b>, and <b>--err</b> flags. To suppress their automagic behavior you can use (respectively) --fd 0, --fd 1, and --fd 2.</p>
<p>The other behavior is controlled by the `a' flag. If the `a' flag is present then <b>hose</b> will <a href="/docs/linux/man/2-fork/">fork</a>(2) before execcing the <i>command</i> and when the child exits it will perform a <a href="/docs/linux/man/2-shutdown/">shutdown</a>(2) with how=2. This closes both halves of the connection. This option is not necessary for most applications since the closing of the file descriptors is detected by the remote process, but some less sophisticated network devices (such as printers) require a <a href="/docs/linux/man/2-shutdown/">shutdown</a>(2) for proper operation. To make things perfectly clear, the list of acceptable arguments to the <b>--shutdown</b> option are `r', `w', `ra', `wa', `a'.</p>
<p>By default, <b>hose</b> performs a</p>

<p>which prevents the ``Address in use'' problem that ``plagued'' netpipes versions 4.0 and earlier. <b>--noreuseaddr</b> tells <b>hose</b> to skip that system call, and revert to pre-4.1 behavior. Without this call, the port is not always available for immediate reuse after the <b>hose</b> exits.</p>
 <h2>SHORT FLAGS</h2>
<p>To reduce the typing requirements for arguments (and to pay homage to the age-old tradition of UNIX cryptotaxonomy) I have added some short forms of the flags. Here is a correspondence chart:</p>

<table style="border-style: solid;"> <tr style="border-left-style: solid;"> <td style="border-right-style: solid;">Short</td> <td style="border-right-style: solid;">Long</td> </tr> <tr style="border-left-style: solid;"> <td style="text-align: center; border-right-style: solid;"><b>i</b></td> <td style="border-right-style: solid;"><b>in</b></td> </tr> <tr style="border-left-style: solid;"> <td style="text-align: center; border-right-style: solid;"><b>o</b></td> <td style="border-right-style: solid;"><b>out</b></td> </tr> <tr style="border-left-style: solid;"> <td style="text-align: center; border-right-style: solid;"><b>e</b></td> <td style="border-right-style: solid;"><b>err</b></td> </tr> <tr style="border-left-style: solid;"> <td style="text-align: center; border-right-style: solid;"><b>#</b><i>n</i></td> <td style="border-right-style: solid;"><b>fd</b><i>n</i></td> </tr> <tr style="border-left-style: solid;"> <td style="text-align: center; border-right-style: solid;"><b>s</b></td> <td style="border-right-style: solid;"><b>slave</b></td> </tr> <tr style="border-left-style: solid;"> <td style="text-align: center; border-right-style: solid;"><b>v</b></td> <td style="border-right-style: solid;"><b>verbose</b></td> </tr> <tr style="border-left-style: solid;"> <td style="text-align: center; border-right-style: solid;"><b>q</b></td> <td style="border-right-style: solid;"><b>quiet</b></td> </tr> <tr style="border-left-style: solid;"> <td style="text-align: center; border-right-style: solid;"><b>u</b></td> <td style="border-right-style: solid;"><b>unix</b></td> </tr> <tr style="border-left-style: solid;"> <td style="text-align: center; border-right-style: solid;"><b>p</b></td> <td style="border-right-style: solid;"><b>localport</b></td> </tr> <tr style="border-left-style: solid;"> <td style="text-align: center; border-right-style: solid;"><b>h</b></td> <td style="border-right-style: solid;"><b>localhost</b></td> </tr>
</table>
<p>See faucet(1) for a more detailed discussion of short flags. Their behavior should be unsurprising. The flags that require separate arguments follow in the tradition of <a href="/docs/linux/man/1-tar/">tar</a>(1).</p>
 <h2>EXAMPLES</h2>
<p>This will connect to port 3000 on the machine reef and connect the socket to the stdin of a tar command.</p>

<pre>example$ hose reef 3000 --in tar -xf - .</pre>
<p>The command actually exec(2)ed by the <b>hose</b> program is</p>

<pre>tar -xf - .</pre>
<p>The <b>--in</b> option means that the input of the child process will have been redirected into the socket connected to reef.</p>
<p>This connects to a UNIX domain socket in the current directory</p>

<pre>example$ hose --unix- u-socket --in sh -c \
	&quot;unfunky.perl.script | dd of=sample.pgm&quot;</pre>
<p>The socket provides input to the sh command.</p>
 <h2>SEE ALSO</h2>
<p>netpipes (1), faucet (1), sockdown (1), getpeername (1), socket (2), bind (2), connect (2), shutdown (2), services (5), gethostbyaddr (3)</p>
 <h2>NOTES</h2>
<p>Doubtless there are bugs in this program, especially in the unix domain socket portions. I welcome problem reports and would like to make these programs as &quot;clean&quot; (no leftover files, sockets) as possible.</p>
<p>4.0 made the full-word arguments use -- like many GNU programs. They are still available with a single - for backward-compatibility.</p>
<p>3.1 added the single-character flags.</p>
<p>Release 2.3 added support for multi-homed hosts: hosts with multiple internet numbers (such as gateways). Before this faucet assumed that the first internet number that gethostbyname returned was the only one. <b>--foreignport</b> authentication was weakened by this inadequacy so I beefed up the algorithms. <b>--foreignport</b> will accept a connection from any of the internet numbers associated with the host name.</p>
 <h2>CREDITS</h2>
<p>Thanks to Steve Clift &lt;clift@ml.csiro.au&gt; for SGI (SysV) patches.</p>
<p>Many people complained about the old way of specifying the command. Thanks to whoever gave me the alternative which is now implemented. It is much better.</p>
<p>Thanks to Sten Drescher &lt;smd@hrt213.brooks.af.mil&gt; for the --retry and --delay patches and giving me the idea for the --shutdown option. Evidently some printer doesn't appreciate the socket being <a href="/docs/linux/man/2-close/">close</a>(2)d.</p>
<p>Randy Fischer &lt;fischer@ucet.ufl.edu&gt; finally prodded me into fixing the old lame non-handling of multi-homed host.</p>
 <h2>COPYRIGHT</h2>
<p>Copyright (C) 1992-98 Robert Forsman</p>
<p>This program is free software; you can redistribute it and/or modify it under the terms of the GNU General Public License as published by the Free Software Foundation; either version 2 of the License, or (at your option) any later version.</p>
<p>This program is distributed in the hope that it will be useful, but WITHOUT ANY WARRANTY; without even the implied warranty of MERCHANTABILITY or FITNESS FOR A PARTICULAR PURPOSE. See the GNU General Public License for more details.</p>
<p>You should have received a copy of the GNU General Public License along with this program; if not, write to the Free Software Foundation, Inc., 675 Mass Ave, Cambridge, MA 02139, USA.</p>
 <h2>AUTHOR</h2>
<p>Robert Forsman <br/> thoth@purplefrog.com <br/> Purple Frog Software <br/> http://web.purplefrog.com/~thoth/</p>
