---
title: "smokeping_matchers_exploss(3)"
name: "smokeping_matchers_exploss"
section: "3"
letter: "s"
url: "/docs/linux/man/3-smokeping_matchers_exploss/"
description: "Smokeping::matchers::ExpLoss – exponential weighting matcher for packet loss with RMON-like thresholds"
---

<p>Smokeping::matchers::ExpLoss – exponential weighting matcher for packet loss with RMON-like thresholds</p> <h2>DESCRIPTION</h2>
<p>Match against exponential weighted average of last samples, thus new values are more valuable as old ones. Two thresholds - rising and falling - produce hysteresis loop like in RMON alert subsystem. If the average reaches the &quot;rising&quot; threshold, matcher go to the &quot;match&quot; state and hold It until the average drops under the &quot;falling&quot; threshold.</p>
<p>Call the matcher with the following sequence:</p>

<pre> type = matcher
 pattern = ExpLoss(hist =&gt; &lt;hist&gt;, rising=&gt;&lt;rising&gt; \
                  [,falling =&gt; &lt;falling&gt;] [,skip=&gt;&lt;stat&gt;] [,fast=&gt;&lt;fast&gt;])
</pre>
<p>Arguments: <br/> hist - number of samples to weight against; weight will be disposed with <br/> exponential decreasing manner from newest to oldest, so that the <br/> oldest sample would have 1% significance; <br/> rising - rising threshold for packet loss, 0-100% <br/> falling - falling threshold for packet loss, default is &lt;rising&gt; <br/> skip - skip &lt;skip&gt; number of samples after startup before &quot;fire&quot; alerts. <br/> fast - use &lt;fast&gt; samples for fast transition: if the values of last &lt;fast&gt; <br/> samples more then &lt;rising&gt; - take &quot;match&quot; state, if less then <br/> &lt;falling&gt; - take &quot;no match&quot; state.</p>
<p>Note: <br/> If the actual history is less then &lt;hist&gt; value then this value is taken <br/> as the actual history.</p> <h2>COPYRIGHT</h2>
<p>Copyright (c) 2008 Veniamin Konoplev</p>
<p>Developed in cooperation with EU EGEE project</p> <h2>LICENSE</h2>
<p>This program is free software; you can redistribute it and/or modify it under the terms of the GNU General Public License as published by the Free Software Foundation; either version 2 of the License, or (at your option) any later version.</p>
<p>This program is distributed in the hope that it will be useful, but WITHOUT ANY WARRANTY; without even the implied warranty of MERCHANTABILITY or FITNESS FOR A PARTICULAR PURPOSE. See the GNU General Public License for more details.</p>
<p>You should have received a copy of the GNU General Public License along with this program; if not, write to the Free Software Foundation, Inc., 675 Mass Ave, Cambridge, MA 02139, USA.</p> <h2>AUTHOR</h2>
<p>Veniamin Konoplev &lt;vkonoplev@acm.org&gt;</p>
