---
title: "tcpclient(1)"
name: "tcpclient"
section: "1"
letter: "t"
url: "/docs/linux/man/1-tcpclient/"
description: "tcpclient – creates an outgoing TCP connection."
---

<p>tcpclient – creates an outgoing TCP connection.</p> <h2>SYNOPSIS</h2>
<pre><code>tcpclient [ opts ] host port prog</code></pre><h2>DESCRIPTION</h2>
<p><i>opts</i> is a series of getopt-style options. <i>host</i> is one argument. <i>port</i> is one argument. <i>prog</i> consists of one or more arguments.</p>
<p><b>tcpclient</b> attempts to connect to a TCP server. If it is successful, it runs <i>prog</i>, with descriptor 6 reading from the network and descriptor 7 writing to the network. It also sets up several environment variables (see <b>tcp-environ</b>(5) ).</p>
<p>The server's address is given by <i>host</i> and <i>port</i>. <i>port</i> may be a name from /etc/services or a number. <i>host</i> may be 0, referring to the local machine, or a dotted-decimal IP address, or a host name; it is fed through qualification using dns_ip4_qualify.</p>
<p>If the server has several IP addresses, <b>tcpclient</b> tries each address in turn.</p> <h2>OPTIONS</h2>
<p><b>General options:</b></p>
<dl> 
<dt><b>-q</b></dt> 
<dd>Quiet. Do not print error messages.</dd> 
<dt><b>-Q</b></dt> 
<dd>(Default.) Print error messages.</dd> 
<dt><b>-v</b></dt> 
<dd>Verbose. Print error messages and status messages.</dd>
</dl>
<p><b>Connection options:</b></p>
<dl> 
<dt><b>-T <i>x</i>+<i>y</i></b></dt> 
<dd>Give up on the connection attempt after <i>x+<i>y</i></i> <i>seconds. Default: 2+58. When a host has several IP addresses,</i> <b>tcpclient</b> tries to connect to the first IP address, waits <i>x</i> seconds, tries to connect to the second IP address, waits <i>x</i> seconds, etc.; then it retries each address that timed out, waiting <i>y</i> seconds per address. You may omit +<i>y</i> to skip the second try. Before version 0.88, <b>tcpclient</b>(1) will use only <i>x</i> (default: 60).</dd> 
<dt><b>-i <i>localip</i></b></dt> 
<dd>Use <i>localip</i> as the IP address for the local side of the connection; quit if <i>localip</i> is not available. Normally <b>tcpclient</b> lets the operating system choose an address.</dd> 
<dt><b>-p <i>localport</i></b></dt> 
<dd>Use <i>localport</i> as the TCP port for the local side of the connection; quit if <i>localport</i> is not available. Normally <b>tcpclient</b> lets the operating system choose a port.</dd> 
<dt><b>-d</b></dt> 
<dd>Delay sending data for a fraction of a second whenever the remote host is responding slowly. This is currently the default, but it may not be in the future; if you want it, set it explicitly.</dd> 
<dt><b>-D</b></dt> 
<dd>Never delay sending data; enable TCP_NODELAY.</dd>
</dl>
<p><b>Data-gathering options:</b></p>
<dl> 
<dt><b>-h</b></dt> 
<dd>(Default.) Look up the remote host name in DNS to set the environment variable $TCPREMOTEHOST.</dd> 
<dt><b>-H</b></dt> 
<dd>Do not look up the remote host name in DNS; remove the environment variable $TCPREMOTEHOST.</dd> 
<dt><b>-l <i>localname</i></b></dt> 
<dd>Do not look up the local host name in DNS; use <i>localname</i> for the environment variable $TCPLOCALHOST. A common choice for localname is 0.</dd> 
<dt><b>-r</b></dt> 
<dd>(Default.) Attempt to obtain $TCPREMOTEINFO from the remote host.</dd> 
<dt><b>-R</b></dt> 
<dd>Do not attempt to obtain $TCPREMOTEINFO from the remote host.</dd> 
<dt><b>-t <i>n</i></b></dt> 
<dd>Give up on the $TCPREMOTEINFO connection attempt after <i>n</i> seconds. Default: 26.</dd>
</dl> <h2>SEE ALSO</h2>
<p>tcpserver(1), <a href="/docs/linux/man/1-tcprules/">tcprules</a>(1), tcprulescheck(1), argv0(1), fixcrio(1), recordio(1), rblsmtpd(1), <a href="/docs/linux/man/1-who/">who@</a>(1), <a href="/docs/linux/man/1-date/">date@</a>(1), <a href="/docs/linux/man/1-finger/">finger@</a>(1), <a href="/docs/linux/man/1-http/">http@</a>(1), tcpcat(1), mconnect(1), tcp-environ(5)</p>
<p>http://cr.yp.to/ucspi-tcp.html</p>
