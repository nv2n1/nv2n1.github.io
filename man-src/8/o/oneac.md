---
title: "oneac(8)"
name: "oneac"
section: "8"
letter: "o"
url: "/docs/linux/man/8-oneac/"
description: "oneac – Driver for Oneac UPS equipment"
---

<p>oneac – Driver for Oneac UPS equipment</p> <h2>SYNOPSIS</h2>
<p>oneac -h</p><p>oneac -a UPS_NAME [OPTIONS]</p><p>Note</p><p>This man page only documents the hardware-specific features of the oneac driver. For information about the core driver, see <a href="/docs/linux/man/8-nutupsdrv/">nutupsdrv</a>(8).</p><h2>SUPPORTED HARDWARE</h2>
<p>This driver supports various Oneac UPS families:</p>

<p>•EG (late 80s, early 90s, plug-in serial interface card)</p>

<p>•ON (early and mid-90s, plug-in serial interface card)</p>

<p>•OZ (mid-90s on, DB-25 std., interface slot)</p>

<p>•OB (early 2000’s on, big cabinet, DB-25 std., interface slot)</p>
<p>If your UPS is equipped with the Basic Interface card, use the <b><a href="/docs/linux/man/8-genericups/">genericups</a></b>(8) driver.</p> <h2>EXTRA ARGUMENTS</h2>
<p>This driver supports the following optional settings in the <b>ups.conf</b>(5) file:</p>
<p><b>testtime</b>=<i>num</i></p>
<p>Change battery test time from the 2 minute default.</p>
<p><b>offdelay</b>=<i>num</i></p>
<p>Change shutdown delay time from 0 second default.</p> <h2>INSTANT COMMANDS</h2>
<p>This driver supports the following Instant Commands. (See <b><a href="/docs/linux/man/8-upscmd/">upscmd</a></b>(8))</p> <h3>All UPS units</h3>
<p><b>shutdown.return</b></p>
<p>Turn off the load possibly after a delay and return when power is back.</p>
<p><b>shutdown.stop</b></p>
<p>Stop a shutdown in progress.</p>
<p><b>shutdown.reboot</b></p>
<p>Shut down the load briefly while rebooting the UPS.</p>
<p><b>test.failure.start</b></p>
<p>Starts a 15 second long simulation of an input power failure.</p>
<p><b>test.battery.start.quick</b></p>
<p>Start a &quot;quick&quot; battery test. The default time is 2 minutes. This time can be set in the <b>ups.conf</b> file. See <b>testime</b> above.</p>
<p><b>test.battery.stop</b></p>
<p>Stops a battery test that is in progress.</p> <h3>All ON UPS units</h3>
<p><b>reset.input.minmax</b></p>
<p>Reset the minimum and maximum input line voltage values seen since the last reset or power on.</p> <h3>Newer ON UPS units</h3>
<p><b>test.panel.start</b></p>
<p>Start testing the UPS panel.</p>
<p><b>test.battery.start.deep</b></p>
<p>Start a &quot;deep&quot; battery test. This test runs the UPS until the low battery point and then returns to the AC line.</p>
<p><b>reset.input.minmax</b></p>
<p>Reset the minimum and maximum input line voltage values seen since the last reset or power on.</p>
<p><b>beeper.enable</b></p>
<p>Enable UPS beeper/buzzer.</p>
<p><b>beeper.disable</b></p>
<p>Disable UPS beeper/buzzer.</p>
<p><b>beeper.mute</b></p>
<p>Mutes the UPS beeper/buzzer for the current alarm condition(s).</p> <h2>WRITABLE VARIABLES</h2>
<p>See <b><a href="/docs/linux/man/8-upsrw/">upsrw</a></b>(8) to see what variables are writable for the UPS.</p>

<p><br/>
<b>Note</b></p><p>If your UPS supports writing battery.runtime.low, the new set value is to be entered in minutes (up to <i>99</i>) but the reported value is reported in seconds (set <i>value * 60</i>).</p>
 
<p><br/>
<b>Note</b></p><p>If your UPS supports input.transfer.low and input.transfer.high, those values are used to create an allowable output range. The UPS will do what it can to keep the output voltage value within the defined range (for example: tap change or switch to inverter).</p>
 <h2>AUTHORS</h2>
<p>•Bill Elliot &lt;bill@wreassoc.com&gt;</p>

<p>•Eric Lawson &lt;elawson@inficad.com&gt;</p> <h2>SEE ALSO</h2> <h3>The core driver:</h3>
<p><b><a href="/docs/linux/man/8-nutupsdrv/">nutupsdrv</a></b>(8)</p> <h3>Internet resources:</h3>
<p>The NUT (Network UPS Tools) home page: https://www.networkupstools.org/historic/v2.8.4/</p>
