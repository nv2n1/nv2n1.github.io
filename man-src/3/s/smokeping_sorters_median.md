---
title: "smokeping_sorters_median(3)"
name: "smokeping_sorters_median"
section: "3"
letter: "s"
url: "/docs/linux/man/3-smokeping_sorters_median/"
description: "Smokeping::sorters::Median – Order the target charts by Median RTT"
---

<p>Smokeping::sorters::Median – Order the target charts by Median RTT</p> <h2>OVERVIEW</h2>
<p>Find the charts with the highest Median round trip time.</p> <h2>DESCRIPTION</h2>
<p>Call the sorter in the charts section of the config file</p>

<pre> + charts
  menu = Charts
  title = The most interesting destinations
 ++ median
  sorter = Median(entries=&gt;10)
  title = Top Median round trip time
  menu = Median RTT
  format = Median round trip time %f seconds
</pre> <h2>COPYRIGHT</h2>
<p>Copyright (c) 2007 by OETIKER+PARTNER AG. All rights reserved.</p> <h2>LICENSE</h2>
<p>This program is free software; you can redistribute it and/or modify it under the terms of the GNU General Public License as published by the Free Software Foundation; either version 2 of the License, or (at your option) any later version.</p>
<p>This program is distributed in the hope that it will be useful, but WITHOUT ANY WARRANTY; without even the implied warranty of MERCHANTABILITY or FITNESS FOR A PARTICULAR PURPOSE. See the GNU General Public License for more details.</p>
<p>You should have received a copy of the GNU General Public License along with this program; if not, write to the Free Software Foundation, Inc., 675 Mass Ave, Cambridge, MA 02139, USA.</p> <h2>AUTHOR</h2>
<p>Tobias Oetiker &lt;tobi@oetiker.ch&gt;</p>
