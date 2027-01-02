---
title: "dnsjit.output.tcpcli(3)"
name: "dnsjit-output-tcpcli"
section: "3"
letter: "d"
url: "/docs/linux/man/3-dnsjit-output-tcpcli/"
description: "dnsjit.output.tcpcli – Simple, length aware, TCP client"
---

<p>dnsjit.output.tcpcli – Simple, length aware, TCP client</p> <h2>SYNOPSIS</h2>
<pre><code>local output = require("dnsjit.output.tcpcli").new("127.0.0.1", "53")</code></pre><h2>DESCRIPTION</h2>
<p>Simple TCP client that takes any payload you give it, sends the length of the payload as an unsigned 16 bit integer and then sends the payload. When receiving it will first retrieve the length of the payload as an unsigned 16 bit integer and it will stall until it gets, even if nonblocking mode is used. Then it will retrieve at least that amount of bytes, if nonblocking mode is used here then it will return a payload object with length zero if there was nothing to receive or if the full payload have not been received yet. Additional calls will continue retrieving the payload.</p> <h3>Attributes</h3>
<dl> 
<dt>timeout</dt> 
<dd>A <i>core.timespec</i> that is used when producing objects.</dd>
</dl> <h3>Functions</h3>
<dl> 
<dt><b>Tcpcli.new</b>()</dt> 
<dd>Create a new Tcpcli output.</dd> 
<dt><b>Tcpcli:timeout</b>(seconds, nanoseconds)</dt> 
<dd>Set the timeout when producing objects.</dd> 
<dt><b>Tcpcli:connect</b>(host, port)</dt> 
<dd>Connect to the <i>host</i> and <i>port</i> and return 0 if successful.</dd> 
<dt><b>Tcpcli:nonblocking</b>(bool)</dt> 
<dd>Enable (true) or disable (false) nonblocking mode and return 0 if successful, if <i>bool</i> is not specified then return if nonblocking mode is on (true) or off (false).</dd> 
<dt><b>Tcpcli:receive</b>()</dt> 
<dd>Return the C functions and context for receiving objects, these objects will be sent.</dd> 
<dt><b>Tcpcli:produce</b>()</dt> 
<dd>Return the C functions and context for producing objects, these objects are received. If nonblocking mode is enabled the producer will return a payload object with length zero if there was nothing to receive or if the full payload have not been received yet. If nonblocking mode is disabled the producer will wait for data and if timed out (see <i>timeout</i>) it will return a payload object with length zero. If a timeout happens during during the first stage, getting the length, it will fail and return nil. Additional calls will continue retrieving the payload. The producer returns nil on error.</dd> 
<dt><b>Tcpcli:packets</b>()</dt> 
<dd>Return the number of &quot;packets&quot; sent, actually the number of completely sent payloads.</dd> 
<dt><b>Tcpcli:received</b>()</dt> 
<dd>Return the number of &quot;packets&quot; received, actually the number of completely received DNS messages.</dd> 
<dt><b>Tcpcli:errors</b>()</dt> 
<dd>Return the number of errors when sending.</dd>
</dl> <h2>AUTHORS and CONTRIBUTORS</h2>
<p>Jerry Lundström (DNS-OARC), Tomáš Křížek (CZ.NIC), Petr Špaček (ISC)</p>
<p>Maintained by DNS-OARC</p>

<p><i>https://www.dns-oarc.net/</i></p> <h2>BUGS</h2>
<p>For issues and feature requests please use:</p>

<p><i>https://codeberg.org/DNS-OARC/dnsjit/issues</i></p>
<p>For question and help please use:</p>

<p><i>admin@dns-oarc.net</i></p>
