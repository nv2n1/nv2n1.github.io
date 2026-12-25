---
title: "powervar_cx_ser(8)"
name: "powervar_cx_ser"
section: "8"
letter: "p"
url: "/docs/linux/man/8-powervar_cx_ser/"
description: "powervar_cx_ser – Driver for Powervar UPM Series UPS equipment with Serial connection"
---

<p>powervar_cx_ser – Driver for Powervar UPM Series UPS equipment with Serial connection</p> <h2>SYNOPSIS</h2>
<p>powervar_cx_ser -h</p><p>powervar_cx_ser -a UPS_NAME [OPTIONS]</p><p>Note</p><p>This man page only documents the hardware-specific features of the Powervar driver. For information about the core driver, see <a href="/docs/linux/man/8-nutupsdrv/">nutupsdrv</a>(8).</p><h2>SUPPORTED HARDWARE</h2>
<p>This driver supports the Powervar UPM UPS family (devices with serial port connection). For USB connected UPM Series devices, see also <b>powervar_cx_usb</b>(8).</p> <h2>EXTRA ARGUMENTS</h2>
<p>This driver supports the following optional settings in the <b>ups.conf</b>(5) file:</p>
<p><b>startdelay</b>=<i>num</i></p>
<p>Change startup delay time from 1 second default.</p>
<p><b>offdelay</b>=<i>num</i></p>
<p>Change shutdown delay time from 0 second default.</p>
<p><b>disptesttime</b>=<i>num</i></p>
<p>Change display test time from the 10 second default.</p> <h2>INSTANT COMMANDS</h2>
<p>This driver supports the following Instant Commands (see <b><a href="/docs/linux/man/8-upscmd/">upscmd</a></b>(8)):</p> <h3>All GTS and UPM UPS units</h3>
<p><b>beeper.disable</b></p>
<p>Disable the UPS beeper.</p>
<p><b>beeper.enable</b></p>
<p>Enable the UPS beeper.</p>
<p><b>beeper.mute</b></p>
<p>Temporarily mute the UPS beeper.</p>
<p><b>shutdown.return</b></p>
<p>Turn off the load possibly after a delay and return when power is back.</p>
<p><b>shutdown.stop</b></p>
<p>Stop a shutdown in progress.</p>
<p><b>shutdown.reboot</b></p>
<p>Shut down the load briefly while rebooting the UPS.</p>
<p><b>shutdown.stayoff</b></p>
<p>Turn off the load and remain off.</p>
<p><b>test.battery.start.deep</b></p>
<p>Start a &quot;deep&quot; battery test. This test runs the UPS until the low battery point and then returns to the AC line.</p>
<p><b>test.battery.start.quick</b></p>
<p>Start a &quot;quick&quot; battery test. The default time is 2 minutes. This time can be set in the <b>ups.conf</b> file. See <b>testime</b> above.</p>
<p><b>test.battery.stop</b></p>
<p>Stops a battery test that is in progress.</p>
<p><b>test.failure.start</b></p>
<p>Starts a simulation of an input power failure.</p>
<p><b>test.failure.stop</b></p>
<p>Stops a simulation of an input power failure.</p> <h3>All UPM UPS units</h3>
<p><b>test.panel.start</b></p>
<p>Start testing the UPS panel.</p>
<p><b>reset.input.minmax</b></p>
<p>Reset minimum and maximum input voltage status.</p> <h2>WRITABLE VARIABLES</h2>
<p>See <b><a href="/docs/linux/man/8-upsrw/">upsrw</a></b>(8) to see what variables are writable for the UPS.</p> <h2>AUTHORS</h2>
<p>•Bill Elliot &lt;bill@wreassoc.com&gt;</p> <h2>SEE ALSO</h2>
<p>For USB connected GTS and UPM Series devices, see <b>powervar_cx_usb</b>(8).</p> <h3>The core driver:</h3>
<p><b><a href="/docs/linux/man/8-nutupsdrv/">nutupsdrv</a></b>(8)</p> <h3>Internet resources:</h3>
<p>The NUT (Network UPS Tools) home page: https://www.networkupstools.org/historic/v2.8.4/</p>
