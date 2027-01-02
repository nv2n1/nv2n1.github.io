---
title: "sctp_darn(1)"
name: "sctp_darn"
section: "1"
letter: "s"
url: "/docs/linux/man/1-sctp_darn/"
description: "sctp_darn – Send and receive messages via SCTP"
---

<p>sctp_darn – Send and receive messages via SCTP</p>
 <h2>SYNOPSIS</h2>
<pre><code>sctp_darn -H local_address -P local_port [-h remote_host] [-p remote_port] -l|s</code></pre><h2>DESCRIPTION</h2>
<p>This is a userspace test application for the SCTP Linux kernel reference implementation state machine. It is vaguely inspired by Stevens' program &quot;sock&quot;.</p>
<p>It has the limited ability to send messages and to listen for messages sent via SCTP.</p>
 <h2>OPTIONS</h2>
<dl> 
<dt>-H, --local <i>local_address</i></dt> 
<dd>specify one of the local addresses</dd> 
<dt>-P, --local-port <i>local_port</i></dt> 
<dd>specify the port number for local addresses</dd> 
<dt>-h, --remote <i>remote_address</i></dt> 
<dd>specify the peer address</dd> 
<dt>-p, --remote-port <i>remote_port</i></dt> 
<dd>specify the port number for the peer address</dd> 
<dt>-l, --listen</dt> 
<dd>print messages received from the peer</dd> 
<dt>-s, --send</dt> 
<dd>send messages to the peer</dd> 
<dt>-B, --bindx-add <i>address</i></dt> 
<dd>add the specified address(es) as additional bind addresses to the local socket. Multiple addresses can be specified by this argument multiple times. For example, '-B 10.0.0.1 -B 20.0.0.2'.</dd> 
<dt>-b, --bindx-rem <i>address</i></dt> 
<dd>remove the specified address(es) from the bind addresses of the local socket. Multiple addresses can be specified by this argument multiple times. For example, '-b 10.0.0.1 -b 20.0.0.2'.</dd> 
<dt>-I</dt> 
<dd>use the interactive mode.</dd> 
<dt>-i</dt> 
<dd>setup the specified number of endpoints by using the specified local host (-H) and local port (-P). The port number will be incremented by one for each additional endpoint. All of these endpoints will be listening. If a remote host (-h) and a remote port are also specified, the first endpoint will start sending fixed sized messages to the remote host.</dd> 
<dt>-m <i>size</i></dt> 
<dd>specify the sockopt sndbuf/rcvbuf size.</dd> 
<dt>-n</dt> 
<dd>set the socket(s) to be in the non-blocking mode. collect messages from stdin and deliver them to the peer</dd> 
<dt>--use-poll</dt> 
<dd>use system call poll() for polling among the number of endpoints specified by the -i option. Without this option, select() would be used as default.</dd> 
<dt>-t</dt> 
<dd>use SOCK_STREAM tcp-style sockets.</dd> 
<dt>-z <i>size</i></dt> 
<dd>specify the message size to be sent. The default message size generated would be 16K.</dd> 
<dt>--interface <i>ifname</i></dt> 
<dd>select interface for sin6_scope_id.  </dd>
</dl> <h2>AUTHOR</h2>
<p>Michael Biebl &lt;biebl@debian.org&gt;</p>
