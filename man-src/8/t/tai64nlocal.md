---
title: "tai64nlocal(8)"
name: "tai64nlocal"
section: "8"
letter: "t"
url: "/docs/linux/man/8-tai64nlocal/"
description: "tai64nlocal – converts precise TAI64N timestamps to a human-readable format."
---

<p>tai64nlocal – converts precise TAI64N timestamps to a human-readable format.</p> <h2>SYNOPSIS</h2>
<pre><code>tai64nlocal</code></pre><h2>DESCRIPTION</h2>
<p><b>tai64nlocal</b> reads lines from stdin. If a line does not begin with @, <b>tai64nlocal</b> writes it to stdout without change. If a line begins with @, <b>tai64nlocal</b> looks for a timestamp after the @, in the format printed by <b>tai64n</b>(8), and writes the line to stdout with the timestamp converted to local time in ISO format: YYYY-MM-DD HH:MM:SS.SSSSSSSSS.</p>
<p>For example, in the US/Pacific time zone, the input line</p>
<p> <br/> @4000000037c219bf2ef02e94 mark</p>
<p>should be printed as</p>
<p> <br/> 1999-08-23 21:03:43.787492500 mark</p>
<p>Beware, however, that the current implementation of <b>tai64nlocal</b> relies on the UNIX localtime library routine to find the local time. Some localtime implementations use a broken time scale that does not account for leap seconds. On systems that use the Olson tz library (with an up-to-date leap-second table), you can fix this problem by setting your time zone to, e.g, right/US/Pacific instead of US/Pacific.</p>
<p>Beware also that most localtime implementations are not Y2038-compliant.</p>
<p><b>tai64nlocal</b> does not allocate any memory after it starts, except possibly inside localtime.</p> <h2>EXIT CODES</h2>
<p><b>tai64nlocal</b> exits 0 when it sees end of input. It exits 111 without an error message if it has trouble reading stdin or writing stdout.</p> <h2>SEE ALSO</h2>
<p>supervise(8), svc(8), svok(8), svstat(8), svscanboot(8), svscan(8), readproctitle(8), fghack(8), pgrphack(8), multilog(8), tai64n(8), setuidgid(8), envuidgid(8), envdir(8), softlimit(8), setlock(8)</p>
<p>http://cr.yp.to/daemontools.html</p>
