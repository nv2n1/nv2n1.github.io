---
title: "dnsjit.filter.timing(3)"
name: "dnsjit-filter-timing"
section: "3"
letter: "d"
url: "/docs/linux/man/3-dnsjit-filter-timing/"
description: "dnsjit.filter.timing – Filter to pass objects to the next receiver based on timing between packets"
---

<p>dnsjit.filter.timing – Filter to pass objects to the next receiver based on timing between packets</p> <h2>SYNOPSIS</h2>
<pre><code>local filter = require("dnsjit.filter.timing").new()
...
filter:receiver(...)</code></pre><h2>DESCRIPTION</h2>
<p>Filter to manipulate processing so it simulates the actual timing when packets arrived or to delay processing.</p> <h3>Functions</h3>
<dl> 
<dt><b>Timing.new</b>()</dt> 
<dd>Create a new Timing filter.</dd> 
<dt><b>Timing:log</b>()</dt> 
<dd>Return the Log object to control logging of this instance or module.</dd> 
<dt><b>Timing:keep</b>()</dt> 
<dd>Set the timing mode to keep the timing between packets.</dd> 
<dt><b>Timing:increase</b>(ns)</dt> 
<dd>Set the timing mode to increase the timing between packets by the given number of nanoseconds.</dd> 
<dt><b>Timing:reduce</b>(ns)</dt> 
<dd>Set the timing mode to reduce the timing between packets by the given number of nanoseconds.</dd> 
<dt><b>Timing:multiply</b>(factor)</dt> 
<dd>Set the timing mode to multiply the timing between packets by the given factor (float/double).</dd> 
<dt><b>Timing:fixed</b>(ns)</dt> 
<dd>Set the timing mode to a fixed number of nanoseconds between packets.</dd> 
<dt><b>Timing:realtime</b>(drift, batch_size)</dt> 
<dd>Set the timing mode to simulate the timing of packets in realtime. Packets are processed in batches of given size (default 128) before adjusting time. Aborts if real time drifts ahead more than given number of seconds (default 1.0s).</dd> 
<dt><b>Timing:receive</b>()</dt> 
<dd>Return the C functions and context for receiving objects.</dd> 
<dt><b>Timing:receiver</b>(o)</dt> 
<dd>Set the receiver to pass objects to.</dd> 
<dt><b>Timing:produce</b>()</dt> 
<dd>Return the C functions and context for producing objects.</dd> 
<dt><b>Timing:producer</b>(o)</dt> 
<dd>Set the producer to get objects from.</dd>
</dl> <h2>AUTHORS and CONTRIBUTORS</h2>
<p>Jerry Lundström (DNS-OARC), Tomáš Křížek (CZ.NIC), Petr Špaček (ISC)</p>
<p>Maintained by DNS-OARC</p>

<p><i>https://www.dns-oarc.net/</i></p> <h2>BUGS</h2>
<p>For issues and feature requests please use:</p>

<p><i>https://codeberg.org/DNS-OARC/dnsjit/issues</i></p>
<p>For question and help please use:</p>

<p><i>admin@dns-oarc.net</i></p>
