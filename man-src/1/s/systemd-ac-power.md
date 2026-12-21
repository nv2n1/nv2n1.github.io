---
title: "systemd-ac-power(1)"
name: "systemd-ac-power"
section: "1"
letter: "s"
url: "/docs/linux/man/1-systemd-ac-power/"
description: "systemd-ac-power – Report whether we are connected to an external power source"
---

<p>systemd-ac-power – Report whether we are connected to an external power source</p> <h2>SYNOPSIS</h2>
<pre><code>systemd-ac-power [OPTIONS...]</code></pre><h2>DESCRIPTION</h2>
<p><b>systemd-ac-power</b> may be used to check whether the system is running on AC power or not. By default, it will simply return success (if we can detect that we are running on AC power) or failure, with no output. This can be useful for example to debug <i>ConditionACPower=</i> (see <b>systemd.unit</b>(5)).</p> <h2>OPTIONS</h2>
<p>The following options are understood:</p>
<p><b>-v</b>, <b>--verbose</b></p>
<p>Show result as text instead of just returning success or failure.</p><p>Added in version 253.</p> <p><b>--low</b></p>
<p>Instead of showing AC power state, show low battery state. In this case, will return zero if all batteries are currently discharging and below 5% of maximum charge. Returns non-zero otherwise.</p><p>Added in version 254.</p> <p><b>-h</b>, <b>--help</b></p>
<p>Print a short help text and exit.</p>
<p><b>--version</b></p>
<p>Print a short version string and exit.</p> <h2>EXIT STATUS</h2>
<p>On success (running on AC power), 0 is returned, a non-zero failure code otherwise.</p> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/1-systemd/">systemd</a></b>(1)</p>
