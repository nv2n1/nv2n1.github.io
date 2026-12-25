---
title: "rhino(8)"
name: "rhino"
section: "8"
letter: "r"
url: "/docs/linux/man/8-rhino/"
description: "rhino – Driver for Brazilian Microsol RHINO UPS equipment"
---

<p>rhino – Driver for Brazilian Microsol RHINO UPS equipment</p> <h2>SYNOPSIS</h2>
<p>rhino -h</p><p>rhino -a UPS_NAME [OPTIONS]</p><p>Note</p><p>This man page only documents the hardware-specific features of the rhino driver. For information about the core driver, see <a href="/docs/linux/man/8-nutupsdrv/">nutupsdrv</a>(8).</p><h2>SUPPORTED HARDWARE</h2>
<p>This driver has been tested with:</p>

<p>•Rhino 6000 VA</p>

<p>•Rhino 7500 VA</p>

<p>•Rhino 10000 VA</p>

<p>•Rhino 20000 VA</p>
<p>All Rhino models are sinusoidal on-line.</p> <h2>EXTRA ARGUMENTS</h2>
<p>This driver support the following extra optional settings in <b>ups.conf</b>(5):</p>
<p><b>battext=</b><i>n</i></p>
<p>Default = 0, no extra battery, where n = Ampere*hour.</p> <h2>COMMANDS</h2>
<p><b>load.on</b></p>
<p>Turn on the load immediately.</p>
<p><b>load.off</b></p>
<p>Turn off the load immediately.</p>
<p><b>bypass.start</b></p>
<p>Put the UPS in bypass mode.</p>
<p><b>bypass.stop</b></p>
<p>Put the UPS out of bypass mode.</p>
<p><b>shutdown.stayoff</b></p>
<p>Shut down in 3 minutes and do not return.</p> <h2>AUTHOR</h2>
<p>Silvino B. Magalhães &lt;sbm2yk@gmail.com&gt;</p> <h2>SEE ALSO</h2> <h3>The core driver:</h3>
<p><b><a href="/docs/linux/man/8-nutupsdrv/">nutupsdrv</a></b>(8)</p> <h3>Internet resources:</h3>
<p>The NUT (Network UPS Tools) home page: https://www.networkupstools.org/historic/v2.8.4/</p>
