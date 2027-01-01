---
title: "function::ctime(3)"
name: "function-ctime"
section: "3"
letter: "f"
url: "/docs/linux/man/3-function-ctime/"
description: "function::ctime – Convert seconds since epoch into human readable date/time string"
---

<p>function::ctime – Convert seconds since epoch into human readable date/time string</p> <h2>SYNOPSIS</h2>
<pre><code>1) ctime:string(epochsecs:long)
2) ctime:string()</code></pre><h2>ARGUMENTS</h2>
<p><i>epochsecs</i></p>
<p>Number of seconds since epoch (as returned by <b>gettimeofday_s</b>)</p> <h2>DESCRIPTION</h2>
<p>1) Takes an argument of seconds since the epoch as returned by<b>gettimeofday_s</b>. Returns a string of the form</p>
<p>2) “Wed Jun 30 21:49:08 1993”</p>
<p>The string will always be exactly 24 characters. If the time would be unreasonable far in the past (before what can be represented with a 32 bit offset in seconds from the epoch) an error will occur (which can be avoided with try/catch). If the time would be unreasonable far in the future, an error will also occur.</p>
<p>Note that the epoch (zero) corresponds to</p>
<p>“Thu Jan 1 00:00:00 1970”</p>
<p>The earliest full date given by ctime, corresponding to epochsecs -2147483648 is “Fri Dec 13 20:45:52 1901”. The latest full date given by ctime, corresponding to epochsecs 2147483647 is “Tue Jan 19 03:14:07 2038”.</p>
<p>The abbreviations for the days of the week are ‘Sun’, ‘Mon’, ‘Tue’, ‘Wed’, ‘Thu’, ‘Fri’, and ‘Sat’. The abbreviations for the months are ‘Jan’, ‘Feb’, ‘Mar’, ‘Apr’, ‘May’, ‘Jun’, ‘Jul’, ‘Aug’, ‘Sep’, ‘Oct’, ‘Nov’, and ‘Dec’.</p>
<p>Note that the real C library <b>ctime</b> function puts a newline ('\n') character at the end of the string that this function does not. Also note that since the kernel has no concept of timezones, the returned time is always in GMT.</p> <h2>SEE ALSO0</h2>
<p><i>tapset::ctime</i>(3stap)</p>
