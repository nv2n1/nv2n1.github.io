---
title: "belkin(8)"
name: "belkin"
section: "8"
letter: "b"
url: "/docs/linux/man/8-belkin/"
description: "belkin – Driver for Belkin serial UPS equipment"
---

<p>belkin – Driver for Belkin serial UPS equipment</p> <h2>SYNOPSIS</h2>
<p>belkin -h</p><p>belkin -a UPS_NAME [OPTIONS]</p><p>Note</p><p>This man page only documents the hardware-specific features of the belkin driver. For information about the core driver, see <a href="/docs/linux/man/8-nutupsdrv/">nutupsdrv</a>(8).</p><h2>SUPPORTED HARDWARE</h2>
<p>The <b>belkin</b> driver is known to support the Regulator Pro 525 (F6C525-SER). Other similar models such as the 425 and 625 should also work.</p>
<p>The Trust UPS and older Belkin units are not supported.</p>
<p>This driver only supports serial connections. If your UPS has a USB port, please consult the Hardware Compatibility List (HCL) to see which of the USB drivers you should use.</p> <h2>EXTRA ARGUMENTS</h2>
<p>This driver does not support any extra settings in the <b>ups.conf</b>(5).</p> <h2>BUGS</h2>
<p>There are dragons lurking within the protocol to this UPS. I have one that essentially behaves like a glorified power strip due to some invasive probing on my part. Don’t mess with it directly.</p>

<p><br/>
<b>Note</b></p><p>the driver doesn’t go anywhere near these character sequences, so it won’t zap your UPS. I only mention this here as yet another reminder of the perils of closed hardware.</p>
 <h2>SEE ALSO</h2> <h3>The core driver:</h3>
<p><b><a href="/docs/linux/man/8-nutupsdrv/">nutupsdrv</a></b>(8)</p> <h3>Other Belkin drivers:</h3>
<p><b><a href="/docs/linux/man/8-belkinunv/">belkinunv</a></b>(8), <b><a href="/docs/linux/man/8-blazer_ser/">blazer_ser</a></b>(8), <b><a href="/docs/linux/man/8-blazer_usb/">blazer_usb</a></b>(8), <b><a href="/docs/linux/man/8-usbhid-ups/">usbhid-ups</a></b>(8)</p> <h3>Internet resources:</h3>
<p>The NUT (Network UPS Tools) home page: https://www.networkupstools.org/historic/v2.8.4/</p>
