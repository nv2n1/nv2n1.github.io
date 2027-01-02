---
title: "appfeed.cgi(1)"
name: "appfeed-cgi"
section: "1"
letter: "a"
url: "/docs/linux/man/1-appfeed-cgi/"
description: "appfeed.cgi – Xymon CGI feeder for Smartphone apps"
---

<p>appfeed.cgi – Xymon CGI feeder for Smartphone apps</p> <h2>SYNOPSIS</h2>
<pre><code>appfeed.cgi [options]</code></pre><h2>DESCRIPTION</h2>
<p><b>appfeed.cgi</b> is invoked as a CGI script via the appfeed.sh CGI wrapper.</p>
<p>appfeed.cgi is optionally passed a QUERY_STRING environment variable with the &quot;filter=FILTER&quot; parameter. FILTER is a filter for the &quot;xymondboard&quot; command sent to <i>xymond(8)</i> daemon. These filters are described in detail in the <i>xymon(1)</i> manual. Typically, the filter will specify hosts found on a specific (sub)page to be returned, e.g. &quot;filter=page=webservers&quot; will cause appfeed.cgi to only return hosts that are present on the &quot;webservers&quot; page in Xymon.</p>
<p>If no filter is specified, appfeed.cgi returns data for all red, yellow or purple statuses (equivalent to the data present on the &quot;All non-green&quot; page), or if invoked with the &quot;--critical&quot; option it returns data from the &quot;Critical systems&quot; page.</p>
<p>The output is an XML document with the current status of the selected hosts/services.</p>
 <h2>OPTIONS</h2>
<dl> 
<dt>--env=FILENAME</dt> 
<dd>Loads the environment from FILENAME before executing the CGI.  </dd> 
<dt>--critical[=FILENAME]</dt> 
<dd>FILENAME specifies the &quot;Critical Systems&quot; configuration file (default: critical.cfg). appfeed.cgi will only return the statuses currently on the &quot;Critical Systems&quot; view.  </dd> 
<dt>--access=FILENAME</dt> 
<dd>In addition to the filtering done by the &quot;filter&quot; parameter or the &quot;--critical&quot; option, this option limits the output to hosts that the user has access to as defined in the Apache-compatible group-definitions in FILENAME. See <i>xymon-webaccess(5)</i> for more details of this. Note: Use of this option requires that access to the appfeed.cgi tool is password-protected by whatever means your webserver software provides, and that the login userid is available via the REMOTE_USER environment variable (this is standard CGI behaviour, so all webservers should provide it if you use the webserver's built-in authentication mechanisms).  </dd>
</dl> <h2>SEE ALSO</h2>
<p>xymon(1), critical.cfg(5), xymon-webaccess(5)</p>
