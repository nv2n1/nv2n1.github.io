---
title: "liebert(8)"
name: "liebert"
section: "8"
letter: "l"
url: "/docs/linux/man/8-liebert/"
description: "liebert – Driver for Liebert contact-closure UPS equipment"
---

<p>liebert – Driver for Liebert contact-closure UPS equipment</p> <h2>SYNOPSIS</h2>
<p>liebert -h</p><p>liebert -a UPS_NAME [OPTIONS]</p><p>Note</p><p>This man page only documents the hardware-specific features of the liebert driver. For information about the core driver, see <a href="/docs/linux/man/8-nutupsdrv/">nutupsdrv</a>(8).</p><h2>SUPPORTED HARDWARE</h2>
<p>This driver supports some Liebert UPS equipment with a contact-closure interface. This includes the UPStation GXT2 with their contact-closure cable.</p>
<p>The smart mode (&quot;Multilink&quot;) cable is NOT supported by this driver.</p> <h2>EXTRA ARGUMENTS</h2>
<p>This driver does not support any extra settings in the <b>ups.conf</b>(5).</p> <h2>BUGS</h2>
<p>This driver does not yet support shutdowns by raising DTR. Be aware that shutdowns are not possible with the stock contact-closure cable. You may have to build another cable with DTR connected through to the UPS for it to work.</p>
<p>There is no way for this driver to detect the hardware or cable. It will start up successfully even if no UPS is present. This is a fundamental limitation of any contact-closure driver.</p> <h2>SEE ALSO</h2> <h3>The core driver:</h3>
<p><b><a href="/docs/linux/man/8-nutupsdrv/">nutupsdrv</a></b>(8)</p> <h3>Internet resources:</h3>
<p>The NUT (Network UPS Tools) home page: https://www.networkupstools.org/historic/v2.8.4/</p>
