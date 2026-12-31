---
title: "smokeping_sorters_base(3)"
name: "smokeping_sorters_base"
section: "3"
letter: "s"
url: "/docs/linux/man/3-smokeping_sorters_base/"
description: "Smokeping::sorters::base – Base Class for implementing SmokePing Sorters"
---

<p>Smokeping::sorters::base – Base Class for implementing SmokePing Sorters</p> <h2>OVERVIEW</h2>
<p>Sorters are at the core of the SmokePing Charts feature, where the most interesting graphs are presented on a single page. The Sorter decides which graphs are considered interesting.</p>
<p>Every sorter must inherit from the base class and provide it's own methods for the 'business' logic.</p>
<p>In order to maintain a decent performance the sorters activity is split into two parts.</p>
<p>The first part is active while the smokeping daemon gathers its data. Whenever data is received, the sorter is called to calculate a 'value' for the present data. On every 'query round' this information is stored in the sorter store directory. Each smokeping process stores it's own information. Since smokeping can run in multiple instances at the same time, the data may be split over several files</p>
<p>The second part of the sorter is called from smokeping.cgi. It loads all the information from the sorter store and integrates it into a single 'tree'. It then calls each sorter with the pre-calculated data to get it sorted and to and to select the interesting information.</p> <h2>DESCRIPTION</h2>
<p>Every sorter must provide the following methods:</p> <h3>new</h3>
<p>The new method expects hash elements as an argument eg new({x=&gt;'\d+',y=&gt;'\d+'},x=&gt;1,y=&gt;2). The first part is a syntax rule for the arguments it should expect and the second part are the arguments itself. The first part will be supplied by the child class as it calls the parent method.</p> <h3>Desc</h3>
<p>Simply return the description of the function. This method must be overwritten by a children of the base class.</p> <h3>SortTree</h3>
<p>Returns an array of 'targets'. It is up to the sorter to decide how many entries the list should contain. If the list is empty, the whole entry will be suppressed in the webfrontend.</p>
<p>The method gets access to all the targets in the system, together with the last data set acquired for each target.</p> <h3>CalcValues</h3>
<p>Figure out the current sorting value using te following input.</p>

<pre> $info = { uptime =&gt; w,
           loss   =&gt; x,
           median =&gt; y,
           alert  =&gt; z, # (0/1)
           pings  =&gt; [qw(a b c d)] }
</pre>
<p>The output can have any structure you want. It will be returned to the sorter method for further processing.</p> <h2>COPYRIGHT</h2>
<p>Copyright (c) 2007 by OETIKER+PARTNER AG. All rights reserved.</p> <h2>LICENSE</h2>
<p>This program is free software; you can redistribute it and/or modify it under the terms of the GNU General Public License as published by the Free Software Foundation; either version 2 of the License, or (at your option) any later version.</p>
<p>This program is distributed in the hope that it will be useful, but WITHOUT ANY WARRANTY; without even the implied warranty of MERCHANTABILITY or FITNESS FOR A PARTICULAR PURPOSE. See the GNU General Public License for more details.</p>
<p>You should have received a copy of the GNU General Public License along with this program; if not, write to the Free Software Foundation, Inc., 675 Mass Ave, Cambridge, MA 02139, USA.</p> <h2>AUTHOR</h2>
<p>Tobias Oetiker &lt;tobi@oetiker.ch&gt;</p>
