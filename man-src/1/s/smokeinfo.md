---
title: "smokeinfo(1)"
name: "smokeinfo"
section: "1"
letter: "s"
url: "/docs/linux/man/1-smokeinfo/"
description: "smokeinfo – poll smokeping site for numeric information"
---

<p>smokeinfo – poll smokeping site for numeric information</p> <h2>SYNOPSIS</h2>
<p>smokeinfo path/to/config.cfg [options]</p><pre><code>  --start x                     rrd graph start time. (default now-24h)
                                
  --end y                       rrd graph end time. (default now)
  --filter pattern              search pattern for node selection
  --mode plain (default)        how to use the pattern
                                - plain
                                - recursive
                                - regexp
  --separator ; (default)
  --format %le (default)
  --no-head                      do not print a header
  --man                          show man-page and exit
  -h, --help                     display this help and exit
  --version                      output version information and exit</code></pre><h2>DESCRIPTION</h2>
<p>SmokeInfo is a simple frontend to the Smokeping::Info module. It provides access to numeric data stored in the rrd files.</p>
<p>Note that --start and --end are passed directly to rrd graph. This means they work on the same syntax.</p> <h3>Examples</h3>
<p>Get all data all nodes</p>

<pre> smokeinfo /etc/smokeping/config
</pre>
<p>Only show nodes directly under /Customers</p>

<pre> smokeinfo --filter=/Customers/ /etc/smokeping/config
</pre>
<p>Show all nodes under /Customers</p>

<pre> smokeinfo --mode=recursive --filter=/Customers/ /etc/smokeping/config
</pre>
<p>Show all nodes with '_wlan_' in the name</p>

<pre> smokeinfo --mode=regexp --filter=_wlan_ /etc/smokeping/config
</pre> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/1-smokeping/">smokeping</a></b>(1)</p> <h2>COPYRIGHT</h2>
<p>Copyright (c) 2009 by OETIKER+PARTNER AG. All rights reserved.</p> <h2>LICENSE</h2>
<p>This program is free software; you can redistribute it and/or modify it under the terms of the GNU General Public License as published by the Free Software Foundation; either version 2 of the License, or (at your option) any later version.</p>
<p>This program is distributed in the hope that it will be useful, but WITHOUT ANY WARRANTY; without even the implied warranty of MERCHANTABILITY or FITNESS FOR A PARTICULAR PURPOSE. See the GNU General Public License for more details.</p>
<p>You should have received a copy of the GNU General Public License along with this program; if not, write to the Free Software Foundation, Inc., 675 Mass Ave, Cambridge, MA 02139, USA.</p> <h2>AUTHOR</h2>
<p>Tobi Oetiker &lt;tobi@oetiker.ch&gt;</p> <h2>HISTORY</h2>
<pre> 2009-01-05 to Initial Version
</pre>
