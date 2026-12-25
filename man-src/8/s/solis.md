---
title: "solis(8)"
name: "solis"
section: "8"
letter: "s"
url: "/docs/linux/man/8-solis/"
description: "solis – Driver for Brazilian Microsol SOLIS UPS equipment"
---

<p>solis – Driver for Brazilian Microsol SOLIS UPS equipment</p> <h2>SYNOPSIS</h2>
<p>solis -h</p><p>solis -a UPS_NAME [OPTIONS]</p><p>Note</p><p>This man page only documents the hardware-specific features of the solis driver. For information about the core driver, see <a href="/docs/linux/man/8-nutupsdrv/">nutupsdrv</a>(8).</p><h2>SUPPORTED HARDWARE</h2>
<p>This driver has been tested with:</p>

<p>•Solis 1000 VA</p>

<p>•Solis 1500 VA</p>

<p>•Solis 2000 VA</p>

<p>•Solis 3000 VA</p>

<p>•Back-UPS BZ1200-BR</p>

<p>•Back-UPS BZ2200BI-BR</p>
<p>All Solis models are sinusoidal on-line.</p>
<p>In 2009, Schneider Electric acquired Microsol Technologies, and by 2012, the entire Microsol line of equipment was being sold under the APC brand. Newer devices may be better supported by <b>microsol-apc</b>(8) driver instead.</p> <h2>EXTRA ARGUMENTS</h2>
<p>This driver support the following extra optional settings in the <b>ups.conf</b>(5).</p>
<p><b>battext=</b><i>n</i></p>
<p>Default = 0, no extra battery, where n = Ampere*hour.</p>
<p><b>prgshut=</b><i>n</i></p>
<p>Default = 0, no programmable shutdown; 1 to enable one.</p> <h2>COMMANDS</h2>
<p><b>shutdown.return</b></p>
<p>Shut down in .3 minutes and restart in .3 minutes after that.</p>
<p><b>shutdown.stayoff</b></p>
<p>Shut down in .3 minutes and do not return.</p> <h2>ISSUES</h2>
<p>The APC version of the Microsol protocol is slightly incompatible with the <b>solis</b> driver. As of version 0.62 of the <b>solis</b> driver, the driver will connect to the UPS, but some values are read incorrectly.</p> <h2>AUTHOR</h2>
<p>Silvino B. Magalhães &lt;sbm2yk@gmail.com&gt;</p> <h2>SEE ALSO</h2> <h3>The core driver:</h3>
<p><b><a href="/docs/linux/man/8-nutupsdrv/">nutupsdrv</a></b>(8)</p> <h3>Driver for newer devices under same brand:</h3>
<p><b>microsol-apc</b>(8)</p> <h3>Internet resources:</h3>
<p>The NUT (Network UPS Tools) home page: https://www.networkupstools.org/historic/v2.8.4/</p>
