---
title: "safenet(8)"
name: "safenet"
section: "8"
letter: "s"
url: "/docs/linux/man/8-safenet/"
description: "safenet – Driver for SafeNet compatible UPS equipment"
---

<p>safenet – Driver for SafeNet compatible UPS equipment</p> <h2>SYNOPSIS</h2>
<p>safenet -h</p><p>safenet -a UPS_NAME [OPTIONS]</p><p>Note</p><p>This man page only documents the hardware-specific features of the safenet driver. For information about the core driver, see <a href="/docs/linux/man/8-nutupsdrv/">nutupsdrv</a>(8).</p><h2>SUPPORTED HARDWARE</h2>
<p>This driver supports UPS equipment which can be controlled via SafeNet v1.0 for Windows (serial interface only).</p> <h2>EXTRA ARGUMENTS</h2>
<p>This driver supports the following optional settings in the <b>ups.conf</b>(5) file:</p>
<p><b>manufacturer=</b><i>value</i></p>
<p>Autodetection of this parameter is not possible yet (and it probably never will be). Therefore, this user-defined string accepts any name. The default is <i>unknown</i>.</p>
<p><b>modelname=</b><i>value</i></p>
<p>Like manufacturer above. The default is <i>unknown</i>.</p>
<p><b>serialnumber=</b><i>value</i></p>
<p>Like manufacturer above. The default is <i>unknown</i>.</p>
<p><b>ondelay=</b><i>value</i></p>
<p>Time to wait before switching on the UPS (minutes). Defaults to 1 minute.</p>
<p><b>offdelay=</b><i>value</i></p>
<p>Time to wait before shutting down the UPS (seconds). Defaults to 30 seconds.</p> <h2>INSTANT COMMANDS</h2>
<p>This driver supports some instant commands (see <b><a href="/docs/linux/man/8-upscmd/">upscmd</a></b>(8)):</p>
<p><b>test.battery.start</b></p>
<p>Start UPS self test</p>
<p><b>test.battery.stop</b></p>
<p>Cancel UPS self test</p>
<p><b>test.failure.start</b></p>
<p>Start simulated power failure</p>
<p><b>test.failure.stop</b></p>
<p>Cancel simulated power failure</p>
<p><b>beeper.enable</b></p>
<p>Enable the UPS beeper</p>
<p><b>beeper.mute</b></p>
<p>Temporarily mute the UPS beeper</p>
<p><b>beeper.toggle</b></p>
<p>Toggle the UPS beeper</p>
<p><b>shutdown.return</b></p>
<p>Turn off the load and wait for the power to return. Uses the timer defined by <b>offdelay</b>.</p>
<p><b>shutdown.reboot</b></p>
<p>Turn off the load and return. Uses the timers defined by <b>offdelay</b> and <b>ondelay</b>.</p> <h2>KNOWN PROBLEMS</h2>
<p>If you run the <b>shutdown.return</b> command with mains present, the output may stay on or switch off and not back on again. The <b>shutdown.reboot</b> command will unconditionally switch on the load again (with or without mains present).</p>
<p>If the driver is called with the <i>-k</i> option (or through <b>upsdrvctl shutdown</b>) it tries to detect which command should be used in an attempt to stay off until mains is present again or to cycle the output if the power returned in the mean time. This isn’t bullet-proof, and you should be prepared that the power will either not be shutdown, or that it doesn’t return when the power comes back.</p> <h2>AUTHOR</h2>
<p>Arjen de Korte &lt;adkorte-guest at alioth.debian.org&gt;</p> <h2>SEE ALSO</h2> <h3>The core driver:</h3>
<p><b><a href="/docs/linux/man/8-nutupsdrv/">nutupsdrv</a></b>(8)</p> <h3>Internet resources:</h3>
<p>The NUT (Network UPS Tools) home page: https://www.networkupstools.org/historic/v2.8.4/</p>
