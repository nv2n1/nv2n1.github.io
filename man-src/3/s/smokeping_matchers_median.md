---
title: "smokeping_matchers_median(3)"
name: "smokeping_matchers_median"
section: "3"
letter: "s"
url: "/docs/linux/man/3-smokeping_matchers_median/"
description: "Smokeping::matchers::Median – Find persistent changes in latency"
---

<p>Smokeping::matchers::Median – Find persistent changes in latency</p> <h2>OVERVIEW</h2>
<p>The idea behind this matcher is to find sustained changes in latency.</p>
<p>The median matcher takes a number of past median latencies. It splits the latencies into two groups (old and new) and again finds the median for each groups. If the difference between the two medians is bigger than a certain value, it will give a match.</p> <h2>DESCRIPTION</h2>
<p>Call the matcher with the following sequence:</p>

<pre> type = matcher
 pattern =  Median(old=&gt;x,new=&gt;y,diff=&gt;z)
</pre>
<p>This will create a matcher which consumes x+y latency-datapoints, builds the two medians and the matches if the difference between the median latency is larger than z seconds.</p> <h2>COPYRIGHT</h2>
<p>Copyright (c) 2004 by OETIKER+PARTNER AG. All rights reserved.</p> <h2>LICENSE</h2>
<p>This program is free software; you can redistribute it and/or modify it under the terms of the GNU General Public License as published by the Free Software Foundation; either version 2 of the License, or (at your option) any later version.</p>
<p>This program is distributed in the hope that it will be useful, but WITHOUT ANY WARRANTY; without even the implied warranty of MERCHANTABILITY or FITNESS FOR A PARTICULAR PURPOSE. See the GNU General Public License for more details.</p>
<p>You should have received a copy of the GNU General Public License along with this program; if not, write to the Free Software Foundation, Inc., 675 Mass Ave, Cambridge, MA 02139, USA.</p> <h2>AUTHOR</h2>
<p>Tobias Oetiker &lt;tobi@oetiker.ch&gt;</p>
