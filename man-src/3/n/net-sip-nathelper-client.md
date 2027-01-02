---
title: "Net::SIP::NATHelper::Client(3)"
name: "net-sip-nathelper-client"
section: "3"
letter: "n"
url: "/docs/linux/man/3-net-sip-nathelper-client/"
description: "Net::SIP::NATHelper::Client – handle NAT/RTP forwarding using remote process"
---

<p>Net::SIP::NATHelper::Client – handle NAT/RTP forwarding using remote process</p> <h2>DESCRIPTION</h2>
<p>This module implements the interface of Net::SIP::NATHelper::Base but will talk with a remote process based on Net::SIP::NATHelper::Server while executing the methods.</p> <h2>CONSTRUCTOR</h2>
<dl> 
<dt>new ( SOCKET )</dt> 
<dd>Will create a new object which will talk with the remote process using the socket SOCKET. SOCKET is either a UNIX domain socket (in SOCK_STREAM mode) or an &quot;host:port&quot; specification in which case it will talk TCP through the socket.</dd>
</dl> <h2>METHODS</h2>
<p>It implements the method <b>allocate_sockets</b>, <b>activate_session</b> and <b>close_session</b> with the same arguments as given in Net::SIP::NATHelper::Server by calling <b>rpc</b> with the methods &quot;allocate&quot;, &quot;activate&quot; resp. &quot;close&quot;.</p>
<dl> 
<dt>rpc ( METHOD,@ARG )</dt> 
<dd>Makes a synchronous remote call to the server through the in the constructor specified socket and returns the result. <p>For calling the arguments will be put into a \@list which will be packet using Storable. A similar way the result comes back.</p> </dd>
</dl>
