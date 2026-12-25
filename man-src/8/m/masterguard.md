---
title: "masterguard(8)"
name: "masterguard"
section: "8"
letter: "m"
url: "/docs/linux/man/8-masterguard/"
description: "masterguard – Driver for Masterguard UPS equipment"
---

<p>masterguard – Driver for Masterguard UPS equipment</p> <h2>SYNOPSIS</h2>
<p>masterguard -h</p><p>masterguard -a UPS_NAME [OPTIONS]</p><p>Note</p><p>This man page only documents the hardware-specific features of the masterguard driver. For information about the core driver, see <a href="/docs/linux/man/8-nutupsdrv/">nutupsdrv</a>(8).</p><h2>NOTE</h2>
<p>Please note that this driver is deprecated and will not receive new development. If it works for managing your devices — fine, but if you are running it to try setting up a new device, please consider the newer <b><a href="/docs/linux/man/8-nutdrv_qx/">nutdrv_qx</a></b>(8) instead, which should handle all <i>Q*</i> protocol variants for NUT.</p>
<p>Please do also report if your device works with this driver, but <b><a href="/docs/linux/man/8-nutdrv_qx/">nutdrv_qx</a></b>(8) would not actually support it with any subdriver!</p> <h2>SUPPORTED HARDWARE</h2>
<p>This driver supports Masterguard UPS equipment (serial connection only).</p> <h2>EXTRA ARGUMENTS</h2>
<p><b>CS</b></p>
<p>Cancel the shutdown procedure.</p> <h2>AUTHOR</h2>
<p>Michael Spanier &lt;mail@michael-spanier.de&gt;</p> <h2>SEE ALSO</h2> <h3>Newer driver:</h3>
<p><b><a href="/docs/linux/man/8-nutdrv_qx/">nutdrv_qx</a></b>(8)</p> <h3>The core driver:</h3>
<p><b><a href="/docs/linux/man/8-nutupsdrv/">nutupsdrv</a></b>(8)</p> <h3>Internet resources:</h3>
<p>The NUT (Network UPS Tools) home page: https://www.networkupstools.org/historic/v2.8.4/</p>
