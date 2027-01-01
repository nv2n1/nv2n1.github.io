---
title: "tm_isdst(3)"
name: "tm_isdst"
section: "3"
letter: "t"
url: "/docs/linux/man/3-tm_isdst/"
description: "tm"
---

<p>tm</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;time.h&gt;</code></pre><h3>Data Fields</h3><p>int8_t tm_sec int8_t tm_min int8_t tm_hour int8_t tm_mday int8_t tm_wday int8_t tm_mon int16_t tm_year int16_t tm_yday int16_t tm_isdst</p><h2>Detailed Description</h2>
<p>The tm structure contains a representation of time 'broken down' into components of the Gregorian calendar.</p>

<p>The value of tm_isdst is zero if Daylight Saving Time is not in effect, and is negative if the information is not available.</p>

<p>When Daylight Saving Time is in effect, the value represents the number of seconds the clock is advanced.</p>

<p>See the <b>set_dst()</b> function for more information about Daylight Saving.</p> <h2>Field Documentation</h2> <h3><b>int8_t</b> tm::tm_hour</h3>
<p>hours since midnight - [ 0 to 23 ]</p> <h3><b>int16_t</b> tm::tm_isdst</h3>
<p>Daylight Saving Time flag</p> <h3><b>int8_t</b> tm::tm_mday</h3>
<p>day of the month - [ 1 to 31 ]</p> <h3><b>int8_t</b> tm::tm_min</h3>
<p>minutes after the hour - [ 0 to 59 ]</p> <h3><b>int8_t</b> tm::tm_mon</h3>
<p>months since January - [ 0 to 11 ]</p> <h3><b>int8_t</b> tm::tm_sec</h3>
<p>seconds after the minute - [ 0 to 59 ]</p> <h3><b>int8_t</b> tm::tm_wday</h3>
<p>days since Sunday - [ 0 to 6 ]</p> <h3><b>int16_t</b> tm::tm_yday</h3>
<p>days since January 1 - [ 0 to 365 ]</p> <h3><b>int16_t</b> tm::tm_year</h3>
<p>years since 1900</p>
 <h2>Author</h2>
<p>Generated automatically by Doxygen for AVR-LibC from the source code.</p>
