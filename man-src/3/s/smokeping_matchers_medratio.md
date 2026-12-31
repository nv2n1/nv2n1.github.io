---
title: "smokeping_matchers_medratio(3)"
name: "smokeping_matchers_medratio"
section: "3"
letter: "s"
url: "/docs/linux/man/3-smokeping_matchers_medratio/"
description: "Smokeping::matchers::Medratio – detect changes in the latency median"
---

<p>Smokeping::matchers::Medratio – detect changes in the latency median</p> <h2>OVERVIEW</h2>
<p>The Medratio matcher establishes a historic median latency over several measurement rounds. It compares this median, against a second median latency value again build over several rounds of measurement.</p>
<p>By looking at the median value this matcher is largely immune against spikes and will only react to long term developments.</p> <h2>DESCRIPTION</h2>
<p>Call the matcher with the following sequence:</p>

<pre> type = matcher
 pattern =  Medratio(historic=&gt;a,current=&gt;b,comparator=&gt;o,percentage=&gt;p)
</pre>
<dl> 
<dt>historic</dt> 
<dd>The number of values to use for building the 'historic' median.</dd> 
<dt>current</dt> 
<dd>The number of values to use for building the 'current' median.</dd> 
<dt>comparator</dt> 
<dd>Which comparison operator should be used to compare current/historic with percentage.</dd> 
<dt>percentage</dt> 
<dd>Right hand side of the comparison.</dd>
</dl>

<pre>  old &lt;--- historic ---&gt;&lt;--- current ---&gt; now
</pre> <h2>EXAMPLE</h2>
<p>Take the 12 last median values. Build the median out of the first 10 and the median from the other 2 values. Divide the results and decide if it is bigger than 150 percent.</p>

<pre> Medratio(historic=&gt;10,current=&gt;2,comparator=&gt;'&gt;',percentage=&gt;150);
 med(current)/med(historic) &gt; 150/100
</pre>
<p>This means the matcher will activate when the current latency median is more than 1.5 times the historic latency median established over the last 10 rounds of measurement.</p> <h2>COPYRIGHT</h2>
<p>Copyright (c) 2006 by OETIKER+PARTNER AG. All rights reserved.</p> <h2>SPONSORSHIP</h2>
<p>The development of this matcher has been paid for by Virtela Communications, &lt;http://www.virtela.net/&gt;.</p> <h2>LICENSE</h2>
<p>This program is free software; you can redistribute it and/or modify it under the terms of the GNU General Public License as published by the Free Software Foundation; either version 2 of the License, or (at your option) any later version.</p>
<p>This program is distributed in the hope that it will be useful, but WITHOUT ANY WARRANTY; without even the implied warranty of MERCHANTABILITY or FITNESS FOR A PARTICULAR PURPOSE. See the GNU General Public License for more details.</p>
<p>You should have received a copy of the GNU General Public License along with this program; if not, write to the Free Software Foundation, Inc., 675 Mass Ave, Cambridge, MA 02139, USA.</p> <h2>AUTHOR</h2>
<p>Tobias Oetiker &lt;tobi@oetiker.ch&gt;</p>
