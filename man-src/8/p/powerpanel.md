---
title: "powerpanel(8)"
name: "powerpanel"
section: "8"
letter: "p"
url: "/docs/linux/man/8-powerpanel/"
description: "powerpanel – Driver for serial PowerPanel Plus compatible UPS equipment"
---

<p>powerpanel – Driver for serial PowerPanel Plus compatible UPS equipment</p> <h2>SYNOPSIS</h2>
<p>powerpanel -h</p><p>powerpanel -a UPS_NAME [OPTIONS]</p><p>Note</p><p>This man page only documents the hardware-specific features of the powerpanel driver. For information about the core driver, see <a href="/docs/linux/man/8-nutupsdrv/">nutupsdrv</a>(8).</p><h2>SUPPORTED HARDWARE</h2>
<p>This driver supports CyberPower BC1200, PR2200 and many other similar devices, both for the text and binary protocols. The driver will autodetect which protocol is used.</p>
<p>If your Cyber Power Systems UPS has a USB port, you may wish to use the <b><a href="/docs/linux/man/8-usbhid-ups/">usbhid-ups</a></b>(8) driver. The <b><a href="/docs/linux/man/8-snmp-ups/">snmp-ups</a></b>(8) driver supports several network cards via SNMP.</p> <h2>EXTRA ARGUMENTS</h2>
<p>This driver supports the following optional settings in <b>ups.conf</b>(5):</p>
<p><b>protocol=</b>[<i>text,binary</i>]</p>
<p>Override the default autodetection of the protocol.</p>
<p><b>manufacturer=</b><i>value</i></p>
<p>If you don’t like the autodetected value, you can override this by setting it here.</p>
<p><b>model=</b><i>value</i></p>
<p>Like manufacturer above.</p>
<p><b>serial=</b><i>value</i></p>
<p>Like manufacturer above.</p>
<p><b>ondelay=</b><i>value</i></p>
<p>Time to wait before switching on the UPS (1 - 9999 minutes, 0=indefinite). Only available with the text protocol driver (see Support Status).</p>
<p><b>offdelay=</b><i>value</i></p>
<p>Time to wait before shutting down the UPS (6 - 600 seconds). Values below 60 seconds will be truncated to 6 seconds intervals, values above 60 seconds to 60 seconds intervals. Only available with the text protocol driver (see Support Status).</p> <h2>VARIABLES</h2>
<p>Depending on the type of your UPS unit, some of the following variables may be changed with <b><a href="/docs/linux/man/8-upsrw/">upsrw</a></b>(8). If the driver can’t read a variable from the UPS, it will not be made available.</p>
<p><b>input.transfer.high</b></p>
<p>writable: high transfer voltage point in V</p>
<p><b>input.transfer.low</b></p>
<p>writable: low transfer voltage point in V</p>
<p><b>battery.charge.low</b></p>
<p>writable: remaining battery charge percentage for low battery warning</p>
<p><b>output.voltage.nominal</b></p>
<p>writable: nominal output voltage in V</p>
<p><b>ups.start.battery</b></p>
<p>writable: allow cold start from battery</p> <h2>COMMANDS</h2>
<p>Depending on the type of your UPS unit, some of the following commands may be available.</p>

<p>•test.battery.start.quick, test.battery.stop</p>

<p>•beeper.enable, beeper.disable, beeper.toggle</p>

<p>•shutdown.return, shutdown.reboot, shutdown.stayoff</p>
<p>On many devices, these commands are unreliable, so before using them you must verify that these work as expected (see Shutdown Issues).</p>

<p>•shutdown.stop</p> <h2>SUPPORT STATUS</h2>
<p>Vendor support is absent for this driver, so if you need some features that are currently not available, provide ample documentation on what the driver should sent to the UPS in order to make this work. If more information would be available on the binary protocol, it would probably be possible to make <i>ondelay</i> and <i>offdelay</i> configurable. So far, nobody has taken the time to investigate what we should tell the UPS to make this work, and CyberPower isn’t willing to share this with us.</p> <h2>SHUTDOWN ISSUES</h2>
<p>If the <b>shutdown.return</b> command on your UPS doesn’t seem to work, chances are that your UPS is an older model. Try a couple of different settings for <i>offdelay</i>. If no value in the range 6..600 works, your UPS likely doesn’t support this. In order to get the expected behaviour, it requires <b>shutdown.stayoff</b> (when on battery) and <b>shutdown.reboot</b> (when on mains). The driver will automatically fallback to these commands if <b>shutdown.return</b> fails, and tries to detect which one should be used when called with the <i>-k</i> option (or through <b>upsdrvctl shutdown</b>).</p>
<p>This isn’t bullet-proof, however, and you should be prepared that the power will either not be shutdown or that it doesn’t return when the power comes back. All models supported by the binary protocol and many supported through the text protocol are affected by this.</p> <h2>KNOWN PROBLEMS</h2>
<p>The CyberPower OP series don’t offer direct voltage, charge, frequency and temperature readings. Instead, they will return a binary value that needs conversion to the actual value.</p>
<p>The exact conversion needed is unknown at the time of this writing, hence an estimation was made based om readings from actual devices. This may (probably will) be off, possibly a lot. Unless you can tell us the exact mapping between values from the UPS and actual readings, don’t bother to complain. We’ve done the best we can based on the limited information available. Remember, a UPS isn’t a measuring instrument.</p> <h2>AUTHORS</h2>
<p>Arjen de Korte &lt;arjen@de-korte.org&gt;, Doug Reynolds &lt;mav@wastegate.net&gt;</p> <h2>SEE ALSO</h2> <h3>The core driver:</h3>
<p><b><a href="/docs/linux/man/8-nutupsdrv/">nutupsdrv</a></b>(8)</p> <h3>Other drivers:</h3>
<p><b><a href="/docs/linux/man/8-usbhid-ups/">usbhid-ups</a></b>(8), <b><a href="/docs/linux/man/8-snmp-ups/">snmp-ups</a></b>(8)</p> <h3>Internet resources:</h3>
<p>The NUT (Network UPS Tools) home page: https://www.networkupstools.org/historic/v2.8.4/</p>
