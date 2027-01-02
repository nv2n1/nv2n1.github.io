---
title: "Log::Agent::Driver::Datum(3)"
name: "log-agent-driver-datum"
section: "3"
letter: "l"
url: "/docs/linux/man/3-log-agent-driver-datum/"
description: "Log::Agent::Driver::Datum – interceptor driver to cooperate with Carp::Datum"
---

<p>Log::Agent::Driver::Datum – interceptor driver to cooperate with Carp::Datum</p> <h2>SYNOPSIS</h2>
<pre><code>NONE</code></pre><h2>DESCRIPTION</h2>
<p>The purpose of the interceptor is to cooperate with Carp::Datum by emitting traces to the debug channel via Carp::Datum's traces facilities.</p>
<p>This driver is automatically installed by Log::Agent when Carp::Datum is in use and debug was activated through it.</p> <h2>AUTHOR</h2>
<p>Raphael Manfredi <i>&lt;Raphael_Manfredi@pobox.com&gt;</i></p> <h2>SEE ALSO</h2>
<p><b>Carp::Datum</b>(3).</p>
