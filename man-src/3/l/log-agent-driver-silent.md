---
title: "Log::Agent::Driver::Silent(3)"
name: "log-agent-driver-silent"
section: "3"
letter: "l"
url: "/docs/linux/man/3-log-agent-driver-silent/"
description: "Log::Agent::Driver::Silent – silent logging driver for Log::Agent"
---

<p>Log::Agent::Driver::Silent – silent logging driver for Log::Agent</p> <h2>SYNOPSIS</h2>
<pre><code> use Log::Agent;
 require Log::Agent::Driver::Silent;
 my $driver = Log::Agent::Driver::Silent-&gt;make();
 logconfig(-driver =&gt; $driver);</code></pre><h2>DESCRIPTION</h2>
<p>The silent logging driver remaps most of the <b>logxxx()</b> operations to NOPs. Only <b>logconfess()</b> and <b>logdie()</b> respectively call <b>Carp::confess()</b> and <b>die()</b>.</p> <h2>CHANNELS</h2>
<p>All the channels go to /dev/null, so to speak.</p> <h2>AUTHOR</h2>
<p>Raphael Manfredi <i>&lt;Raphael_Manfredi@pobox.com&gt;</i></p> <h2>SEE ALSO</h2>
<p><b>Log::Agent::Driver</b>(3), <b>Log::Agent</b>(3).</p>
