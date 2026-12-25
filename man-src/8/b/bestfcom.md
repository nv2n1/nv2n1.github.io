---
title: "bestfcom(8)"
name: "bestfcom"
section: "8"
letter: "b"
url: "/docs/linux/man/8-bestfcom/"
description: "bestfcom – Driver for Best Power Fortress/Ferrups"
---

<p>bestfcom – Driver for Best Power Fortress/Ferrups</p> <h2>SYNOPSIS</h2>
<p>bestfcom -h</p><p>bestfcom -a UPS_NAME [OPTIONS]</p><p>Note</p><p>This man page only documents the hardware-specific features of the bestfcom driver. For information about the core driver, see <a href="/docs/linux/man/8-nutupsdrv/">nutupsdrv</a>(8).</p><h2>SUPPORTED HARDWARE</h2>
<p>Best Power Fortress/Ferrups implementing the Fortress UPS Protocol (f-command set). (For older Fortress units, see <b><a href="/docs/linux/man/8-bestfortress/">bestfortress</a></b>(8).)</p> <h2>EXTRA ARGUMENTS</h2>
<p>This driver does not support any extra settings in the <b>ups.conf</b>(5).</p> <h2>AUTHORS</h2>
<p>•Kent Polk (bestfcom)</p>

<p>•Andreas Wrede, John Stone (bestuferrups)</p>

<p>•Grant Taylor (bestfort)</p>

<p>•Russell Kroll (bestups)</p> <h2>SEE ALSO</h2> <h3>The core driver:</h3>
<p><b><a href="/docs/linux/man/8-nutupsdrv/">nutupsdrv</a></b>(8)</p> <h3>Internet resources:</h3>
<p>The NUT (Network UPS Tools) home page: https://www.networkupstools.org/historic/v2.8.4/</p>
