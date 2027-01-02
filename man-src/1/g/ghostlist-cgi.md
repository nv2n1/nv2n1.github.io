---
title: "ghostlist.cgi(1)"
name: "ghostlist-cgi"
section: "1"
letter: "g"
url: "/docs/linux/man/1-ghostlist-cgi/"
description: "ghostlist.cgi – CGI program to view ghost clients"
---

<p>ghostlist.cgi – CGI program to view ghost clients</p> <h2>SYNOPSIS</h2>
<pre><code>ghostlist.cgi</code></pre><h2>DESCRIPTION</h2>
<p><b>ghostlist.cgi</b> is invoked as a CGI script via the ghostlist.sh CGI wrapper.</p>
<p>It generates a listing of the Xymon clients that have reported data to the Xymon server, but are not listed in the <i>hosts.cfg(5)</i> file. Data from these clients - called &quot;ghosts&quot; - are ignored, since Xymon does not know which webpage to present the data on.</p>
<p>The listing includes the hostname that the client reports with, the IP-address where the report came from, and how long ago the report arrived.</p>
<p>By far the most common reason for hosts showing up here is that the client uses a hostname without a DNS domain, but the hosts.cfg file uses the hostname with the DNS domain. Or vice versa. You can then use a <b>CLIENT</b> setting in the hosts.cfg file to match the two hostnames together.</p>
 <h2>OPTIONS</h2>
<dl> 
<dt>--env=FILENAME</dt> 
<dd>Loads the environment defined in FILENAME before executing the CGI script.  </dd>
</dl> <h2>SEE ALSO</h2>
<p>hosts.cfg(5), xymonserver.cfg(5)</p>
