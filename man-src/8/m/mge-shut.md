---
title: "mge-shut(8)"
name: "mge-shut"
section: "8"
letter: "m"
url: "/docs/linux/man/8-mge-shut/"
description: "mge-shut – Driver for SHUT Protocol UPS equipment"
---

<p>mge-shut – Driver for SHUT Protocol UPS equipment</p> <h2>SYNOPSIS</h2>
<p>mge-shut -h</p><p>mge-shut -a UPS_NAME [OPTIONS]</p><p>Note</p><p>This man page only documents the hardware-specific features of the mge-shut driver. For information about the core driver, see <a href="/docs/linux/man/8-nutupsdrv/">nutupsdrv</a>(8).</p><h2>SUPPORTED HARDWARE</h2>
<p>mge-shut supports all recent Eaton, MGE and Dell UPS models which use the SHUT (Serial HID UPS Transfer) protocol.</p>
<p>Older MGE models, such as Pulsar ESV+, Pulsar EX and Pulsar ES+, use the U-Talk protocol and should use the mge-utalk driver.</p> <h2>EXTRA ARGUMENTS</h2>
<p>This driver also supports the following optional settings:</p>
<p><b>lowbatt</b>=<i>num</i></p>
<p>Set the low battery warning threshold at which shutdown is initiated by <b><a href="/docs/linux/man/8-upsmon/">upsmon</a></b>(8).</p><p>The factory default value is 30 (in percent), and can be settable depending on the exact model.</p> <p><b>offdelay</b>=<i>num</i></p>
<p>Set the timer before the UPS is turned off after the kill power command is sent (via the -k switch).</p><p>The default value is 20 (in seconds). Usually this <b>must be lower</b> than <i>ondelay</i>, but the driver will <b>not</b> warn you upon startup if it isn’t.</p> <p><b>ondelay</b>=<i>num</i></p>
<p>Set the timer for the UPS to switch on in case the power returns after the kill power command had been sent but before the actual switch off. This ensures the machines connected to the UPS are, in all cases, rebooted after a power failure.</p><p>The default value is 30 (in seconds). Usually this <b>must be greater</b> than offdelay, but the driver will <b>not</b> warn you upon startup if it isn’t. Some UPSes will restart no matter what, even if the power is (still) out at the moment this timer elapses. In that case, you could try if setting <i>ondelay = -1</i> in <b>ups.conf</b> helps.</p>

<p><br/>
<b>Warning</b>
<br/>
ondelay parameter was set in ten seconds unit in the legacy mge-shut driver ( 3 for 30 seconds) . It is now set in seconds ( 30 for 30 seconds). Make sure you use the correct unit in your configuration.</p> <p><b>notification</b>=<i>num</i></p>
<p>Set notification type to <i>1</i> (no), <i>2</i> (light) or <i>3</i> (yes).</p><p>This argument is ignored. It is only here for backward compatibility.</p> <h2>KNOWN ISSUES</h2> <h3>Repetitive timeout and staleness</h3>
<p>Some models tend to be unresponsive with the default polling frequency. The result is that you have some &quot;data stale&quot; errors in your system log.</p>
<p>In this case, simply modify the general parameter pollinterval to a higher value (like <i>10</i> for 10 seconds). This should solve the issue.</p>
<p>Using <i>notification=3</i> might also help.</p> <h2>AUTHOR</h2>
<p>Arnaud Quette</p> <h2>SEE ALSO</h2> <h3>The core driver</h3>
<p><b><a href="/docs/linux/man/8-nutupsdrv/">nutupsdrv</a></b>(8)</p> <h3>Internet resources</h3>
<p>The NUT (Network UPS Tools) home page: https://www.networkupstools.org/historic/v2.8.4/</p>
