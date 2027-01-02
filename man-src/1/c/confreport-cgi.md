---
title: "confreport.cgi(1)"
name: "confreport-cgi"
section: "1"
letter: "c"
url: "/docs/linux/man/1-confreport-cgi/"
description: "confreport.cgi – Xymon Configuration report"
---

<p>confreport.cgi – Xymon Configuration report</p> <h2>SYNOPSIS</h2>
<pre><code>confreport.cgi</code></pre><h2>DESCRIPTION</h2>
<p><b>confreport.cgi</b> is invoked as a CGI script via the confreport.sh CGI wrapper.</p>
<p><b>confreport.cgi</b> provides a plain HTML (Web) report of the Xymon configuration for a group of hosts; which hosts are included is determined by the hosts available on the webpage from where the CGI script is invoked.</p>
<p>The configuration report include the hostnames, a list of the statuses monitored for each host, and if applicable any configuration settings affecting these. Alerts that may be triggered by status changes are also included.</p>
<p>The report is plain HTML without any images included, and therefore suitable for inclusion into e-mails or other documents that may be accessed outside the Xymon system.</p>
 <h2>OPTIONS</h2>
<dl> 
<dt>--critical</dt> 
<dd>Report only on the statuses that are configured to show up on the <b>Critical Systems</b> view.  </dd> 
<dt>--old-nk-config</dt> 
<dd>Use the deprecated <b>NK</b> tag in hosts.cfg to determine if tests appear on the Critical Systems view.  </dd> 
<dt>--env=FILENAME</dt> 
<dd>Loads the environment defined in FILENAME before executing the CGI script.  </dd> 
<dt>--area=NAME</dt> 
<dd>Load environment variables for a specific area. NB: if used, this option must appear before any --env=FILENAME option.  </dd> 
<dt>--debug</dt> 
<dd>Enables debugging output.  </dd> 
<dt>--nkconfig=FILENAME</dt> 
<dd>Use FILENAME as the configuration file for the Critical Systems information. The default is to load this from $XYMONHOME/etc/critical.cfg  </dd>
</dl> <h2>BUGS</h2>
<p>Client-side configuration done in the <i>analysis.cfg(5)</i> is not currently reflected in the report.</p>
<p>Critical Systems view configuration is not reflected in the report.</p>
 <h2>SEE ALSO</h2>
<p>hosts.cfg(5), alerts.cfg(5), analysis.cfg(5), xymon(7)</p>
