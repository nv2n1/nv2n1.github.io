---
title: "dnsjit.filter.split(3)"
name: "dnsjit-filter-split"
section: "3"
letter: "d"
url: "/docs/linux/man/3-dnsjit-filter-split/"
description: "dnsjit.filter.split – Passthrough to other receivers in various ways"
---

<p>dnsjit.filter.split – Passthrough to other receivers in various ways</p> <h2>SYNOPSIS</h2>
<pre><code>local filter = require("dnsjit.filter.split").new()
filter.receiver(...)
filter.receiver(...)
filter.receiver(...)
input.receiver(filter)</code></pre><h2>DESCRIPTION</h2>
<p>Filter to pass objects to others in various ways.</p> <h3>Functions</h3>
<dl> 
<dt><b>Split.new</b>()</dt> 
<dd>Create a new Split filter.</dd> 
<dt><b>Split:log</b>()</dt> 
<dd>Return the Log object to control logging of this instance or module.</dd> 
<dt><b>Split:roundrobin</b>()</dt> 
<dd>Set the passthrough mode to round robin (default mode).</dd> 
<dt><b>Split:sendall</b>()</dt> 
<dd>Set the passthrough mode to send to all receivers.</dd> 
<dt><b>Split:receive</b>()</dt> 
<dd>Return the C functions and context for receiving objects.</dd> 
<dt><b>Split:receiver</b>(o)</dt> 
<dd>Set the receiver to pass objects to, this can be called multiple times to set addtional receivers.</dd>
</dl> <h2>AUTHORS and CONTRIBUTORS</h2>
<p>Jerry Lundström (DNS-OARC), Tomáš Křížek (CZ.NIC), Petr Špaček (ISC)</p>
<p>Maintained by DNS-OARC</p>

<p><i>https://www.dns-oarc.net/</i></p> <h2>BUGS</h2>
<p>For issues and feature requests please use:</p>

<p><i>https://codeberg.org/DNS-OARC/dnsjit/issues</i></p>
<p>For question and help please use:</p>

<p><i>admin@dns-oarc.net</i></p>
