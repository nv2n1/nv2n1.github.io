---
title: "mrtg-traffic-sum(1)"
name: "mrtg-traffic-sum"
section: "1"
letter: "m"
url: "/docs/linux/man/1-mrtg-traffic-sum/"
description: "mrtg-traffic-sum – Builds monthly traffic summary from mrtg log files"
---

<p>mrtg-traffic-sum – Builds monthly traffic summary from mrtg log files</p> <h2>SYNOPSIS</h2>
<p>mrtg-traffic-sum [options...] config-file</p><pre><code>     --man           show man-page and exit
 -h, --help          display this help and exit
     --version       output version information and exit
     --catch=regexp  filter out things that match this in PageTop
     --email=address email the result
     --min=gigabytes minimal number of gigabites required for report
     --range=&lt;when&gt;  Specify "current" for month-to-date, "previous" for last complete month    
     --units=[GB|MB] Display results in gigabytes (default is MB)</code></pre><h2>DESCRIPTION</h2>
<p>The mrtg-traffic-sum goes through the mrtg logs for the targets in the the config file specified and builds the traffic total for the last month in Giga Bytes. (Note in communications Giga is 10^9).</p>
<p>The result of this analysis can be sent via email to an address of your choice using the <b>--email</b> option.</p>
<p>With the <b>--catch</b> option you can specify a regular expression which will be matched against the contents of the PageTop settings. The regular expression should return a value into $1 and possibly into $2. This will then be used as description for the appropriate traffic sum. By default the catch is set to:</p>

<pre> (?:description|port name):&lt;/td&gt;\s*&lt;td&gt;\s*([^&lt; ]*?[^&lt;]*?)\s*&lt;/td
</pre>
<p>By default, all traffic which is over one megabyte gets reported. Use the <b>--min</b> switch to change this number.</p> <h2>COPYRIGHT</h2>
<p>Copyright (c) 2002 by Tobias Oetiker. All rights reserved.</p> <h2>LICENSE</h2>
<p>This program is free software; you can redistribute it and/or modify it under the terms of the GNU General Public License as published by the Free Software Foundation; either version 2 of the License, or (at your option) any later version.</p>
<p>This program is distributed in the hope that it will be useful, but WITHOUT ANY WARRANTY; without even the implied warranty of MERCHANTABILITY or FITNESS FOR A PARTICULAR PURPOSE. See the GNU General Public License for more details.</p>
<p>You should have received a copy of the GNU General Public License along with this program; if not, write to the Free Software Foundation, Inc., 675 Mass Ave, Cambridge, MA 02139, USA.</p> <h2>AUTHOR</h2>
<p>Tobias Oetiker &lt;tobi@oetiker.ch&gt;, Keith Dunnett &lt;keith@dunnett.name&gt;</p> <h2>HISTORY</h2>
<pre> 2002-07-13 to Initial Version
 2009-12-38 kd New features
</pre>
