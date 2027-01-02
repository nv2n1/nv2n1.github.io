---
title: "critical.cfg(5)"
name: "critical-cfg"
section: "5"
letter: "c"
url: "/docs/linux/man/5-critical-cfg/"
description: "critical.cfg – Configuration of the showgraph CGI"
---

<p>critical.cfg – Configuration of the showgraph CGI</p>
 <h2>SYNOPSIS</h2>
<pre><code>$XYMONHOME/etc/critical.cfg</code></pre><h2>DESCRIPTION</h2>
<p><i>critical.cgi(1)</i> uses the configuration file $XYMONHOME/etc/critical.cfg to determine which of the statuses currently in a red or yellow state should appear on the Critical Systems view.</p>
<p>This file should not be edited manually. It is maintained by the <i>criticaleditor.cgi(1)</i> utility via a web-based frontend.</p>
 <h2>FILE PERMISSIONS</h2>
<p>Since the file is maintained by a web front-end tool, the userid running Web CGI scripts must have write-permission to the file. Typically, this means it must have a group-ownership matching your webserver userid, and group-write permissions (mode 664).</p>
<p>When editing the file with the web front-end, a backup file is created. Therefore the critical.cfg.bak file should have identical permissions.</p>
 <h2>SEE ALSO</h2>
<p>criticalview.cgi(1), criticaleditor.cgi(1)</p>
