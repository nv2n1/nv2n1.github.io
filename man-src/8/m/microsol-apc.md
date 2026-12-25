---
title: "microsol-apc(8)"
name: "microsol-apc"
section: "8"
letter: "m"
url: "/docs/linux/man/8-microsol-apc/"
description: "microsol-apc – Driver for APC Back-UPS BR UPS equipment"
---

<p>microsol-apc – Driver for APC Back-UPS BR UPS equipment</p> <h2>SYNOPSIS</h2>
<p>microsol-apc -h</p><p>microsol-apc -a UPS_NAME [OPTIONS]</p><p>Note</p><p>This man page only documents the hardware-specific features of the microsol-apc driver. For information about the core driver, see <a href="/docs/linux/man/8-nutupsdrv/">nutupsdrv</a>(8).</p><h2>SUPPORTED HARDWARE</h2>
<p>This driver supports the following UPS models:</p>

<p>•APC Back-UPS BZ1500-BR</p>

<p>•APC Back-UPS BZ2200I-BR</p>

<p>•APC Back-UPS BZ2200BI-BR</p>
<p>In 2009, Schneider Electric acquired Microsol Technologies, and by 2012, the entire Microsol line was being sold under the APC brand. This driver supports these newer, APC-branded models. Older equipment should use <b><a href="/docs/linux/man/8-solis/">solis</a></b>(8).</p> <h2>EXTRA ARGUMENTS</h2>
<p>This driver support the following extra optional settings in the <b>ups.conf</b>(5).</p>
<p><b>battext=</b><i>n</i></p>
<p>Default = 0, no extra battery, where n = Ampere*hour.</p>
<p><b>prgshut=</b><i>n</i></p>
<p>Default = 0, no programmable shutdown; 1 to enable one.</p> <h2>COMMANDS</h2>
<p><b>shutdown.return</b></p>
<p>Shut down in .3 minutes and restart in .3 minutes after that.</p>
<p><b>shutdown.stayoff</b></p>
<p>Shut down in .3 minutes and do not return.</p> <h2>ISSUES</h2>
<p>For other APC-Microsol models, the reported voltages, currents and power will be incorrect, as the communication protocol reports unprocessed data instead of real values, needing model-specific post-processing by the driver. Monitoring of UPS state (on-battery/on-line, critical battery) should work for other models, but is untested.</p> <h2>AUTHORS</h2>
<p>•Ygor A. S. Regados &lt;ygorre@tutanota.com&gt;</p>

<p>•Roberto P. Velloso &lt;rvelloso@gmail.com&gt;</p>

<p>•Silvino B. Magalhães &lt;sbm2yk@gmail.com&gt;</p> <h2>SEE ALSO</h2> <h3>The core driver:</h3>
<p><b><a href="/docs/linux/man/8-nutupsdrv/">nutupsdrv</a></b>(8)</p> <h3>Driver for older devices under same brand:</h3>
<p><b><a href="/docs/linux/man/8-solis/">solis</a></b>(8)</p> <h3>Internet resources:</h3>
<p>The NUT (Network UPS Tools) home page: https://www.networkupstools.org/historic/v2.8.4/</p>
