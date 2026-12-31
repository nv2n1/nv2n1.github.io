---
title: "smokeping_matchers_checklatency(3)"
name: "smokeping_matchers_checklatency"
section: "3"
letter: "s"
url: "/docs/linux/man/3-smokeping_matchers_checklatency/"
description: "Smokeping::matchers::CheckLatency – Edge triggered alert to check latency is under a value for x number of samples"
---

<p>Smokeping::matchers::CheckLatency – Edge triggered alert to check latency is under a value for x number of samples</p> <h2>DESCRIPTION</h2>
<p>Call the matcher with the following sequence:</p>

<pre> type = matcher
 edgetrigger = yes
 pattern =  CheckLatency(l=&gt;latency to check against,x=&gt;num samples required for a match)
</pre>
<p>This will create a matcher which checks for &quot;l&quot; latency or greater over &quot;x&quot; samples before raising, and will hold the alert until &quot;x&quot; samples under &quot;l&quot; before clearing</p> <h2>COPYRIGHT</h2>
<p>Copyright (c) 2006 Dylan C Vanderhoof, Semaphore Corporation</p> <h2>LICENSE</h2>
<p>This program is free software; you can redistribute it and/or modify it under the terms of the GNU General Public License as published by the Free Software Foundation; either version 2 of the License, or (at your option) any later version.</p>
<p>This program is distributed in the hope that it will be useful, but WITHOUT ANY WARRANTY; without even the implied warranty of MERCHANTABILITY or FITNESS FOR A PARTICULAR PURPOSE. See the GNU General Public License for more details.</p>
<p>You should have received a copy of the GNU General Public License along with this program; if not, write to the Free Software Foundation, Inc., 675 Mass Ave, Cambridge, MA 02139, USA.</p> <h2>AUTHOR</h2>
<p>Dylan Vanderhoof &lt;dylanv@semaphore.com&gt;</p>
