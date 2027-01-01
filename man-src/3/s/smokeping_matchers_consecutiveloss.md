---
title: "Smokeping_matchers_ConsecutiveLoss(3)"
name: "smokeping_matchers_consecutiveloss"
section: "3"
letter: "s"
url: "/docs/linux/man/3-smokeping_matchers_consecutiveloss/"
description: "Smokeping::matchers::ConsecutiveLoss – Raise/clear alerts according to your choice of threshold and consecutive values"
---

<p>Smokeping::matchers::ConsecutiveLoss – Raise/clear alerts according to your choice of threshold and consecutive values</p> <h2>DESCRIPTION</h2>
<p>Use this matcher to raise and clear alerts according to your choice of threshold and consecutive values. As an example, you can raise an alert on first occurrence of 50% packet loss, but choose to hold the alert active until packet loss stays below 10% for 5 consecutive measurements.</p>
<p>Add the matcher to your config file using below syntax:</p>

<pre> type = matcher
 edgetrigger = yes
 pattern =  ConsecutiveLoss(pctlossraise=&gt;##,stepsraise=&gt;##,pctlossclear=&gt;##,stepsclear=&gt;##)
</pre>
<p>Replace the ## with integers of your choice, see below for reference:</p>
<p>pctlossraise - Loss values at or above this percentage will raise an alert when... stepsraise - ... number of consecutive values have been collected</p>
<p>pctlossclear - Loss values below this percentage will clear an alert when... stepsclear - ... number of consecutive values have been collected</p>
<p>In my environment, I define four alerts for levels like:</p>

<pre> +packetloss_significant_instantalert
 type = matcher
 pattern = ConsecutiveLoss(pctlossraise=&gt;10,stepsraise=&gt;1,pctlossclear=&gt;3,stepsclear=&gt;3)
 comment = Instant alert - Significant packet loss detected (At least 10% over 1 cycle). Alert will clear when loss stays at max 2% for 3 cycles
 priority = 30
 +packetloss_major_instantalert
 type = matcher
 pattern = ConsecutiveLoss(pctlossraise=&gt;25,stepsraise=&gt;1,pctlossclear=&gt;3,stepsclear=&gt;3)
 comment = Instant alert - Major packet loss detected (At least 25% over 1 cycle). Alert will clear when loss stays at max 2% for 3 cycles
 priority = 20
 +packetloss_significant_consecutivealert
 type = matcher
 pattern = ConsecutiveLoss(pctlossraise=&gt;10,stepsraise=&gt;3,pctlossclear=&gt;3,stepsclear=&gt;5)
 comment = Consecutive occurrence of significant packet loss detected (At least 10% over 3 cycles). Alert will clear when loss stays at max 2% for 5 cycles.
 priority = 10
 +packetloss_major_consecutivealert
 type = matcher
 pattern = ConsecutiveLoss(pctlossraise=&gt;25,stepsraise=&gt;3,pctlossclear=&gt;3,stepsclear=&gt;5)
 comment = Consecutive occurrence of significant packet loss detected (At least 25% over 3 cycles). Alert will clear when loss stays at max 2% for 5 cycles.
 priority = 5
</pre> <h2>COPYRIGHT</h2>
<p>Copyright (c) 2017 Rickard Borgmaster</p> <h2>LICENSE</h2>
<p>This program is free software; you can redistribute it and/or modify it under the terms of the GNU General Public License as published by the Free Software Foundation; either version 2 of the License, or (at your option) any later version.</p>
<p>This program is distributed in the hope that it will be useful, but WITHOUT ANY WARRANTY; without even the implied warranty of MERCHANTABILITY or FITNESS FOR A PARTICULAR PURPOSE. See the GNU General Public License for more details.</p>
<p>You should have received a copy of the GNU General Public License along with this program; if not, write to the Free Software Foundation, Inc., 675 Mass Ave, Cambridge, MA 02139, USA.</p> <h2>AUTHOR</h2>
<p>Rickard Borgmaster. 2017. Based on the CheckLoss/Checklatency matchers by Dylan Vanderhoof 2006.</p>
