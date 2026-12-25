---
title: "optiups(8)"
name: "optiups"
section: "8"
letter: "o"
url: "/docs/linux/man/8-optiups/"
description: "optiups – Driver for Opti-UPS (Viewsonic) UPS and Zinto D (ONLINE-USV) equipment"
---

<p>optiups – Driver for Opti-UPS (Viewsonic) UPS and Zinto D (ONLINE-USV) equipment</p> <h2>SYNOPSIS</h2>
<p>optiups -h</p><p>optiups -a UPS_NAME [OPTIONS]</p><p>Note</p><p>This man page only documents the hardware-specific features of the optiups driver. For information about the core driver, see <a href="/docs/linux/man/8-nutupsdrv/">nutupsdrv</a>(8).</p><h2>SUPPORTED HARDWARE</h2>
<p><b>optiups</b> was originally written against a PowerES 280es in nut-0.45. It was revised for nut-2.0.1 and tested against a PowerES 420E. It is expected to work with at least the PowerES, PowerPS, and PowerVS models.</p>
<p>This driver additionally supports a Zinto D from ONLINE USV-Systeme AG because of their very similar commands, but it is unknown if it also works with other UPS from them.</p>
<p>This driver will not work with the PowerES stock serial cable. You will need to construct your own three conductor cable:</p>
 <pre>UPS 6 -&gt; PC 3
UPS 9 -&gt; PC 2
UPS 4 -&gt; PC 5</pre> <p>The cable for Online-USV uses pin UPS 7 (not UPS 4) → PC 5.</p> <h2>EXTRA ARGUMENTS</h2>
<p>This driver supports the following optional settings in the <b>ups.conf</b>(5) file:</p>
<p><b>status_only</b></p>
<p>Only poll for critical status information. Without this, <b>optiups</b> (and all NUT drivers) poll all sorts of information from the UPS fairly often. It is probably not often enough to hurt anything, so this option probably is not very useful, unless you have a flaky serial connection or a highly loaded machine.</p>
<p><b>nowarn_noimp</b></p>
<p>Does not print warnings when the UPS reports that a variable is not implemented or not pollable. Without the option you will get a message sent to your system logs each time NUT polls the UPS. If you specify <b>nowarn_noimp</b>, this message will only be logged once.</p>
<p><b>fake_lowbatt</b></p>
<p>This forces the low battery flag true. Without it, if you want to test your UPS, you will have to unplug it and wait until the battery drops to a low/critical voltage level before NUT will respond and power down your system. With the flag, NUT should power down the system soon after you pull the plug. When you are done testing, you should remove this flag.</p><p>For basic shutdown configuration testing, the command <i>upsmon -c fsd</i> is preferred.</p> <p><b>powerup</b></p>
<p>Zinto D from ONLINE-USV cannot be identified when switched to standby. Set this flag to allow the driver to power-up your Zinto UPS. This will also power-up your equipment connected to the UPS!</p> <h2>BUGS</h2>
<p>On the 420E, ups.serial and ups.temperature are unsupported features. This is not a bug in NUT or the NUT driver, just the way things are with this UPS.</p> <h2>AUTHORS</h2>
<p>•Russell Kroll</p>

<p>•Scott Heavner</p>

<p>•Matthias Goebl</p> <h2>SEE ALSO</h2> <h3>The core driver:</h3>
<p><b><a href="/docs/linux/man/8-nutupsdrv/">nutupsdrv</a></b>(8)</p> <h3>Internet resources:</h3>
<p>The NUT (Network UPS Tools) home page: https://www.networkupstools.org/historic/v2.8.4/</p>
