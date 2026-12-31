---
title: "smokeping_sorters_stddev(3)"
name: "smokeping_sorters_stddev"
section: "3"
letter: "s"
url: "/docs/linux/man/3-smokeping_sorters_stddev/"
description: "Smokeping::sorters::StdDev – Order the target charts by StdDev"
---

<p>Smokeping::sorters::StdDev – Order the target charts by StdDev</p> <h2>OVERVIEW</h2>
<p>Find the charts with the highest standard deviation among the Pings sent to a single target. The more smoke - higher the standard deviation.</p> <h2>DESCRIPTION</h2>
<p>Call the sorter in the charts section of the config file</p>

<pre> + charts
  menu = Charts
  title = The most interesting destinations
 ++ stddev
  sorter = StdDev(entries=&gt;4)
  title = Top StdDev
  menu = Std Deviation
  format = Standard Deviation %f
</pre> <h2>COPYRIGHT</h2>
<p>Copyright (c) 2007 by OETIKER+PARTNER AG. All rights reserved.</p> <h2>LICENSE</h2>
<p>This program is free software; you can redistribute it and/or modify it under the terms of the GNU General Public License as published by the Free Software Foundation; either version 2 of the License, or (at your option) any later version.</p>
<p>This program is distributed in the hope that it will be useful, but WITHOUT ANY WARRANTY; without even the implied warranty of MERCHANTABILITY or FITNESS FOR A PARTICULAR PURPOSE. See the GNU General Public License for more details.</p>
<p>You should have received a copy of the GNU General Public License along with this program; if not, write to the Free Software Foundation, Inc., 675 Mass Ave, Cambridge, MA 02139, USA.</p> <h2>AUTHOR</h2>
<p>Tobias Oetiker &lt;tobi@oetiker.ch&gt;</p>
