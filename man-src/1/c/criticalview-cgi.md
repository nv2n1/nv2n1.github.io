---
title: "criticalview.cgi(1)"
name: "criticalview-cgi"
section: "1"
letter: "c"
url: "/docs/linux/man/1-criticalview-cgi/"
description: "criticalview.cgi – Xymon Critical Systems view CGI"
---

<p>criticalview.cgi – Xymon Critical Systems view CGI</p> <h2>SYNOPSIS</h2>
<pre><code>criticalview.cgi</code></pre><h2>DESCRIPTION</h2>
<p><b>criticalview.cgi</b> is invoked as a CGI script via the criticalview.sh CGI wrapper.</p>
<p>criticalview.cgi matches the current critical statuses against the <i>critical.cfg(5)</i> file, and generates the &quot;Critical Systems&quot; view.</p>
 <h2>RELATION TO OLD CRITICAL PAGE</h2>
<p>This view is a replacement for the statically generated &quot;critical&quot; page provided in versions of Xymon prior to version 4.2. Although the &quot;critical&quot; pages are supported throughout Xymon 4.x, it is recommended that You switch to the newer Critical Systems view provided by this CGI.</p>
 <h2>OPTIONS</h2>
<dl> 
<dt>--acklevel=NUMBER</dt> 
<dd>Sets the acknowledgment level for acknowledgments sent via the <i>ackinfo.cgi(1)</i> page. Note that this may be overridden by the configuration of the ackinfo.cgi utility.  </dd> 
<dt>--tooltips</dt> 
<dd>Hide the host description in a &quot;tooltip&quot;, i.e. it will be shown when your mouse hovers over the hostname on the webpage. This saves space on the display so there is more room for the status columns.  </dd> 
<dt>--hffile=PREFIX</dt> 
<dd>Define the header/footer files used when building the webpage. The actual files used will be PREFIX_header and PREFIX_footer found in the ~xymon/server/web/ directory. Default: critical.  </dd> 
<dt>--env=FILENAME</dt> 
<dd>Loads the environment defined in FILENAME before executing the CGI script.  </dd> 
<dt>--area=NAME</dt> 
<dd>Load environment variables for a specific area. NB: if used, this option must appear before any --env=FILENAME option.  </dd> 
<dt>--debug</dt> 
<dd>Enables debugging output.  </dd> 
<dt>--config=FILENAME</dt> 
<dd>Use FILENAME as the configuration file for the Critical Systems information. The default is to load this from $XYMONHOME/etc/critical.cfg  </dd> 
<dt>--config=ID:FILENAME</dt> 
<dd>Allows the use of multiple Critical Systems configuration files on a single webpage. &quot;ID&quot; is a text that will be shown on the web page prior to the critical systems from FILENAME. This option can be repeated to include critical systems from multiple configurations.  </dd>
</dl> <h2>ENVIRONMENT VARIABLES</h2>
<dl> 
<dt>XYMONHOME</dt> 
<dd>Used to locate the template files for the generated web pages.  </dd> 
<dt>QUERY_STRING</dt> 
<dd>Contains the parameters for the CGI script.  </dd>
</dl> <h2>SEE ALSO</h2>
<p>ackinfo.cgi(1), xymon(7)</p>
