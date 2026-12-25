---
title: "bestfortress(8)"
name: "bestfortress"
section: "8"
letter: "b"
url: "/docs/linux/man/8-bestfortress/"
description: "bestfortress – Driver for old Best Fortress UPS equipment"
---

<p>bestfortress – Driver for old Best Fortress UPS equipment</p> <h2>SYNOPSIS</h2>
<p>bestfortress -h</p><p>bestfortress -a UPS_NAME [OPTIONS]</p><p>Note</p><p>This man page only documents the hardware-specific features of the bestfortress driver. For information about the core driver, see <a href="/docs/linux/man/8-nutupsdrv/">nutupsdrv</a>(8).</p><h2>SUPPORTED HARDWARE</h2>
<p>This driver supports old Best Fortress UPS equipment using a serial connection.</p>
<p>One example is the &quot;Fortress LI660&quot;, sold in (at least) 1995.</p> <h2>EXTRA ARGUMENTS</h2>
<p>This driver supports the following optional settings in the <b>ups.conf</b>(5):</p>
<p><b>baudrate</b>=<i>num</i></p>
<p>Set the speed of the serial connection — 1200, 2400, 4800 or 9600.</p>
<p><b>max_load</b>=<i>VA</i></p>
<p>Set the full-scale value of the <b>ups.load</b> variable.</p> <h2>AUTHORS</h2>
<p>•Holger Dietze &lt;holger.dietze@advis.de&gt;</p>

<p>•Stuart D. Gathman &lt;stuart@bmsi.com&gt;</p> <h2>SEE ALSO</h2> <h3>The core driver:</h3>
<p><b><a href="/docs/linux/man/8-nutupsdrv/">nutupsdrv</a></b>(8)</p> <h3>The newer Best Power drivers:</h3>
<p><b><a href="/docs/linux/man/8-bestups/">bestups</a></b>(8), <b><a href="/docs/linux/man/8-bestuferrups/">bestuferrups</a></b>(8), <b><a href="/docs/linux/man/8-bestfcom/">bestfcom</a></b>(8)</p> <h3>Internet resources:</h3>
<p>The NUT (Network UPS Tools) home page: https://www.networkupstools.org/historic/v2.8.4/</p>
