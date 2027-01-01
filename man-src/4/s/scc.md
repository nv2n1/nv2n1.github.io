---
title: "scc(4)"
name: "scc"
section: "4"
letter: "s"
url: "/docs/linux/man/4-scc/"
description: "scc – driver for Serial Communications Controllers (SCC) devices"
---

<p><code>scc</code> – driver for Serial Communications Controllers (SCC) devices</p> <h2>SYNOPSIS</h2>
<pre><code>device scc
device uart</code></pre><h2>DESCRIPTION</h2>
<p>The <code>scc</code> device driver provides support for various classes of SCCs. It is an umbrella driver that delegates control of each independent communication channel to subordinate drivers. These subordinate drivers, like uart(4), take care of the details of the communication itself.</p> <h2>HARDWARE</h2>
<p>The <code>scc</code> driver supports the following classes of SCCs:</p>

<ul> <li>SAB82532: Siemens SAB 82532 based serial communications controllers.</li> <li>Z8530: Zilog 8530 based serial communications controllers.</li>
</ul> <h2>SEE ALSO</h2>
<p>puc(4), uart(4)</p> <h2>HISTORY</h2>
<p>The <code>scc</code> device driver first appeared in FreeBSD 7.0.</p> <h2>AUTHORS</h2>
<p>The <code>scc</code> driver and this manual page were written by Marcel Moolenaar &lt;<a href="mailto:marcel@xcllnt.net">marcel@xcllnt.net</a>&gt;.</p>
