---
title: "findhost.cgi(1)"
name: "findhost-cgi"
section: "1"
letter: "f"
url: "/docs/linux/man/1-findhost-cgi/"
description: "findhost.cgi – Xymon CGI script to find hosts"
---

<p>findhost.cgi – Xymon CGI script to find hosts</p> <h2>SYNOPSIS</h2>
<pre><code>findhost.cgi?host=REGEX</code></pre><h2>DESCRIPTION</h2>
<p><b>findhost.cgi</b> is invoked as a CGI script via the findhost.sh CGI wrapper.</p>
<p>findhost.cgi is passed a QUERY_STRING environment variable with the &quot;host=REGEX&quot; parameter. The REGEX is a Posix regular expression (see <i><a href="/docs/linux/man/7-regex/">regex</a>(7)</i> ) describing the hostnames to look for. A trailing wildcard is assumed on all hostnames - e.g. requesting the hostname &quot;www&quot; will match any host whose name begins with &quot;www&quot;.</p>
<p>It then produces a single web page, listing all of the hosts that matched any of the hostnames, with links to the Xymon webpages where they are located.</p>
<p>The output page lists hosts in the order they appear in the <i>hosts.cfg(5)</i> file.</p>
<p>A sample web page implementing the search facility is included with xymongen, you access it via the URL /xymon/help/findhost.html.</p>
 <h2>OPTIONS</h2>
<dl> 
<dt>--env=FILENAME</dt> 
<dd>Loads the environment from FILENAME before executing the CGI.  </dd>
</dl> <h2>FILES</h2>
<dl> 
<dt>$XYMONHOME/web/findhost_header</dt> 
<dd>HTML header file for the generated web page  </dd> 
<dt>$XYMONHOME/web/findhost_footer</dt> 
<dd>HTML footer file for the generated web page  </dd> 
<dt>$XYMONHOME/web/findhost_form</dt> 
<dd>Query form displayed when findhost.cgi is called with no parameters.  </dd>
</dl> <h2>ENVIRONMENT VARIABLES</h2>
<dl> 
<dt>HOSTSCFG</dt> 
<dd>findhost.cgi uses the HOSTSCFG environment variable to find the hosts.cfg file listing all known hosts and their page locations.  </dd> 
<dt>XYMONHOME</dt> 
<dd>Used to locate the template files for the generated web pages.  </dd>
</dl> <h2>SEE ALSO</h2>
<p>xymongen(1), hosts.cfg(5), xymonserver.cfg(5)</p>
