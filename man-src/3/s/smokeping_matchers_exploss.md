---
title: "smokeping_matchers_exploss(3)"
name: "smokeping_matchers_exploss"
section: "3"
letter: "s"
url: "/docs/linux/man/3-smokeping_matchers_exploss/"
description: "Smokeping::matchers::ExpLoss - exponential weighting matcher for packet loss with RMON-like thresholds"
---

Smokeping::matchers::ExpLoss - exponential weighting matcher for packet loss with RMON-like thresholds 

<h2>Description</h2>Match against exponential weighted average of last samples, thus new values are more valuable as old ones. Two thresholds - rising and falling - produce hysteresis loop like in RMON alert subsystem. If the average reaches the ``rising'' threshold, matcher go to the ``match'' state and hold It until the average drops under the ``falling'' threshold. 

 Call the matcher with the following sequence: 

 <pre> type = matcher
 pattern = CheckLoss(hist =&gt; &lt;hist&gt;, rising=&gt;&lt;rising&gt; \
 [,falling =&gt; &lt;falling&gt;] [,skip=&gt;&lt;stat&gt;] [,fast=&gt;&lt;fast&gt;])</pre>Arguments: 
&nbsp;hist&nbsp;&nbsp;&nbsp;&nbsp;- number of samples to weight against;&nbsp;weight will be disposed with 
&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;exponetial decreasing manner from newest to oldest, so that the 
&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;oldest sample would have 1%&nbsp;significance; 
&nbsp;rising&nbsp;&nbsp;- rising threshold for packet loss, 0-100% 
&nbsp;falling - falling threshold for packet loss, default is&nbsp;&lt;rising&gt; 
&nbsp;skip&nbsp;&nbsp;&nbsp;&nbsp;- skip&nbsp;&lt;skip&gt;&nbsp;number of samples after startup before&nbsp;``fire''&nbsp;alerts. 
&nbsp;fast&nbsp;&nbsp;&nbsp;&nbsp;- use&nbsp;&lt;fast&gt;&nbsp;samples for fast transition: if the values of last&nbsp;&lt;fast&gt; 
&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;samples more then&nbsp;&lt;rising&gt;&nbsp;- take&nbsp;``match''&nbsp;state, if less then 
&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&lt;falling&gt;&nbsp;- take&nbsp;``no match''&nbsp;state. 

 Note: 
&nbsp;If the actual history is less then&nbsp;&lt;hist&gt;&nbsp;value then this value is taken&nbsp; 
&nbsp;as the actual history.
<h2>Copyright</h2>Copyright (c) 2008 Veniamin Konoplev 

 Developed in cooperation with EU EGEE project
<h2>License</h2>This program is free software; you can redistribute it and/or modify it under the terms of the GNU General Public License as published by the Free Software Foundation; either version 2 of the License, or (at your option) any later version. 

 This program is distributed in the hope that it will be useful, but WITHOUT ANY WARRANTY; without even the implied warranty of MERCHANTABILITY or FITNESS FOR A PARTICULAR PURPOSE.  See the GNU General Public License for more details. 

 You should have received a copy of the GNU General Public License along with this program; if not, write to the Free Software Foundation, Inc., 675 Mass Ave, Cambridge, MA 02139, USA.
<h2>Author</h2>Veniamin Konoplev &lt;vkonoplev [at] acm.org&gt;
