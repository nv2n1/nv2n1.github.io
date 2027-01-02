---
title: "withsctp(1)"
name: "withsctp"
section: "1"
letter: "w"
url: "/docs/linux/man/1-withsctp/"
description: "withsctp – Run TCP binaries over SCTP"
---

<p>withsctp – Run TCP binaries over SCTP</p>
 <h2>SYNOPSIS</h2>
<pre><code>withsctp</code></pre><h2>DESCRIPTION</h2>
<p>This package enables you to use SCTP with your existing TCP-based binaries. withsctp uses the LD_PRELOAD hack to intercept library calls used for TCP connections and use SCTP instead.</p>
 <h2>EXAMPLES</h2>
<dl> 
<dt>withsctp xinetd	</dt> 
<dd># Start xinetd stream services on SCTP.</dd> 
<dt>withsctp telnet localhost	</dt> 
<dd># Make a telnet over SCTP/IP connection.  </dd>
</dl> <h2>AUTHOR</h2>
<p>Michael Biebl &lt;biebl@debian.org&gt;</p>
