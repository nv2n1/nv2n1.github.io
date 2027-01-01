---
title: "function::tz_ctime(3)"
name: "function-tz_ctime"
section: "3"
letter: "f"
url: "/docs/linux/man/3-function-tz_ctime/"
description: "function::tz_ctime – Convert seconds since epoch into human readable date/time string, with local time zone"
---

<p>function::tz_ctime – Convert seconds since epoch into human readable date/time string, with local time zone</p> <h2>SYNOPSIS</h2>
<pre><code>    tz_ctime(epochsecs:)</code></pre><h2>ARGUMENTS</h2>
<p><i>epochsecs</i></p>
<p>number of seconds since epoch (as returned by <b>gettimeofday_s</b>)</p> <h2>DESCRIPTION</h2>
<p>Takes an argument of seconds since the epoch as returned by <b>gettimeofday_s</b>. Returns a string of the same form as <b>ctime</b>, but offsets the epoch time for the local time zone, and appends the name of the local time zone. The string length may vary. The time zone information is passed by staprun at script startup only.</p> <h2>SEE ALSO0</h2>
<p><i>tapset::tzinfo</i>(3stap)</p>
