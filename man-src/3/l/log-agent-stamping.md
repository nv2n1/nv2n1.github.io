---
title: "Log::Agent::Stamping(3)"
name: "log-agent-stamping"
section: "3"
letter: "l"
url: "/docs/linux/man/3-log-agent-stamping/"
description: "Log::Agent::Stamping – time-stamping routines"
---

<p>Log::Agent::Stamping – time-stamping routines</p> <h2>SYNOPSIS</h2>
<pre><code> Not intended to be used directly</code></pre><h2>DESCRIPTION</h2>
<p>This package contains routines to generate the leading time-stamping on logged messages. Formats are identified by a name, and the <b>stamping_fn()</b> function converts that name into a CODE ref, defaulting to the &quot;own&quot; format when given an unknown name.</p>
<p>Here are the known formats:</p>

<pre> date      &quot;[Fri Oct 22 16:23:10 1999]&quot;
 none
 own       &quot;99/10/22 16:23:10&quot;
 syslog    &quot;Oct 22 16:23:10&quot;
</pre>
<p>Channels or Drivers which take a &quot;-stampfmt&quot; switch expect either a string giving the format name (e.g. &quot;date&quot;), or a CODE ref. That referenced routine will be called every time we need to compute a time stamp. It should not expect any parameter, and should return a stamping string.</p> <h2>AUTHOR</h2>
<p>Raphael Manfredi <i>&lt;Raphael_Manfredi@pobox.com&gt;</i></p> <h2>SEE ALSO</h2>
<p><b>Log::Agent</b>(3), <b>Log::Agent::Channel</b>(3), <b>Log::Agent::Driver</b>(3).</p>
