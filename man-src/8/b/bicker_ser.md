---
title: "bicker_ser(8)"
name: "bicker_ser"
section: "8"
letter: "b"
url: "/docs/linux/man/8-bicker_ser/"
description: "bicker_ser – Driver for Bicker DC UPS via serial port connections"
---

<p>bicker_ser – Driver for Bicker DC UPS via serial port connections</p> <h2>SYNOPSIS</h2>
<p>bicker_ser -h</p><p>bicker_ser -a UPS_NAME [OPTIONS]</p><p>Note</p><p>This man page only documents the hardware-specific features of the bicker_ser driver. For information about the core driver, see <a href="/docs/linux/man/8-nutupsdrv/">nutupsdrv</a>(8).</p><h2>SUPPORTED HARDWARE</h2>
<p><b>bicker_ser</b> supports all Bicker UPSes shipped with the PSZ-1053 extension module such as UPSIC-1205, UPSIC-2403, DC2412-UPS and DC2412-UPS-LD.</p> <h2>CABLING</h2>
<p>The needed cable is a standard pin-to-pin serial cable with pins 2, 3 and 5 (on DB9 connector) connected.</p> <h2>EXTRA ARGUMENTS</h2>
<p>This driver supports no extra arguments from <b>ups.conf</b>(5).</p> <h2>VARIABLES</h2>
<p>Depending on the type of your UPS unit, some of the following variables may be changed with <b><a href="/docs/linux/man/8-upsrw/">upsrw</a></b>(8). If the driver can’t read a variable from the UPS, it will not be made available. Whenever not explicitly stated, any variable can be disabled, in which case the action it performs will not be executed. To disable a variable, set it to an empty value.</p>
<p><b>ups.delay.shutdown</b> (in seconds, default disabled)</p>
<p>If activated and the UPS is in battery mode and the set time has expired, the output will be disabled, and the UPS and energy storage will be disconnected.</p>
<p><b>ups.delay.start</b> (in seconds, default disabled)</p>
<p>If activated and a restart condition switches the UPS output off and on again, the set time is the delay between switching on and off. The time should cause a defined off time so that capacities in the application can be discharged.</p>
<p><b>battery.charge.restart</b> (in percent, default disabled)</p>
<p>If activated and the UPS is off or restarts, the UPS output will not be released until the energy storage device has the set charge state. The energy storage device is charged in the meantime.</p>
<p><b>battery.charge.low</b> (in percent, default 20)</p>
<p>If activated and the UPS is in battery mode and the battery level drops below the set value, a shutdown command via relay event is signaled.</p>
<p><b>experimental.output.current.low</b> (in mA, default 200)</p>
<p>If activated and the UPS is in battery mode and the current drops below the set value, the output of the UPS will shut down and disconnect the energy storage to prevent self-discharge.</p>
<p><b>experimental.ups.delay.shutdown.signal</b> (in seconds, default disabled)</p>
<p>If activated and the UPS is in battery mode and the set time has elapsed, a shutdown command via relay event is signaled.</p>
<p><b>experimental.ups.delay.shutdown.signal.masked</b> (in seconds, default disabled)</p>
<p>If activated and the UPS is in battery mode and the signal at the IN-1 input is high and the set time has expired, a shutdown command via relay event is signaled.</p>
<p><b>experimental.battery.charge.low.empty</b> (in percent, default 20)</p>
<p>This parameter stores the threshold value for the &quot;Battery Empty&quot; signal. Currently this setting is only valid for relay signaling. Cannot be disabled.</p>
<p><b>experimental.ups.relay.mode</b> (default 0x01)</p>
<p>This parameter controls the behavior of the relay in case of different events. Cannot be disabled.</p><p>Available relay modes:</p>
<table> <tr> <td style="vertical-align: top;">0x01</td> <td style="vertical-align: top;">On power fail (normally closed)</td> </tr> <tr> <td style="vertical-align: top;">0x02</td> <td style="vertical-align: top;">On power fail (normally opened)</td> </tr> <tr> <td style="vertical-align: top;">0x03</td> <td style="vertical-align: top;">Shutdown impulse (1 second)</td> </tr> <tr> <td style="vertical-align: top;">0x04</td> <td style="vertical-align: top;">Battery low signal (normally closed)</td> </tr> <tr> <td style="vertical-align: top;">0x05</td> <td style="vertical-align: top;">Battery defect signal (normally closed)</td> </tr>
</table>
 <h2>INSTANT COMMANDS</h2>
<p><b>shutdown.return</b></p>
<p>Turn off the load and return when power is back.</p> <h2>KNOWN ISSUES AND BUGS</h2>
<p><b>ups.delay.shutdown is not honored</b></p>
<p>Although that delay is properly set when sending the shutdown command, it seems some UPS ignore it and use a fixed 2 seconds delay instead.</p> <h2>AUTHOR</h2>
<p>Nicola Fontana &lt;ntd@entidi.it&gt;</p> <h2>SEE ALSO</h2> <h3>The core driver:</h3>
<p><b><a href="/docs/linux/man/8-nutupsdrv/">nutupsdrv</a></b>(8)</p> <h3>Internet resources:</h3>
<p>The NUT (Network UPS Tools) home page: https://www.networkupstools.org/historic/v2.8.4/</p>
