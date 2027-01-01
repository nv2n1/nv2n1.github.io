---
title: "sqlgrey-logstats(1)"
name: "sqlgrey-logstats"
section: "1"
letter: "s"
url: "/docs/linux/man/1-sqlgrey-logstats/"
description: "sqlgrey-logstats – SQLgrey log parser"
---

<p>sqlgrey-logstats – SQLgrey log parser</p> <h2>SYNOPSIS</h2>
<p>sqlgrey-logstats [options...] &lt; syslogfile</p><pre><code> -h, --help             display this help and exit
     --man              display man page
     --version          output version information and exit
     --debug            output detailed log parsing steps
 -y, --yesterday        compute stats for yesterday
 -t, --today            compute stats for today
     --lasthour         compute stats for last hour
 -d, --lastday          compute stats for last 24 hours
 -w, --lastweek         compute stats for last 7 days
     --programname      program name looked into log file
     --top-from         how many from AWL entries to print (default: all)
     --top-domain       how many domain AWL entries to print (default: all)
     --top-spam         how many SPAM sources to print (default: all)
     --top-throttled    how many throttled sources to print (default: all)
     --print-delayed    print delayed sources (default: don't)</code></pre><h2>DESCRIPTION</h2>
<p>sqlgrey-logstats ...</p> <h2>SEE ALSO</h2>
<p>See &lt;http://www.greylisting.org/&gt; for a description of what greylisting is and &lt;http://www.postfix.org/SMTPD_POLICY_README.html&gt; for a description of how Postfix policy servers work.</p> <h2>COPYRIGHT</h2>
<p>Copyright (c) 2004 by Lionel Bouton.</p> <h2>LICENSE</h2>
<p>This program is free software; you can redistribute it and/or modify it under the terms of the GNU General Public License as published by the Free Software Foundation; either version 2 of the License, or (at your option) any later version.</p>
<p>This program is distributed in the hope that it will be useful, but WITHOUT ANY WARRANTY; without even the implied warranty of MERCHANTABILITY or FITNESS FOR A PARTICULAR PURPOSE. See the GNU General Public License for more details.</p>
<p>You should have received a copy of the GNU General Public License along with this program; if not, write to the Free Software Foundation, Inc., 59 Temple Place, Suite 330, Boston, MA 02111-1307 USA</p> <h2>AUTHOR</h2>
<p>Lionel Bouton &lt;lionel-dev@bouton.name&gt;</p>
