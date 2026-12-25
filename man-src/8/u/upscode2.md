---
title: "upscode2(8)"
name: "upscode2"
section: "8"
letter: "u"
url: "/docs/linux/man/8-upscode2/"
description: "upscode2 – Driver for UPScode II compatible UPS equipment"
---

<p>upscode2 – Driver for UPScode II compatible UPS equipment</p> <h2>SYNOPSIS</h2>
<p>upscode2 -h</p><p>upscode2 -a UPS_NAME [OPTIONS]</p><p>Note</p><p>This man page only documents the hardware-specific features of the upscode2 driver. For information about the core driver, see <a href="/docs/linux/man/8-nutupsdrv/">nutupsdrv</a>(8).</p><h2>SUPPORTED HARDWARE</h2>
<p>This driver supports UPS equipment which can be controlled via the UPScode II protocol. This is mainly Fiskars, Powerware equipment, but also some (probably OEM’ed) products from Compaq.</p> <h2>EXTRA ARGUMENTS</h2>
<p>This driver supports the following optional settings in the <b>ups.conf</b>(5):</p>
<p><b>manufacturer</b>=<i>value</i></p>
<p>Autodetection of this parameter is not possible yet (and it probably never will be). Therefore, this user-defined string accepts any name. The default is <i>unknown</i>.</p>
<p><b>input_timeout</b>=<i>value</i></p>
<p>The timeout waiting for a response from the UPS. Some UPS models have shown to be rather slow, resulting in frequent messages about empty responses from the UPS. If you see this, try increasing this value.</p>
<p><b>output_pace</b>=<i>value</i></p>
<p>Delay between characters sent to the UPS. This was added for completeness with the above parameter. It has not shown to be needed yet.</p>
<p><b>baudrate</b>=<i>value</i></p>
<p>The default baudrate is 1200, which is the standard for the UPScode II protocol.</p>
<p><b>full_update_timer</b>=<i>value</i></p>
<p>Number of seconds between collection of normative values.</p>
<p><b>use_crlf</b></p>
<p>Flag to set if commands towards to UPS need to be terminated with CR-LF, and not just CR.</p>
<p><b>use_pre_lf</b></p>
<p>Flag to set if commands towards to UPS need to be introduced with an LF. A Compaq T1500h is known to need this.</p> <h2>COMMANDS</h2>
<p>The driver supports the following commands for those UPSes that support them. The available commands are autodetected during initialization, so you should check availability with <i>upscmd -l</i>.</p>

<p>•test.panel.start - Start UPS self test</p>

<p>•test.battery.start - Start battery self test</p>

<p>•beeper.enable - Enable UPS beeper</p>

<p>•beeper.disable - Disable UPS beeper</p>

<p>•shutdown.return - Shut down in 1 second and wait for power to return</p>

<p>•shutdown.stayoff - Shut down in 1 seconds</p>

<p>•shutdown.reboot - Shut down in 1 seconds and reboot after 1 minute</p>

<p>•shutdown.reboot.graceful - Shut down in 20 seconds and reboot after 1 minute</p> <h2>NOTES</h2>
<p>The Powerware UPS models that this driver has been tested against until now have not returned a value for <i>battery.charge</i>. Therefore, the driver will guesstimate a value based on the nominal battery min/max and the current battery voltage.</p> <h2>AUTHORS</h2>
<p>•Håvard Lygre &lt;hklygre@online.no&gt;</p>

<p>•Niels Baggesen &lt;niels@baggesen.net&gt;</p> <h2>SEE ALSO</h2> <h3>The core driver:</h3>
<p><b><a href="/docs/linux/man/8-nutupsdrv/">nutupsdrv</a></b>(8)</p> <h3>Internet resources:</h3>
<p>The NUT (Network UPS Tools) home page: https://www.networkupstools.org/historic/v2.8.4/</p>
