---
title: "victronups(8)"
name: "victronups"
section: "8"
letter: "v"
url: "/docs/linux/man/8-victronups/"
description: "victronups – Driver for IMV/Victron UPS unit Match, Match Lite, NetUps"
---

<p>victronups – Driver for IMV/Victron UPS unit Match, Match Lite, NetUps</p> <h2>SYNOPSIS</h2>
<p>victronups -h</p><p>victronups -a UPS_NAME [OPTIONS]</p><p>Note</p><p>This man page only documents the hardware-specific features of the victronups driver. For information about the core driver, see <a href="/docs/linux/man/8-nutupsdrv/">nutupsdrv</a>(8).</p><h2>SUPPORTED HARDWARE</h2>
<p>The victronups driver should recognize all Victron models that use a serial protocol at 1200 bps. These include Match Lite, Match and the NetUps line.</p>
<p>The Match Lite line may only report a handful of variables. This is usually not a bug — they just don’t support anything else.</p> <h2>CABLING</h2>
<p>If your Victron cable is broken or missing, use this diagram to build a clone:</p>

<p>•https://github.com/networkupstools/nut/blob/master/docs/cables/ge-imv-victron.txt</p>

<p>•docs/cables/ge-imv-victron.txt</p> <h2>EXTRA ARGUMENTS</h2>
<p>This driver supports the following optional setting in the <b>ups.conf</b>(5):</p>
<p><b>modelname</b>=<i>name</i></p>
<p>Set model name</p>
<p><b>usd</b>=<i>delay</i></p>
<p>Set delay before shutdown on UPS</p> <h2>BUGS</h2>
<p>The protocol for this UPS is not officially documented.</p> <h2>AUTHORS</h2>
<p>•Radek Benedikt &lt;benedikt@lphard.cz&gt;</p>

<p>•Daniel Prynych &lt;Daniel.Prynych@hornet.cz&gt;</p> <h2>SEE ALSO</h2> <h3>The core driver:</h3>
<p><b><a href="/docs/linux/man/8-nutupsdrv/">nutupsdrv</a></b>(8)</p> <h3>Internet resources:</h3>
<p>The NUT (Network UPS Tools) home page: https://www.networkupstools.org/historic/v2.8.4/</p>
