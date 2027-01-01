---
title: "adjtimexconfig(8)"
name: "adjtimexconfig"
section: "8"
letter: "a"
url: "/docs/linux/man/8-adjtimexconfig/"
description: "adjtimexconfig – find kernel clock variables and save for reboots"
---

<p>adjtimexconfig – find kernel clock variables and save for reboots</p> <h2>SYNOPSIS</h2>
<pre><code>/usr/sbin/adjtimexconfig</code></pre><h2>DESCRIPTION</h2>
<p>This script uses <b><a href="/docs/linux/man/8-adjtimex/">adjtimex</a></b>(8) to find values for the kernel variables <b>tick</b> and <b>frequency</b> that will make the system clock approximately agree with the CMOS clock. It then saves these values in the configuration file <i>/etc/default/adjtimex</i> so the settings will be restored on every boot, when <i>/etc/init.d/adjtimex</i>, or systemd adjtimex.service, runs.</p>
<p><i>adjtimexconfig</i> uses the drift rate recorded in <i>/etc/adjtime</i> to adjust the times it reads from the CMOS clock. If you find the CMOS clock has a systematic drift, read the <b><a href="/docs/linux/man/8-clock/">clock</a></b>(8) or <b><a href="/docs/linux/man/8-hwclock/">hwclock</a></b>(8) manual page, modify <i>/etc/adjtime</i> as required, and run <b>adjtimexconfig</b> again.</p> <h2>AUTHOR</h2>
<p>Michael Meskes &lt;meskes@debian.org&gt;.</p> <h2>FILES</h2>
<pre><i>/etc/default/adjtimex</i>
<i>/etc/init.d/adjtimex</i>
<i>/lib/systemd/system/adjtimex.service</i></pre> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/8-adjtimex/">adjtimex</a></b>(8), <b><a href="/docs/linux/man/8-clock/">clock</a></b>(8), <b><a href="/docs/linux/man/8-hwclock/">hwclock</a></b>(8), <b><a href="/docs/linux/man/8-ntpd/">ntpd</a></b>(8)</p>
