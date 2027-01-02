---
title: "dnsjit.output.tlscli(3)"
name: "dnsjit-output-tlscli"
section: "3"
letter: "d"
url: "/docs/linux/man/3-dnsjit-output-tlscli/"
description: "dnsjit.output.tlscli – Simple TLS client"
---

<p>dnsjit.output.tlscli – Simple TLS client</p> <h2>SYNOPSIS</h2>
<pre><code>local output = require("dnsjit.output.tlscli").new("127.0.0.1", "853")</code></pre><h2>DESCRIPTION</h2>
<p>Simple TLS client that attempts to do a TLS handshake (without certificate verification). It behaves the same way as tcpcli, except all the data is sent over the encrypted channel.</p> <h3>Attributes</h3>
<dl> 
<dt>timeout</dt> 
<dd>A <i>core.timespec</i> that is used when producing objects.</dd>
</dl> <h3>Functions</h3>
<dl> 
<dt><b>Tlscli.new</b>()</dt> 
<dd>Create a new Tlscli output.</dd> 
<dt><b>Tlscli:timeout</b>(seconds, nanoseconds)</dt> 
<dd>Set the timeout when producing objects.</dd> 
<dt><b>Tlscli:connect</b>(host, port)</dt> 
<dd>Connect to the <i>host</i> and <i>port</i> , perform a TLS handshake and return 0 if successful.</dd> 
<dt><b>Tlscli:receive</b>()</dt> 
<dd>Return the C functions and context for receiving objects, these objects will be sent.</dd> 
<dt><b>Tlscli:produce</b>()</dt> 
<dd>Return the C functions and context for producing objects, these objects are received. The producer will wait for data and if timed out (see <i>timeout</i>) it will return a payload object with length zero. If a timeout happens during during the first stage, getting the length, it will fail and return nil. Additional calls will continue retrieving the payload. The producer returns nil on error.</dd> 
<dt><b>Tlscli:packets</b>()</dt> 
<dd>Return the number of &quot;packets&quot; sent, actually the number of completely sent payloads.</dd> 
<dt><b>Tlscli:received</b>()</dt> 
<dd>Return the number of &quot;packets&quot; received, actually the number of completely received DNS messages.</dd> 
<dt><b>Tlscli:errors</b>()</dt> 
<dd>Return the number of errors when sending.</dd>
</dl> <h2>AUTHORS and CONTRIBUTORS</h2>
<p>Jerry Lundström (DNS-OARC), Tomáš Křížek (CZ.NIC), Petr Špaček (ISC)</p>
<p>Maintained by DNS-OARC</p>

<p><i>https://www.dns-oarc.net/</i></p> <h2>BUGS</h2>
<p>For issues and feature requests please use:</p>

<p><i>https://codeberg.org/DNS-OARC/dnsjit/issues</i></p>
<p>For question and help please use:</p>

<p><i>admin@dns-oarc.net</i></p>
