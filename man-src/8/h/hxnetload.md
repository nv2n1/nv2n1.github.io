---
title: "hxnetload(8)"
name: "hxnetload"
section: "8"
letter: "h"
url: "/docs/linux/man/8-hxnetload/"
description: "netload – show utilization of network interface"
---

<p>netload – show utilization of network interface</p> <h2>Syntax</h2>
<p><b>netload</b> <i>device</i> [<i>interval</i>]</p> <h2>Description</h2>
<p>Shows the current bandwidth utilization of <i>device</i> using an average over <i>interval</i> seconds.</p> <h2>Options</h2>
<dl> 
<dt><i>device</i></dt> 
<dd>Device to look at.</dd> 
<dt><i>interval</i></dt> 
<dd>Intervals to collect data over, in seconds. If greater than 50000, the value is interpreted as microseconds instead. Defaults to 1 second.</dd>
</dl> <h2>See also</h2>
<p><b>hxtools</b>(7)</p>
