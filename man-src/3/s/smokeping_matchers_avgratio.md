---
title: "smokeping_matchers_avgratio(3)"
name: "smokeping_matchers_avgratio"
section: "3"
letter: "s"
url: "/docs/linux/man/3-smokeping_matchers_avgratio/"
description: "Smokeping::matchers::Avgratio – detect changes in average median latency"
---

<p>Smokeping::matchers::Avgratio – detect changes in average median latency</p> <h2>OVERVIEW</h2>
<p>The Avgratio matcher establishes a historic average median latency over several measurement rounds. It compares this average, against a second average latency value again build over several rounds of measurement.</p> <h2>DESCRIPTION</h2>
<p>Call the matcher with the following sequence:</p>

<pre> type = matcher
 pattern =  Avgratio(historic=&gt;a,current=&gt;b,comparator=&gt;o,percentage=&gt;p)
</pre>
<dl> 
<dt>historic</dt> 
<dd>The number of median values to use for building the 'historic' average.</dd> 
<dt>current</dt> 
<dd>The number of median values to use for building the 'current' average.</dd> 
<dt>comparator</dt> 
<dd>Which comparison operator should be used to compare current/historic with percentage.</dd> 
<dt>percentage</dt> 
<dd>Right hand side of the comparison.</dd>
</dl>

<pre>  old &lt;--- historic ---&gt;&lt;--- current ---&gt; now
</pre> <h2>EXAMPLE</h2>
<p>Take build the average median latency over 10 samples, use this to divide the current average latency built over 2 samples and check if it is bigger than 150%.</p>

<pre> Avgratio(historic=&gt;10,current=&gt;2,comparator=&gt;'&gt;',percentage=&gt;150);
 avg(current)/avg(historic) &gt; 150/100
</pre>
<p>This means the matcher will activate when the current latency average is more than 1.5 times the historic latency average established over the last 10 rounds of measurement.</p> <h2>COPYRIGHT</h2>
<p>Copyright (c) 2004 by OETIKER+PARTNER AG. All rights reserved.</p> <h2>SPONSORSHIP</h2>
<p>The development of this matcher has been sponsored by Virtela Communications, &lt;http://www.virtela.net/&gt;.</p> <h2>LICENSE</h2>
<p>This program is free software; you can redistribute it and/or modify it under the terms of the GNU General Public License as published by the Free Software Foundation; either version 2 of the License, or (at your option) any later version.</p>
<p>This program is distributed in the hope that it will be useful, but WITHOUT ANY WARRANTY; without even the implied warranty of MERCHANTABILITY or FITNESS FOR A PARTICULAR PURPOSE. See the GNU General Public License for more details.</p>
<p>You should have received a copy of the GNU General Public License along with this program; if not, write to the Free Software Foundation, Inc., 675 Mass Ave, Cambridge, MA 02139, USA.</p> <h2>AUTHOR</h2>
<p>Tobias Oetiker &lt;tobi@oetiker.ch&gt;</p>
