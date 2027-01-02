---
title: "dnsjit.output.dnscli(3)"
name: "dnsjit-output-dnscli"
section: "3"
letter: "d"
url: "/docs/linux/man/3-dnsjit-output-dnscli/"
description: "dnsjit.output.dnscli – DNS aware UDP/TCP/TLS client"
---

<p>dnsjit.output.dnscli – DNS aware UDP/TCP/TLS client</p> <h2>SYNOPSIS</h2>
<pre><code>local dnscli = require("dnsjit.output.dnscli")</code></pre><h3>UDP Receiver Chain</h3><pre><code>local output = dnscli.new(dnscli.UDP)
output:connect("127.0.0.1", "53")
input:receiver(output)</code></pre><h3>TCP Nonblocking</h3><pre><code>local output = dnscli.new(dnscli.TCP + dnscli.NONBLOCKING)
output:send(object)</code></pre><h2>DESCRIPTION</h2>
<p>The DNS client can a <i>core.object.dns</i> or a <i>core.object.payload</i> object via the receiver interface or using <i>send()</i> and send it as DNS query after which it can receive the response by using the producer interface. If the object being sent is a <i>core.object.dns</i> then it will look at <i>includes_dnslen</i> attribute and depending on the protocol it will disregard, include or send the DNS length as an extra packet. If the object being sent is a <i>core.object.payload</i> then no special handling will be done and it will be sent as is. When receiving responses the producer interface will generate <i>core.object.payload</i> objects which may include the DNS length depending on the protocol used and must be handled by the caller.</p> <h3>MODES</h3>
<p>These transport modes and options are available when creating a new Dnscli output.</p>
<dl> 
<dt>UDP</dt> 
<dd>Create an output using UDP.</dd> 
<dt>TCP</dt> 
<dd>Create an output using TCP.</dd> 
<dt>TLS</dt> 
<dd>Create an output using TCP and encrypt it with TLS.</dd> 
<dt>NONBLOCKING</dt> 
<dd>Make the client nonblocking, see <i>send()</i> and <i>produce()</i>.</dd>
</dl> <h3>Functions</h3>
<dl> 
<dt><b>Dnscli.new</b>(mode)</dt> 
<dd>Create a new Dnscli output.</dd> 
<dt><b>Dnscli:timeout</b>(seconds, nanoseconds)</dt> 
<dd>Set or return the timeout used for sending and reciving, must be used before <i>connect()</i>.</dd> 
<dt><b>Dnscli:connect</b>(host, port)</dt> 
<dd>Connect to the <i>host</i> and <i>port</i> and return 0 if successful.</dd> 
<dt><b>Dnscli:nonblocking</b>()</dt> 
<dd>Return if nonblocking mode is on (true) or off (false).</dd> 
<dt><b>Dnscli:send</b>(object, sent)</dt> 
<dd>Send an object and optionally continue sending after <i>sent</i> bytes. Unlike the receive interface this function lets you know if the sending was successful or not which might be needed on nonblocking connections. Returns -2 on error, -1 if interrupted, timed out or unable to send due to nonblocking, or the number of bytes sent. <b>Note</b> the counters for sent, received, errors and timeouts are not affected by this function.</dd> 
<dt><b>Dnscli:receive</b>()</dt> 
<dd>Return the C functions and context for receiving objects, these objects will be sent.</dd> 
<dt><b>Dnscli:produce</b>()</dt> 
<dd>Return the C functions and context for producing objects, these objects are received. If nonblocking mode is enabled the producer will return a payload object with length zero if there was nothing to receive. If nonblocking mode is disabled the producer will wait for data and if timed out (see <i>timeout</i>) it will return a payload object with length zero. The producer returns nil on error.</dd> 
<dt><b>Dnscli:packets</b>()</dt> 
<dd>Return the number of &quot;packets&quot; sent, actually the number of completely sent payloads.</dd> 
<dt><b>Dnscli:received</b>()</dt> 
<dd>Return the number of &quot;packets&quot; received, actually the number of successful calls to <i><a href="/docs/linux/man/2-recvfrom/">recvfrom</a></i>(2) that returned data.</dd> 
<dt><b>Dnscli:errors</b>()</dt> 
<dd>Return the number of errors when sending or receiving.</dd> 
<dt><b>Dnscli:timeouts</b>()</dt> 
<dd>Return the number of timeouts when sending or receiving.</dd>
</dl> <h2>SEE ALSO</h2>
<p><b>core.object.dns</b>(3), <b>core.object.payload</b>(3), <b>core.timespec</b>(3)</p> <h2>AUTHORS and CONTRIBUTORS</h2>
<p>Jerry Lundström (DNS-OARC), Tomáš Křížek (CZ.NIC), Petr Špaček (ISC)</p>
<p>Maintained by DNS-OARC</p>

<p><i>https://www.dns-oarc.net/</i></p> <h2>BUGS</h2>
<p>For issues and feature requests please use:</p>

<p><i>https://codeberg.org/DNS-OARC/dnsjit/issues</i></p>
<p>For question and help please use:</p>

<p><i>admin@dns-oarc.net</i></p>
