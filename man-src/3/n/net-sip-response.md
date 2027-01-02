---
title: "Net::SIP::Response(3)"
name: "net-sip-response"
section: "3"
letter: "n"
url: "/docs/linux/man/3-net-sip-response/"
description: "Net::SIP::Response – handling of SIP response packets"
---

<p>Net::SIP::Response – handling of SIP response packets</p> <h2>SYNOPSIS</h2>
<pre><code>  my $resp = Net::SIP::Response-&gt;new( '401','Authorization required',... );</code></pre><h2>DESCRIPTION</h2>
<p>Subclass of Net::SIP::Packet for handling response packets.</p> <h2>CONSTRUCTOR</h2>
<p>Inherited from Net::SIP::Packet. See there.</p>
<p>Seldom used directly, usually responses get not generated from scratch, but based on a request with the <b>create_response</b> method from Net::SIP::Request.</p> <h2>METHODS</h2>
<dl> 
<dt>code</dt> 
<dd>Get numerical code of response.</dd> 
<dt>msg</dt> 
<dd>Get text for code from response.</dd> 
<dt>method</dt> 
<dd>Get method for original request by parsing the CSeq header.</dd>
</dl>
