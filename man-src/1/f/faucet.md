---
title: "faucet(1)"
name: "faucet"
section: "1"
letter: "f"
url: "/docs/linux/man/1-faucet/"
description: "faucet – a fixture for a BSD network pipe"
---

<p>faucet – a fixture for a BSD network pipe</p>
<p>netpipes 4.2</p>
 <h2>SYNOPSIS</h2>
<pre><code>faucet port (--in|--out|--err|--fd n)+ [--once] [--verbose] [--quiet] [--unix] [--foreignhost addr] [--foreignport port] [--localhost addr] [--serial] [--daemon] [--shutdown (r|w) ] [--pidfile filename] [--noreuseaddr] [--backlog n] [-[i][o][e][#3[,4[,5...]]][v][1][q][u][d][s]] [-p foreign-port] [-h foreign-host] [-H local-host] command args</code></pre><h2>DESCRIPTION</h2>
<p><b>faucet</b> attempts to provide the functionality of pipes over the network. It behaves as the server end of a server-client connection. When used with <b>hose(1)</b> it can function as a replacement for</p>

<pre>tar -cf - . | rsh other &quot;cd destdir; tar -xf -&quot;</pre>
<p><b>faucet</b> and <b>hose</b> are especially useful when you don't have easy non-interactive access to the destination account (such as a root account where .rhosts are a bad idea).</p>
<p><b>faucet</b> creates a BSD socket, binds it to the <i>port</i> specified on the command line, and listens for connections.</p>
<p>Every time <b>faucet</b> gets a connection it exec(2)s <i>command</i> and its <i>args</i> with stdin, stdout, stderr, and/or arbitrary file descriptors redirected according to the <b>--in --out --err --fd</b> <i>n</i> flags. <b>faucet</b> also automagically shuts down the unused half of the connection if only <b>--in</b> is specified or if only <b>--out</b> and/or <b>--err</b> are specified. See the <b>--shutdown</b> option for more information.</p>
 <h2>OPTIONS</h2>
<p>If the <b>--once</b> flag is specified, <b>faucet</b> will exec(2) the <i>command</i> instead of <a href="/docs/linux/man/2-fork/">fork</a>(2)ing and exec(2)ing. <b>--once</b> means that the network pipe is only good for one shot.</p>
<p>The <b>--verbose</b> flag specifies that <b>faucet</b> should print information about connecting hosts. This information includes the numeric host address, host names, and foreign port numbers. The <b>--quiet</b> flag specifies that <b>faucet</b> should NOT print such info. <b>--quiet</b> is the default.</p>
<p>The <b>--unix</b> flag specifies that the <i>port</i> is not an internet port number or service name, but instead it is a file name for a UNIX domain socket.</p>
<p>The <b>--foreignhost</b> option specifies that faucet should reject all connections that do not come from the <i>host</i> machine. Similarly <b>--foreignport</b> specifies that faucet should reject all connections that are not bound on their local machine to the <i>port</i> argument. The above two options allow a crude form of authentication. Note that on UNIX systems only root can bind a socket to a port number below 1024.</p>
<p><b>Please</b> do not be fooled into thinking this makes faucet secure. There are ways to spoof IP numbers that have been known for years (but only publicized recently). I do think that this method is safe from DNS spoofs, but you probably should have <b>nospoof on</b> in /etc/host.conf anyway.</p>
<p><b>--localhost</b> specifies that the listening socket should be bound to a specific internet address on this host. This is only useful on hosts with several internet numbers.</p>
<p><b>--daemon</b> specifies that the faucet should disassociate from the controlling terminal once it has started listening on the socket. This is done using the setsid() system call. If you don't have setsid on your system, it uses the standard ``close all file descriptors, ioctl TIOCNOTTY, fork() and parent exit'' sequence.</p>
<p><b>--shutdown</b> is used to turn the (normally) bi-directional socket into a uni-directional one If the `r' is present, then <b>faucet</b> will close half the connection to make it a read-only socket. If we try to write, it will fail. If the remote connection tries to read, it will percieve the socket as closed. If instead the `w' is present, then <b>faucet</b> will close the other half of the connection to make it a write-only socket. If we try to read, we will percieve the socket as closed. If the remote connection tries to write, it will fail. The default behavior is to leave both halves open, however the shutdown of half of the connection is automagically done by certain combinations of the <b>--in</b>, <b>--out</b>, and <b>--err</b> flags. To suppress their automagic behavior you can use (respectively) --fd 0, --fd 1, and --fd 2.</p>
<p><b>--shutdown</b> may not be used with some internet servers (such as certain httpds) because they interpret the closing of one half of the connection as a close on the entire connection. This warning applies to <b>--in</b>, <b>--out</b>, and <b>--err</b>.</p>
<p><b>--serial</b> causes faucet to wait for one child to finish before accepting any more connections. Serialization is a very crude form of critical-section management.</p>
<p><b>--pidfile</b> <i>filename</i> commands <b>faucet</b> to write its process id into <i>filename</i>. This is useful when faucet is part of a larger system and a controlling process might want to kill the faucet. <b>--pidfile</b> functions properly when using the <b>--daemon </b> option.</p>
<p>By default, <b>faucet</b> performs a</p>

<pre>setsockopt(fd, SOL_SOCKET, SO_REUSEADDR...)</pre>
<p>which prevents the ``Address in use'' problem that ``plagued'' netpipes versions 4.0 and earlier. <b>--noreuseaddr</b> tells faucet to skip that system call, and revert to pre-4.1 behavior. Without this call, the socket is not always available for immediate reuse after the faucet exits.</p>
<p><b>--backlog</b> <i>n</i> allows you to specify the second parameter to the <a href="/docs/linux/man/2-listen/">listen</a>(2) system call. The default is 5.</p>
 <h2>SHORT FLAGS</h2>
<p>To reduce the typing requirements for arguments (and to pay homage to the age-old tradition of UNIX cryptotaxonomy) I have added some short forms of the flags. Here is a correspondence chart:</p>

<table style="border-style: solid;"> <tr style="border-left-style: solid;"> <td style="border-right-style: solid;">Short</td> <td style="border-right-style: solid;">Long</td> </tr> <tr style="border-left-style: solid;"> <td style="text-align: center; border-right-style: solid;"><b></b><b>i</b><b></b></td> <td style="border-right-style: solid;"><b></b><b>in</b><b></b></td> </tr> <tr style="border-left-style: solid;"> <td style="text-align: center; border-right-style: solid;"><b></b><b>o</b><b></b></td> <td style="border-right-style: solid;"><b></b><b>out</b><b></b></td> </tr> <tr style="border-left-style: solid;"> <td style="text-align: center; border-right-style: solid;"><b></b><b>e</b><b></b></td> <td style="border-right-style: solid;"><b></b><b>err</b><b></b></td> </tr> <tr style="border-left-style: solid;"> <td style="text-align: center; border-right-style: solid;"><b></b><b>#</b><b></b><i>n</i><b></b></td> <td style="border-right-style: solid;"><b></b><b>fd</b><b></b><i>n</i><b></b></td> </tr> <tr style="border-left-style: solid;"> <td style="text-align: center; border-right-style: solid;"><b></b><b>v</b><b></b></td> <td style="border-right-style: solid;"><b></b><b>verbose</b><b></b></td> </tr> <tr style="border-left-style: solid;"> <td style="text-align: center; border-right-style: solid;"><b></b><b>1</b><b></b></td> <td style="border-right-style: solid;"><b></b><b>once</b><b></b></td> </tr> <tr style="border-left-style: solid;"> <td style="text-align: center; border-right-style: solid;"><b></b><b>q</b><b></b></td> <td style="border-right-style: solid;"><b></b><b>quiet</b><b></b></td> </tr> <tr style="border-left-style: solid;"> <td style="text-align: center; border-right-style: solid;"><b></b><b>u</b><b></b></td> <td style="border-right-style: solid;"><b></b><b>unix</b><b></b></td> </tr> <tr style="border-left-style: solid;"> <td style="text-align: center; border-right-style: solid;"><b></b><b>d</b><b></b></td> <td style="border-right-style: solid;"><b></b><b>daemon</b><b></b></td> </tr> <tr style="border-left-style: solid;"> <td style="text-align: center; border-right-style: solid;"><b></b><b>s</b><b></b></td> <td style="border-right-style: solid;"><b></b><b>serial</b><b></b></td> </tr> <tr style="border-left-style: solid;"> <td style="text-align: center; border-right-style: solid;"><b></b><b>p</b><b></b></td> <td style="border-right-style: solid;"><b></b><b>foreignport</b><b></b></td> </tr> <tr style="border-left-style: solid;"> <td style="text-align: center; border-right-style: solid;"><b></b><b>h</b><b></b></td> <td style="border-right-style: solid;"><b></b><b>foreignhost</b><b></b></td> </tr> <tr style="border-left-style: solid;"> <td style="text-align: center; border-right-style: solid;"><b></b><b>H</b><b></b></td> <td style="border-right-style: solid;"><b></b><b>localhost</b><b></b></td> </tr>
</table>
<p>For example, the following command</p>

<pre>example$ faucet 3000 --out --verbose --once --foreignhost client echo blah</pre>
<p>could be written</p>

<pre>example$ faucet 3000 -ov1h client echo blah</pre>
<p>The <b>-p</b>, <b>-h</b>, and <b>-H</b> flags take an argument, but the flags may be grouped into one argument. They then grab the arguments they need from the command line in the order the flags appear.</p>

<pre>example$ faucet 3000 -hpHov1 client 2999 example-le2 echo blah</pre>
<p>Whereas each <b>--fd</b> word flag required an individual descriptor, the <b>-#</b> character flag can take multiple descriptors. The following are equivalent:</p>

<pre>example$ faucet 3000 --fd 0 --fd 1 --verbose --once echo blah
example$ faucet 3000 -#0,1v --once echo blah
example$ faucet 3000 -v1#0,1 echo blah
example$ faucet 3000 -#0,1v1 echo blah</pre>
<p>Note that you have to pay attention when using the <b>-#</b> character flag and the <b>-1</b> character flag in the same argument. Also, remember the special <a href="/docs/linux/man/2-shutdown/">shutdown</a>(2) semantics of <b>-in</b> and <b>-out</b>.</p>
 <h2>EXAMPLES</h2>
<p>This creates a TCP-IP socket on the local machine bound to port 3000.</p>

<pre>example$ faucet 3000 --out --verbose tar -cf - .</pre>
<p>Every time some process (from any machine) attempts to connect to port 3000 on this machine the <b>faucet</b> program will <a href="/docs/linux/man/2-fork/">fork</a>(2) a process and the child will exec(2) a</p>

<pre>tar -cf - .</pre>
<p>The <b>--out</b> option means that the output of the child process will have been redirected into the new socket retrieved by the <a href="/docs/linux/man/2-accept/">accept</a>(2) call. <b>--verbose</b> means that faucet will print information about each new connection.</p>
<p>This creates a UNIX domain socket in the current directory</p>

<pre>example$ faucet u-socket --out --err --once --unix csh -c \
	&quot;dd if=angio.pgm | funky.perl.script&quot; </pre>
<p>The <b>--out --err</b> option means that stdout and stderr will be redirected in the child process. The <b>--once</b> option means that the faucet will not <a href="/docs/linux/man/2-fork/">fork</a>(2), but exec(2) the process so that only the first process can connect to the u-socket before the faucet becomes unavailable.</p>
<p>This example listens on a socket until the first connection comes through. It then spawns a bidirectional copy that is similar to hose -slave.</p>

<pre>faucet 3000 -1v --fd 3 sh -c 'cat &lt;&amp;3 &amp; cat &gt;&amp;3 ; sockdown 3'</pre>
 <h2>SEE ALSO</h2>
<p>netpipes (1), hose (1), sockdown (1), getpeername (1), socket (2), bind (2), listen (2), accept (2), shutdown (2), services (5), gethostbyaddr (3)</p>
 <h2>BUGS</h2>
<p>There is a problem with almost every OS I have used faucet on. Ports are sometimes not recycled swiftly enough. If you kill one faucet and try to start another that wants to listen on the same port you will often see pre-4.1 faucets print the following warning over and over again:</p>

<pre>faucet: Address 3000 in use, sleeping 10.
faucet: Trying again . . .</pre>
<p>but you won't actually be able to <a href="/docs/linux/man/2-connect/">connect</a>(2) to that port (with <b>hose</b>(1), for example) because you'll get a ``connection refused''.</p>
<p>There was also an experimental Linux kernel that NEVER recycled ports (I quickly switched back to my old kernel).</p>
<p>I have been informed that this is a side-effect of the TCP specification and that I should use the SO_REUSEADDR option to work around it, so I do.</p>
 <h2>NOTES</h2>
<p>Doubtless there are bugs in this program, especially in the unix domain socket portions. I welcome problem reports and would like to make these programs as &quot;clean&quot; (no leftover files, sockets) as possible.</p>
<p>4.1 added <b>--backlog</b> and <b>--noreuseaddr</b>. <b>--noreuseaddr</b> reflects the fact that 4.1 also added the SO_REUSEADDR socket option as the default.</p>
<p>4.0 made the full-word arguments use -- like many GNU programs. They are still available with a single - for backward-compatibility.</p>
<p>3.1 added the single-character flags and the -pidfile option. It also switched to the <a href="/docs/linux/man/2-setsid/">setsid</a>(2) system call to detach itself from the process group for the -daemon flag. I've been hacking at UNIX for years, but there are still some things that I never really learned, and others that have been changing. I need to buy a book.</p>
<p>Release 2.3 added support for multi-homed hosts: hosts with multiple internet numbers (such as gateways). Before this faucet assumed that the first internet number that gethostbyname returned was the only one. <b>--foreignhost</b> authentication was weakened by this inadequacy so I beefed up the algorithms. <b>--foreignhost</b> will accept a connection from any of the internet numbers associated with the host name.</p>
 <h2>CREDITS</h2>
<p>Thanks to Steve Clift &lt;clift@ml.csiro.au&gt; for SGI (SysV) patches.</p>
<p>Many people complained about the old way of specifying the command. Thanks to whoever gave me the alternative which is now implemented. It is much better.</p>
<p>Randy Fischer &lt;fischer@ucet.ufl.edu&gt; finally prodded me into fixing the old lame non-handling of multi-homed host.</p>
<p>Thanks to all who suggested I use setsid() for -daemon mode.</p>
<p>Thanks to the Spring 1996 UF CIS consulting staff &lt;consult@cis.ufl.edu&gt; for pointing out the sys_errlist[] declaration conflict on FreeBSD. Sometimes I hate Sun Microsystems.</p>
<p>Thanks to Daniel O'Connor &lt;doconnor@adam.ist.flinders.edu.au&gt; for suggesting the -pidfile flag.</p>
<p>Big thanks to Joe Traister &lt;traister@gate.net&gt; for his signal handling patches, strerror surrogate, and other assorted hacks.</p>
<p>Thanks to Thomas A. Endo &lt;tendo@netcom.com&gt; for dropping an SO_REUSEADDR patch in my lap. Otherwise I wouldn't have gotten to it till 2001.</p>
 <h2>COPYRIGHT</h2>
<p>Copyright (C) 1992-98 Robert Forsman</p>
<p>This program is free software; you can redistribute it and/or modify it under the terms of the GNU General Public License as published by the Free Software Foundation; either version 2 of the License, or (at your option) any later version.</p>
<p>This program is distributed in the hope that it will be useful, but WITHOUT ANY WARRANTY; without even the implied warranty of MERCHANTABILITY or FITNESS FOR A PARTICULAR PURPOSE. See the GNU General Public License for more details.</p>
<p>You should have received a copy of the GNU General Public License along with this program; if not, write to the Free Software Foundation, Inc., 675 Mass Ave, Cambridge, MA 02139, USA.</p>
 <h2>AUTHOR</h2>
<p>Robert Forsman <br/> thoth@purplefrog.com <br/> Purple Frog Software <br/> http://web.purplefrog.com/~thoth/</p>
