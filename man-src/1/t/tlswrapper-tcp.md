---
title: "tlswrapper-tcp(1)"
name: "tlswrapper-tcp"
section: "1"
letter: "t"
url: "/docs/linux/man/1-tlswrapper-tcp/"
description: "tlswrapper-tcp – TLS encryption wrapper - tcp client"
---

<p>tlswrapper-tcp – TLS encryption wrapper - tcp client</p> <h2>SYNOPSIS</h2>
<pre><code>tlswrapper-tcp [ options ] host port</code></pre><h2>DESCRIPTION</h2>
<p>The <b>tlswrapper-tcp</b> is TCP client which connects to <i>host</i>:<i>port</i> and transfers data from standard input to the host and from the host to the standard output. It is designed to work together with <b>tlswrapper</b> and is executed from <b>tlswrapper</b>. Allows you to protect non-TLS TCP service using TLS similarly to <a href="/docs/linux/man/8-stunnel/">stunnel</a>(8). Systemd.socket/inetd/tcpserver/... creates the server connection, tlswrapper encrypts/decrypts data stream and <b>tlswrapper-tcp</b> creates the client connection and sends/receives unencrypted data to/from the <i>host</i>:<i>port</i> as follows:</p>
<p>Internet &lt;--&gt; systemd.socket/inetd/tcpserver/... &lt;--&gt; <b>tlswrapper</b> &lt;--&gt; <b>tlswrapper-tcp</b> &lt;-&gt; <i>host</i>:<i>port</i></p> <h2>OPTIONS</h2>
<dl> 
<dt><b>-q</b></dt> 
<dd>Quiet mode. No error messages.</dd> 
<dt><b>-v</b></dt> 
<dd>Enable verbose mode. Multiple -v options increase the verbosity. The maximum is 3.</dd> 
<dt><b>-t <i>seconds</i></b></dt> 
<dd>Set the network timeout to seconds <i>seconds</i>. (default 3600).</dd> 
<dt><b>-T <i>seconds</i></b></dt> 
<dd>Set the connect timeout to seconds <i>seconds</i>. (default 10).</dd> 
<dt><b>-p <i>version</i></b></dt> 
<dd>Enable incoming proxy-protocol version <i>version</i> string.</dd> 
<dt><b>-P <i>version</i></b></dt> 
<dd>Enable outgoing proxy-protocol version <i>version</i> string.</dd> 
<dt><b>-J <i>jaildir</i></b></dt> 
<dd>Chroot network-process into a specified <i>jaildir</i> (default: /var/lib/tlswrapper/empty).</dd> 
<dt><b>-j <i>jailuser</i></b></dt> 
<dd>Run network-process and dnsresolver-process under a specified <i>jailuser</i>'s uid and gid. The account must resolve to non-zero uid and non-zero gid; accounts with uid 0 or gid 0 are rejected. If unset run network-process and dnsresolver-process under random uid and gid.</dd> 
<dt><i>host</i></dt> 
<dd>host or IP</dd> 
<dt><i>port</i></dt> 
<dd>TCP port</dd>
</dl> <h2>SECURITY</h2>
<p><b>Separate process for network connection and separate process for DNS resolving</b></p>
<p>To protect against secret-information leaks to the network connection (such as Heartbleed) <b>tlswrapper-tcp</b> runs two independent processes. One process resolves the hostname and second creates a connection to <i>host</i>:<i>port</i>.</p>
<p><b>JAIL - Privilege separation, filesystem isolation, limits</b></p>
<p>The <b>tlswrapper-tcp</b> similarly to <b>tlswrapper</b> processes runs under dedicated non-zero uid to prohibit kill, ptrace, etc. Is chrooted into an empty, unwritable directory to prohibit filesystem access. Sets ulimits to prohibit new files, sockets, etc. Sets ulimits to prohibit forks.</p> <h2>EXAMPLES</h2>
<p>Run tlswrapper using tcpserver/busybox/inetd on port 443 and connect to non-TLS service ip 127.0.0.1 and port 80</p> <pre>tcpserver -HRDl0 0 443 tlswrapper [ options ] tlswrapper-tcp 127.0.0.1 80
busybox tcpsvd 0 443 tlswrapper [ options ] tlswrapper-tcp 127.0.0.1 80
inetd.conf line: https stream tcp nowait root /usr/bin/tlswrapper tlswrapper [ options ] /usr/bin/tlswrapper-tcp 127.0.0.1 80</pre> <h2>SEE ALSO</h2>
<p><b>tlswrapper</b>(1)</p>
