---
title: "everups(8)"
name: "everups"
section: "8"
letter: "e"
url: "/docs/linux/man/8-everups/"
description: "everups – Driver for Ever UPS models"
---

<p>everups – Driver for Ever UPS models</p> <h2>SYNOPSIS</h2>
<p>everups -h</p><p>everups -a UPS_NAME [OPTIONS]</p><p>Note</p><p>This man page only documents the hardware-specific features of the everups driver. For information about the core driver, see <a href="/docs/linux/man/8-nutupsdrv/">nutupsdrv</a>(8).</p><h2>SUPPORTED HARDWARE</h2>
<p>This driver should recognize the NET *-DPC and AP *-PRO models.</p> <h2>EXTRA ARGUMENTS</h2>
<p>This driver does not support any extra settings in the <b>ups.conf</b>(5).</p> <h2>BUGS</h2>
<p>This UPS can only switch off the load if it’s running on battery. This means you may be vulnerable to power races if your shutdown scripts don’t sleep and force a reboot.</p> <h2>AUTHOR</h2>
<p>Bartek Szady &lt;bszx@bszxdomain.edu.eu.org&gt;</p> <h2>SEE ALSO</h2> <h3>The core driver:</h3>
<p><b><a href="/docs/linux/man/8-nutupsdrv/">nutupsdrv</a></b>(8)</p> <h3>Internet resources:</h3>
<p>The NUT (Network UPS Tools) home page: https://www.networkupstools.org/historic/v2.8.4/</p>
