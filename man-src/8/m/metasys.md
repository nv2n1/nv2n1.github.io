---
title: "metasys(8)"
name: "metasys"
section: "8"
letter: "m"
url: "/docs/linux/man/8-metasys/"
description: "metasys – Driver for Meta System UPS equipment"
---

<p>metasys – Driver for Meta System UPS equipment</p> <h2>SYNOPSIS</h2>
<p>metasys -h</p><p>metasys -a UPS_NAME [OPTIONS]</p><p>Note</p><p>This man page only documents the hardware-specific features of the metasys driver. For information about the core driver, see <a href="/docs/linux/man/8-nutupsdrv/">nutupsdrv</a>(8).</p><h2>SUPPORTED HARDWARE</h2>
<p>The <b>metasys</b> driver was written with the &quot;Meta System UPS Protocol Rev.1.12&quot; kindly supplied from Meta System.</p>
<p>The driver should support all the common features of the UPS models:</p>

<p>•HF Line (/2) 1-8 boards</p>

<p>•HF Millennium (810, 820)</p>

<p>•HF TOP Line (910, 920, 930, 940, 950, 970, 980)</p>

<p>•ECO Network (750, 1000, 1050, 1500, 1800, 2000, 2100, 2500, 3000)</p>

<p>•ECO (305, 308, 311, 511, 516, 519, 522, SX, SXI)</p>

<p>•ally HF (800, 1000, 1250, 1600, 2000, 2500)</p>

<p>•Megaline (1250, 2500, 3750, 5000, 6250, 7500, 8750, 10000)</p> <h2>CABLING</h2>
<p>The needed cable is a standard pin-to-pin serial cable with at least pins 2, 3, and 5 (on DB9 connector) connected.</p> <h2>EXTRA ARGUMENTS</h2>
<p>This driver supports no extra arguments from <b>ups.conf</b>(5).</p> <h2>BUGS</h2>
<p>This driver has been tested on Meta System HF Millennium 820 and ally HF 1000 only.</p>
<p>Any information about the use of the driver with the other listed UPS are really welcome.</p> <h2>AUTHOR</h2>
<p>Fabio Di Niro &lt;blaxwan@users.sourceforge.net&gt;</p> <h2>SEE ALSO</h2> <h3>The core driver:</h3>
<p><b><a href="/docs/linux/man/8-nutupsdrv/">nutupsdrv</a></b>(8)</p> <h3>Internet resources:</h3>
<p>•The NUT (Network UPS Tools) home page: https://www.networkupstools.org/historic/v2.8.4/</p>

<p>•Meta System UPS protocol: https://networkupstools.org/ups-protocols.html#_legrand</p>
