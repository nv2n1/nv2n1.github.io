---
title: "dnsjit.lib.clock(3)"
name: "dnsjit-lib-clock"
section: "3"
letter: "d"
url: "/docs/linux/man/3-dnsjit-lib-clock/"
description: "dnsjit.lib.clock – Clock and time functions"
---

<p>dnsjit.lib.clock – Clock and time functions</p> <h2>SYNOPSIS</h2>
<pre><code>local clock = require("dnsjit.lib.clock")
local sec, nsec = clock.monotonic()</code></pre><h2>DESCRIPTION</h2>
<p>Functions to get the time from system-wide clocks.</p> <h3>Functions</h3>
<dl> 
<dt><b>Clock.realtime</b>()</dt> 
<dd>Return the current seconds and nanoseconds (as a list) from the realtime clock.</dd> 
<dt><b>Clock.monotonic</b>()</dt> 
<dd>Return the current seconds and nanoseconds (as a list) from the monotonic clock.</dd>
</dl> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/2-clock_gettime/">clock_gettime</a></b>(2)</p> <h2>AUTHORS and CONTRIBUTORS</h2>
<p>Jerry Lundström (DNS-OARC), Tomáš Křížek (CZ.NIC), Petr Špaček (ISC)</p>
<p>Maintained by DNS-OARC</p>

<p><i>https://www.dns-oarc.net/</i></p> <h2>BUGS</h2>
<p>For issues and feature requests please use:</p>

<p><i>https://codeberg.org/DNS-OARC/dnsjit/issues</i></p>
<p>For question and help please use:</p>

<p><i>admin@dns-oarc.net</i></p>
