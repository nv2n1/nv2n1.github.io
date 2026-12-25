---
title: "ve-direct(8)"
name: "ve-direct"
section: "8"
letter: "v"
url: "/docs/linux/man/8-ve-direct/"
description: "ve-direct – Driver for Victron UPS unit running on VE.Direct serial protocol"
---

<p>ve-direct – Driver for Victron UPS unit running on VE.Direct serial protocol</p> <h2>SYNOPSIS</h2>
<p>ve-direct -h</p><p>ve-direct -a UPS_NAME [OPTIONS]</p><p>Note</p><p>This man page only documents the hardware-specific features of the ve-direct driver. For information about the core driver, see <a href="/docs/linux/man/8-nutupsdrv/">nutupsdrv</a>(8).</p><h2>SUPPORTED HARDWARE</h2>
<p>The ve-direct driver should recognize all Victron models that use a serial VE.Direct protocol at 19200 bps.</p> <h2>CABLING</h2>
<p>Use Victron provided USB or serial cable to connect your Victron UPS.</p> <h2>EXTRA ARGUMENTS</h2>
<p>This driver supports the following optional setting in the <b>ups.conf</b>(5):</p>
<p><b>modelname</b>=<i>name</i></p>
<p>Set model name</p> <h2>BUGS</h2>
<p>The HEX protocol is not supported at the moment.</p> <h2>AUTHOR</h2>
<p>Petr Kubanek &lt;kubanek@fzu.cz&gt;</p> <h2>SEE ALSO</h2> <h3>The core driver:</h3>
<p><b><a href="/docs/linux/man/8-nutupsdrv/">nutupsdrv</a></b>(8)</p> <h3>Internet resources:</h3>
<p>The NUT (Network UPS Tools) home page: https://www.networkupstools.org/historic/v2.8.4/</p>
