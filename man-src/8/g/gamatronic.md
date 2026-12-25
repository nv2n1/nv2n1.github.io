---
title: "gamatronic(8)"
name: "gamatronic"
section: "8"
letter: "g"
url: "/docs/linux/man/8-gamatronic/"
description: "gamatronic – Driver for Gamatronic UPS equipment"
---

<p>gamatronic – Driver for Gamatronic UPS equipment</p> <h2>SYNOPSIS</h2>
<p>gamatronic -h</p><p>gamatronic -a UPS_NAME [OPTIONS]</p><p>Note</p><p>This man page only documents the hardware-specific features of the gamatronic driver. For information about the core driver, see <a href="/docs/linux/man/8-nutupsdrv/">nutupsdrv</a>(8).</p><h2>SUPPORTED HARDWARE</h2>
<p>Various — Rebuilt to work with Gamatronic UPS Units, but should recognize any UPS that speaks the SEC protocol at 1200-19200 bps.</p> <h2>EXTRA ARGUMENTS</h2>
<p>This driver does not support any extra settings in the <b>ups.conf</b>(5).</p> <h2>AUTHOR</h2>
<p>Nadav Moskovitch &lt;blutz@walla.com&gt;</p> <h2>SEE ALSO</h2> <h3>The core driver</h3>
<p><b><a href="/docs/linux/man/8-nutupsdrv/">nutupsdrv</a></b>(8)</p> <h3>Internet resources</h3>
<p>The NUT (Network UPS Tools) home page: https://www.networkupstools.org/historic/v2.8.4/</p>
