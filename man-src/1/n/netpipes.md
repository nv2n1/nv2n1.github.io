---
title: "netpipes(1)"
name: "netpipes"
section: "1"
letter: "n"
url: "/docs/linux/man/1-netpipes/"
description: "netpipes – a package to manipulate BSD TCP/IP stream sockets"
---

<p>netpipes – a package to manipulate BSD TCP/IP stream sockets</p>
<p>version 4.2</p>
 <h2>SYNOPSIS</h2>
<p>faucet port (--in|--out|--err|--fd n)+ [--once] [--verbose] [--quiet] [--unix] [--foreignhost addr] [--foreignport port] [--localhost addr] [--serial] [--daemon] [--shutdown (r|w) ] [--pidfile filename] [--noreuseaddr] [--backlog n] [-[i][o][e][#3[,4[,5...]]][v][1][q][u][d][s]] [-p foreign-port] [-h foreign-host] [-H local-host] command args</p><p>hose hostname port (--in|--out|--err|--fd n|--slave) [--verbose] [--unix] [--localport port] [--localhost addr] [--retry n] [--delay n] [--shutdown [r|w][a] ] [--noreuseaddr] [-[i][o][e][#3[,4[,5...]]][s][v][u]] [-p local-port] [-h local-host] command args</p><p>encapsulate --fd n [ --verbose ] [ --subproc [ --infd n[=sid] ] [ --outfd n[=sid] ] [ --duplex n[=sid] ] [ --Duplex n[=sid] ] [ --DUPLEX n[=sid] ] [ --prefer-local ] [ --prefer-remote ] [ --local-only ] [ --remote-only ] ] [ --client ] [ --server ] -[#n][v][s[in][on][dn][ion][oin][l][r][L][R]] command args ...</p><p>sockdown [fd [how] ]</p><p>getpeername [ -verbose ] [ -sock ] [ fd ]</p><p>getsockname [ -verbose ] [ -peer ] [ fd ]</p><p>timelimit.netpipes [ -v ] [ -nokill ] time command args</p><h2>DESCRIPTION</h2>
<p>The netpipes package makes TCP/IP streams usable in shell scripts. It can also simplify client/server code by allowing the programmer to skip all the tedious programming bits related to sockets and concentrate on writing a filter/service.</p>
<p><i>``Why would anyone want to do that?''</i> <br/> <i>-- Richard Stallman</i></p>
<p><b>faucet</b> is the server end of a TCP/IP stream. It listens on a port of the local machine waiting for connections. Every time it gets a connection it forks a process to perform a service for the connecting client.</p>
<p><b>hose</b> is the client end of a TCP/IP stream. It actively connects to a remote port and execs a process to request a service.</p>
<p><b>encapsulate</b> is an implementation of the Session Control Protocol. It allows you to multiplex several streams across a single TCP session and also transmits remote exit status.</p>

<p><b>sockdown</b> is a simple program designed to shut down part or all of the socket connection. It is primarily useful when the processes connected to the socket perform both input and output.</p>
<p><b>getpeername</b> and <b>getsockname</b> are two names for a program designed to print out the addresses of the ends of a socket. <b>getpeername</b> prints the address of the remote end and <b>getsockname</b> prints the address of the local end.</p>
<p><b>timelimit.netpipes </b> limits the amount of foreground wallclock time a process may consume. After the time limit runs out, it either kills the process, or exits and leaves it in the background.</p>
 <h2>EXAMPLES</h2>
<p>Here is a simple command I often perform to transfer directory trees between machines. (rsh does not work because one machine is connected using SLIP and .rhosts are out of the question).</p>

<pre>server$ faucet 3000 --out tar cf - .
client$ hose server 3000 --in tar xvf -</pre>
<p>Here is a minimal HTTP client. It is so minimal it speaks old HTTP.</p>

<pre>cairo$ hose www.cis.ufl.edu 80 --in --out \
	sh -c &quot;(echo 'GET /'; sockdown) &amp; cat &gt; result&quot;</pre>
<p>And of course, there is Nick Trown's metaserver for Netrek</p>

<pre>cairo$ hose metaserver.ecst.csuchico.edu 3521 --in cat</pre>
<p>Allow me to apologize ahead of time for the convolutedness of the following example. It requires an understanding of Bourne shell file descriptor redirection syntax (and illustrates why csh and tcsh suck eggs). Do not try to type this from your tcsh command line. Get a bash (GNU's Bourne Again SHell).</p>
<p>Suppose you want to distinguish between stdout and stderr of a remote process</p>

<pre>remote$ faucet 3000 --fd 3 \
   encapsulate --fd 3 --infd 0 --outfd 1 --outfd 2 --subproc \
	remote-app
local$ hose remote 3000 --fd 3 \
   encapsulate --fd 3 --outfd 3 --infd 4 --infd 5 --subproc \
	sh -c &quot;cat 0&lt;&amp;4 3&gt;&amp;- &amp; cat 0&lt;&amp;5 1&gt;&amp;2 3&gt;&amp;- &amp; \
	    cat 1&gt;&amp;3 ; exec 3&gt;&amp;-&quot;</pre>
<p>Close all unneeded file descriptors when you spawn a background task. That's why the backgrounded cats have 3&gt;&amp;-.</p>

<pre>server$ faucet 3000 --in --out --verbose enscript -2rGhp -
client$ ps aux | hose server 3000 --in --out \
	sh -c &quot; (cat &lt;&amp;3; sockdown ) &amp; cat &gt;&amp;4 &quot; 3&lt;&amp;0 4&gt;&amp;1 | \
	lpr -Pps422
#or perhaps this, but I haven't tested it
client$ ps aux | hose server 3000 --fd 3 \
	sh -c &quot; (cat &gt;&amp;3; sockdown 3 ) &amp; cat &lt;&amp;3 &quot; | \
	lpr -Pps422</pre>
<p>This proves that hose <i>can</i> be used as part of a pipeline to perform a sort of remote procedure call (RPC). After you have figured out that example, you will know how to use Bourne shell to shuffle file descriptors around. It is a handy skill.</p>
<p>Now we go to the extreme, but simplify things by using the <i>--slave</i> option of hose. The following is a socket relay</p>

<pre>gateway$ faucet 3000 -io hose server 4000 --slave</pre>
<p>It's a handy little bugger when you want to tunnel through a firewall on an occasional basis. If you experience ``hanging'' of the connection, try using the <i>--netslave</i> option instead of <i>--slave</i>. (telnet proxies would benefit from this)</p>
<p>For those of you who use ssh, here's how to tunnel some information through an encrypted SSH port forward.</p>

<pre>server$ faucet 3000 -1v --fd 1 --foreignhost server echo blah 
client$ ssh -n -x -L 3000:server:3000 server sleep 60 &amp;
client$ hose localhost 3000 --fd 0 -retry 10 cat</pre>
<p>The trick with ssh's port forwarding, is that the <a href="/docs/linux/man/2-shutdown/">shutdown</a>(2) system call causes ssh to close both halves of the full-duplex connection instead of only one half. That's why you have to use --fd 1 and --fd 0. If you need to be able to close half of the connection while still using the other, use the encapsulate wrapper.</p>

<pre>server$ faucet 3000 -1v --fd 3 --foreignhost server \
	encapsulate --fd 3 --server -si0o1 tr a-z A-Z
client$ ssh -n -x -L 3000:server:3000 server sleep 60 &amp;
client$ echo blah | hose localhost 3000 --fd 3 -retry 10 \
	encapsulate --fd 3 --client</pre>
 <h2>REMARK</h2>
<p>The Debian package maintainer has renamed <b>timelimit</b> to the more expressive <b>timelimit.netpipes</b>, as there exists a better alternative using the same short name, but which is actively maintained as an independent software.</p>
 <h2>SEE ALSO</h2>
<p><b>faucet</b>(1), <b>hose</b>(1), <b>encapsulate</b>(1), <b>sockdown</b>(1), <b>getpeername</b>(1), <b>timelimit.netpipes</b>(1), <b>timelimit</b>(1).</p>
 <h2>BUGS</h2>
<p>Report any bugs or feature requests to thoth@purplefrog.com</p>
 <h2>CREDITS</h2>
<p>Thanks to Harbor Development Inc. for funding some of the netpipes development.</p>
<p>Thanks to Michal Jaegermann &lt;michal@ellpspace.math.ualberta.ca&gt; for some bug fixes and glibc portability suggestions against 4.1.1 .</p>
<p>Big thanks to Joe Traister &lt;traister@gate.net&gt; for his signal handling patches, strerror surrogate, and other assorted hacks.</p>
 <h2>COPYRIGHT</h2>
<p>Copyright (C) 1995-98 Robert Forsman</p>
<p>This program is free software; you can redistribute it and/or modify it under the terms of the GNU General Public License as published by the Free Software Foundation; either version 2 of the License, or (at your option) any later version.</p>
<p>This program is distributed in the hope that it will be useful, but WITHOUT ANY WARRANTY; without even the implied warranty of MERCHANTABILITY or FITNESS FOR A PARTICULAR PURPOSE. See the GNU General Public License for more details.</p>
<p>You should have received a copy of the GNU General Public License along with this program; if not, write to the Free Software Foundation, Inc., 675 Mass Ave, Cambridge, MA 02139, USA.</p>
 <h2>DOWNLOAD</h2>
<p>Export Version: ftp://ftp.purplefrog.com/pub/netpipes/</p>
<p>U.S./Canada version with ssl-auth: http://www.cryptography.org/ , then find it in the network/ subdirectory.</p>
 <h2>AUTHOR</h2>
<p>Robert Forsman <br/> thoth@purplefrog.com <br/> Purple Frog Software <br/> http://web.purplefrog.com/~thoth/</p>
