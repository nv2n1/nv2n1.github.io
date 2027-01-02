---
title: "enadis.cgi(8)"
name: "enadis-cgi"
section: "8"
letter: "e"
url: "/docs/linux/man/8-enadis-cgi/"
description: "enadis.cgi – CGI program to enable/disable Xymon tests"
---

<p>enadis.cgi – CGI program to enable/disable Xymon tests</p> <h2>SYNOPSIS</h2>
<pre><code>enadis.cgi (invoked via CGI from webserver)</code></pre><h2>DESCRIPTION</h2>
<p><b>enadis.cgi</b> is a CGI tool for disabling and enabling hosts and tests monitored by Xymon. You can disable monitoring of a single test, all tests for a host, or multiple hosts - immediately or at a future point in time.</p>
<p>enadis.cgi runs as a CGI program, invoked by your webserver. It is normally run via a wrapper shell-script in the secured CGI directory for Xymon.</p>
<p>enadis.cgi is the back-end script for the enable/disable form present on the &quot;info&quot; status-pages. It can also run in &quot;stand-alone&quot; mode, in which case it displays a web form allowing users to select what to enable or disable.</p>

 <h2>OPTIONS</h2>
<dl> 
<dt>--no-cookies</dt> 
<dd>Normally, enadis.cgi uses a cookie sent by the browser to initially filter the list of hosts presented. If this is not desired, you can turn off this behaviour by calling acknowledge.cgi with the --no-cookies option. This would normally be placed in the CGI_ENADIS_OPTS setting in <i>cgioptions.cfg(5)</i>  </dd> 
<dt>--env=FILENAME</dt> 
<dd>Load the environment from FILENAME before executing the CGI.  </dd> 
<dt>--area=NAME</dt> 
<dd>Load environment variables for a specific area. NB: if used, this option must appear before any --env=FILENAME option.  </dd>
</dl> <h2>FILES</h2>
<dl> 
<dt>$XYMONHOME/web/maint_{header,form,footer}</dt> 
<dd>HTML template header  </dd>
</dl> <h2>BUGS</h2>
<p>When using alternate pagesets, hosts will only show up on the Enable/Disable page if this is accessed from the primary page in which they are defined. So if you have hosts on multiple pages, they will only be visible for disabling from their main page which is not what you would expect.</p>
 <h2>SEE ALSO</h2>
<p>xymon(7)</p>
