---
title: "getsockname(1)"
name: "getsockname"
section: "1"
letter: "g"
url: "/docs/linux/man/1-getsockname/"
description: "getpeername – get information about this or that end of the socket's connection"
---

<p>getpeername – get information about this or that end of the socket's connection</p>
<p>netpipes 4.2</p>
 <h2>SYNOPSIS</h2>
<p>getpeername [ -verbose ] [ -sock ] [ fd ]</p><p>getsockname [ -verbose ] [ -peer ] [ fd ]</p><h2>DESCRIPTION</h2>
<p>This is <b>not</b> the manual page for the getpeername system call. That manual page is in section 2. You can access it using a command like &quot;man 2 getpeername&quot; or &quot;man -s 2 getpeername&quot;. I apologize for the confusion.</p>
<p><b>getpeername</b> performs a <a href="/docs/linux/man/2-getpeername/">getpeername</a>(2) system call on one of its file descriptors specified by <i>fd</i> and prints out the results. The default <i>fd</i> is 0 (stdin). You may cause <b>getpeername</b> to behave like <b>getsockname</b> by providing the -sock argument.</p>
<p><b>getsockname</b> performs a <a href="/docs/linux/man/2-getsockname/">getsockname</a>(2) system call on one of its file descriptors specified by <i>fd</i> and prints out the results. The default <i>fd</i> is 0 (stdin). You may cause <b>getsockname</b> to behave like <b>getpeername</b> by providing the -peer argument.</p>
<p>There is a severe limitation of <b>getpeername</b>. If the remote process has closed the connection, <b>getpeername</b> will fail with a `Socket is not connected' error. This will happen with dismaying frequency when the remote process is not dependent upon the local process for input and it is only sending small amounts of output before closing the connection. Hopefully the practical uses of <b>getpeername</b> (if there are any) will not exercise this problem.</p>
<p>You can use <b>getpeername</b> to find out the address of the opposite end of a socket. You can use <b>getsockname</b> to find out the address of the local end of a socket. They are in fact the same program with different names. We will refer to both of them by the name <b>getpeername</b> in the following description.</p>
<p><b>getpeername</b> knows how to display peer information about UNIX and Internet sockets. If you try to use it on another type of socket, it will fail with an &quot;unknown address family&quot; error. If you regularly deal with strange sockets and wish <b>getpeername</b> to work with them, send me email.</p>
<p>If the socket is a UNIX domain socket, then <b>getpeername</b> prints the name of the file (which is the port) on a single line. If <b>-verbose</b> was specified, <b>getpeername</b> prints a more detailed report consisting of the word `Unix' on the first line, the word `Port' on the second line, and the name of the file on the third line.</p>
<p>If the socket is an Internet socket, then <b>getpeername</b> prints the port number on the first line and the numeric address on the second line. If <b>-verbose</b> was specified, <b>getpeername</b> prints a more detailed report consisting of the word `Internet' on the first line, the word `Port' on the second line, the port numer on the third line, the word `Host' on the fourth line. Starting on the fifth line it prints all the numeric internet addresses returned by the <a href="/docs/linux/man/3-gethostbyaddr/">gethostbyaddr</a>(3) library routine. On the rest of the lines it prints all the host names.</p>
 <h2>EASTER EGG</h2>
<p>If you specify <b>-verbose</b> twice, the program will print a copyright notice.</p>
 <h2>EXAMPLES</h2>
<p>I originally designed <b>getpeername</b> so that a faucet-spawned shell script could find out who was talking to it (and maybe perform access control). I added getsockname for completeness. Now I realize that getsockname is useful for multi-homing services. However, most software that you want to understand multi-homing (httpd, ftpd) is already capable of doing it, and much more efficiently than a script wrapper. Still, it might come in handy some day.</p>

<pre>client$ hose mail.cise.ufl.edu smtp --in ./getpeername
25
128.227.205.210</pre>
<p>You connected to mail.cis.ufl.edu on the SMTP port (port 25). For a verbose report:</p>

<pre>client$ hose mail.cise.ufl.edu smtp --in ./getpeername -v
Internet
Port
25
Host
128.227.205.210
fireant.cise.ufl.edu</pre>
<p>Now let's give an example of a race condition which will cause <b>getpeername</b> to fail:</p>

<pre>client$ hose web.cise.ufl.edu 80 -in ./getpeername
./getpeername: getpeername failed on descriptor 0: Socket is not connected</pre>
<p>The HTTP daemon tries to read a request, finds that half of the full duplex connection closed (by the special behavior of the -in option on hose(1)) and drops the connection before <b>getpeername</b> can query the file descriptor. We can cause the HTTP daemon to wait for us by leaving both halves of the duplex connection open.</p>

<pre>client$ hose web.cise.ufl.edu 80 -fd0 ./getpeername -v
Internet
Port
80
Host
128.227.205.206
flood.cise.ufl.edu</pre>
<p>And, finally, let's extract some useful information from our socket.</p>

<pre>client$ hose web.cise.ufl.edu 80 -fd0 sh -c &quot; ./getpeername -v | \
	tail +5 | egrep -v '^[0-9.]*$' | head -1&quot;
flood.cise.ufl.edu</pre>
 <h2>ERRORS</h2>
<p><b>Socket operation on non-socket</b> The <i>fd</i> you specified does not refer to a socket, or refers to a socket that has been closed. This happens when you run <b>getpeername</b> by itself (it is unlikely that any of the file descriptors attached to an interactive shell are actually sockets), or if you goof up your faucet/hose command and forgot to <a href="/docs/linux/man/2-dup/">dup</a>(2) one of your descriptors, or if the remote machine manages to close the connection before <b>getpeername</b> could run.</p>
<p><b>Bad file number</b> You gave it a bad file number for <i>fd</i>. If you have enough skill to actually generate this error, you probably know what is wrong.</p>
<p>If you encounter any other errors, clue me in.</p>
 <h2>SEE ALSO</h2>
<p>netpipes (1), faucet (1), hose (1), sockdown (1), socket (2), shutdown (2),</p>
 <h2>BUGS</h2>
<p>These programs are vulnerable to reverse DNS lookup spoofing. You probably want to add ``nospoof on'' to your /etc/host.conf.</p>
 <h2>NOTES</h2>
<p>Just avoid doing anything funky like passing <b>getpeername</b> strings and it should serve you well.</p>
<p>DOH! 3.0 didn't use the ntohs macro on the port numbers so the output was bogus on machines with non-network-order port numbers (like Linux-i386). 3.1 fixed this.</p>
 <h2>CREDITS</h2>
<p>&quot;Hi Mom! Hi Dad!&quot;</p>
 <h2>COPYRIGHT</h2>
<p>Copyright (C) 1995-98 Robert Forsman</p>
<p>This program is free software; you can redistribute it and/or modify it under the terms of the GNU General Public License as published by the Free Software Foundation; either version 2 of the License, or (at your option) any later version.</p>
<p>This program is distributed in the hope that it will be useful, but WITHOUT ANY WARRANTY; without even the implied warranty of MERCHANTABILITY or FITNESS FOR A PARTICULAR PURPOSE. See the GNU General Public License for more details.</p>
<p>You should have received a copy of the GNU General Public License along with this program; if not, write to the Free Software Foundation, Inc., 675 Mass Ave, Cambridge, MA 02139, USA.</p>
 <h2>AUTHOR</h2>
<p>Robert Forsman <br/> thoth@purplefrog.com <br/> Purple Frog Software <br/> http://web.purplefrog.com/~thoth/</p>
