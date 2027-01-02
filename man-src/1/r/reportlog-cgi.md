---
title: "reportlog.cgi(1)"
name: "reportlog-cgi"
section: "1"
letter: "r"
url: "/docs/linux/man/1-reportlog-cgi/"
description: "reportlog.cgi – CGI program to report service availability log"
---

<p>reportlog.cgi – CGI program to report service availability log</p> <h2>SYNOPSIS</h2>
<pre><code>reportlog.cgi</code></pre><h2>DESCRIPTION</h2>
<p><b>reportlog.cgi</b> is invoked as a CGI script via the reportlog.sh CGI wrapper. Based on the parameters it receives, it generates an availability report for a specific host-service combination for the requested time-period. The availability report includes a calculation of the availability percentage (split out on percent green, yellow, red time), and an eventlog for the period listing the status changes that have occurred to allow for drill-down to the test reports that indicate a problem. Access to the individual historical status logs go via the <i>svcstatus.cgi(1)</i> CGI script.</p>
<p>reportlog.cgi is passed a QUERY_STRING environment variable with the following parameters:</p>
<p> <br/> HOSTSVC (the host and service to report on) <br/> STYLE (report style: &quot;crit&quot;, &quot;non-crit&quot;, &quot;all&quot;) <br/> ST (starttime in seconds since 1-1-1970 00:00 UTC) <br/> END (endtime in seconds since 1-1-1970 00:00 UTC)</p>
<p>The following non-standard parameters are handled by the Xymon version of history.cgi:</p>
<p> <br/> IP (IP address of host - for display purposes only) <br/> REPORTTIME (the REPORTTIME: setting for this host) <br/> WARNPCT (the WARNPCT: setting for this host)</p>
<p>The REPORTTIME and WARNPCT options are taken from the <i>hosts.cfg(5)</i> definition for the host, or the defaults are used. These modify the availability calculation to handle reporting against agreed Service Level Agreements re. the time of day when the service must be available, and the agreed availability level.</p>
 <h2>OPTIONS</h2>
<dl> 
<dt>--env=FILENAME</dt> 
<dd>Loads environment from FILENAME before executing the CGI.  </dd>
</dl> <h2>SEE ALSO</h2>
<p>hosts.cfg(5), xymonserver.cfg(5), svcstatus.cgi(1)</p>
