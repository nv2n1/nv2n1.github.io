---
title: "dnsjit.output.udpcli(3)"
name: "dnsjit-output-udpcli"
section: "3"
letter: "d"
url: "/docs/linux/man/3-dnsjit-output-udpcli/"
description: "dnsjit.output.udpcli – Simple and dumb UDP DNS client"
---

<p>dnsjit.output.udpcli – Simple and dumb UDP DNS client</p> <h2>SYNOPSIS</h2>
<pre><code>local output = require("dnsjit.output.udpcli").new("127.0.0.1", "53")</code></pre><h2>DESCRIPTION</h2>
<p>Simple and rather dumb DNS client that takes any payload you give it and sends the full payload over UDP.</p> <h3>Attributes</h3>
<dl> 
<dt>timeout</dt> 
<dd>A <i>core.timespec</i> that is used when producing objects.</dd>
</dl> <h3>Functions</h3>
<dl> 
<dt><b>Udpcli.new</b>()</dt> 
<dd>Create a new Udpcli output.</dd> 
<dt><b>Udpcli:timeout</b>(seconds, nanoseconds)</dt> 
<dd>Set the timeout when producing objects.</dd> 
<dt><b>Udpcli:connect</b>(host, port)</dt> 
<dd>Connect to the <i>host</i> and <i>port</i> and return 0 if successful.</dd> 
<dt><b>Udpcli:nonblocking</b>(bool)</dt> 
<dd>Enable (true) or disable (false) nonblocking mode and return 0 if successful, if <i>bool</i> is not specified then return if nonblocking mode is on (true) or off (false).</dd> 
<dt><b>Udpcli:receive</b>()</dt> 
<dd>Return the C functions and context for receiving objects, these objects will be sent.</dd> 
<dt><b>Udpcli:produce</b>()</dt> 
<dd>Return the C functions and context for producing objects, these objects are received. If nonblocking mode is enabled the producer will return a payload object with length zero if there was nothing to receive. If nonblocking mode is disabled the producer will wait for data and if timed out (see <i>timeout</i>) it will return a payload object with length zero. The producer returns nil on error.</dd> 
<dt><b>Udpcli:packets</b>()</dt> 
<dd>Return the number of &quot;packets&quot; sent, actually the number of completely sent payloads.</dd> 
<dt><b>Udpcli:received</b>()</dt> 
<dd>Return the number of &quot;packets&quot; received, actually the number of successful calls to <i><a href="/docs/linux/man/2-recvfrom/">recvfrom</a></i>(2) that returned data.</dd> 
<dt><b>Udpcli:errors</b>()</dt> 
<dd>Return the number of errors when sending or receiving.</dd>
</dl> <h2>AUTHORS and CONTRIBUTORS</h2>
<p>Jerry Lundström (DNS-OARC), Tomáš Křížek (CZ.NIC), Petr Špaček (ISC)</p>
<p>Maintained by DNS-OARC</p>

<p><i>https://www.dns-oarc.net/</i></p> <h2>BUGS</h2>
<p>For issues and feature requests please use:</p>

<p><i>https://codeberg.org/DNS-OARC/dnsjit/issues</i></p>
<p>For question and help please use:</p>

<p><i>admin@dns-oarc.net</i></p>
