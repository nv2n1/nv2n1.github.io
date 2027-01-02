---
title: "tai64n(8)"
name: "tai64n"
section: "8"
letter: "t"
url: "/docs/linux/man/8-tai64n/"
description: "tai64n – puts a precise timestamp on each line."
---

<p>tai64n – puts a precise timestamp on each line.</p> <h2>SYNOPSIS</h2>
<pre><code>tai64n</code></pre><h2>DESCRIPTION</h2>
<p><b>tai64n</b> reads lines from stdin. For each line, it writes</p>
<dl> 
<dt>1</dt> 
<dd>an @,</dd> 
<dt>2.</dt> 
<dd>a precise timestamp,</dd> 
<dt>3.</dt> 
<dd>a space, and</dd> 
<dt>4.</dt> 
<dd>a copy of the input line <p>to stdout. The timestamp indicates the moment that <b>tai64n</b> read the first character of the line.</p> <p><b>tai64n</b> does not allocate any memory after it starts.</p> </dd>
</dl> <h2>TIMESTAMPS</h2>
<p>Timestamps used by <b>tai64n</b> are 12-byte TAI64N labels in external TAI64N format, printed as 24 lowercase hexadecimal characters. You can use <b>tai64nlocal</b>(8) to convert the timestamps to a human-readable format.</p>
<p>For example, the timestamp 4000000037c219bf2ef02e94 refers to the nanosecond beginning exactly 935467455.787492500 seconds after the beginning of 1970 TAI; 37c219bf hexadecimal is 935467455, and 2ef02e94 hexadecimal is 787492500.</p>
<p>The current implementation of <b>tai64n</b> relies on the UNIX gettimeofday library routine to return the current time as the number of TAI seconds since 1970-01-01 00:00:10 TAI. Beware that most gettimeofday implementations are not Y2038-compliant. Furthermore, most clocks are not set accurately.</p> <h2>EXIT CODES</h2>
<p><b>tai64n</b> exits 0 when it sees end of input. It exits 111 without an error message if it has trouble reading stdin or writing stdout.</p> <h2>SEE ALSO</h2>
<p>supervise(8), svc(8), svok(8), svstat(8), svscanboot(8), svscan(8), readproctitle(8), fghack(8), pgrphack(8), multilog(8), tai64nlocal(8), setuidgid(8), envuidgid(8), envdir(8), softlimit(8), setlock(8)</p>
<p>http://cr.yp.to/daemontools.html</p>
