---
title: "sms_ser(8)"
name: "sms_ser"
section: "8"
letter: "s"
url: "/docs/linux/man/8-sms_ser/"
description: "sms_ser – Driver for SMS UPS Protocol 1Phase."
---

<p>sms_ser – Driver for SMS UPS Protocol 1Phase.</p> <h2>SYNOPSIS</h2>
<p>sms_ser -h</p><p>sms_ser -a UPS_NAME [OPTIONS]</p><p>Note</p><p>This man page only documents the hardware-specific features of the sms_ser driver. For information about the core driver, see <a href="/docs/linux/man/8-nutupsdrv/">nutupsdrv</a>(8), and for the technical background check the docs/sms-brazil-protocol.txt file in NUT sources.</p><p>Note</p><p>Given the proximity of this protocol to Megatec Qx family, this driver may later become part of nutdrv_qx collection.</p><h2>SUPPORTED HARDWARE</h2>
<p>sms_ser supports only the &quot;sms 1phase&quot; SMS Product, as described in the monofasico.xml file delivered with the device.</p>
<p>Other SMS protocols (for their other products) are not supported by this driver.</p> <h2>AUTHOR</h2>
<p>Alex W. Baulé</p> <h2>SEE ALSO</h2> <h3>The core driver</h3>
<p><b><a href="/docs/linux/man/8-nutupsdrv/">nutupsdrv</a></b>(8)</p> <h3>Internet resources</h3>
<p>The NUT (Network UPS Tools) home page: https://www.networkupstools.org/historic/v2.8.4/</p>
