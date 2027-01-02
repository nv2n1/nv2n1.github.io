---
title: "criticaleditor.cgi(1)"
name: "criticaleditor-cgi"
section: "1"
letter: "c"
url: "/docs/linux/man/1-criticaleditor-cgi/"
description: "criticaleditor.cgi – Xymon Critical Systems View Editor CGI"
---

<p>criticaleditor.cgi – Xymon Critical Systems View Editor CGI</p> <h2>SYNOPSIS</h2>
<pre><code>criticaleditor.cgi</code></pre><h2>DESCRIPTION</h2>
<p><b>criticaleditor.cgi</b> is invoked as a CGI script via the criticaleditor.sh CGI wrapper.</p>
<p>criticaleditor.cgi is a web-based editor for the <i>critical.cfg(5)</i> file, which is used to configure the Xymon &quot;Critical Systems&quot; view.</p>
<p>A detailed description of how to use the editor is provided in the Xymon Web documentation, available from the &quot;Help&quot; -&gt; &quot;Critical Systems&quot; link on the Xymon website.</p>
 <h2>SECURITY</h2>
<p>Access to this CGI script should be restricted through access controls in your webserver. Editing the Critical Systems View configuration will impact the monitoring of your site.</p>
 <h2>OPTIONS</h2>
<dl> 
<dt>--config=FILENAME</dt> 
<dd>Name of the Critical Systems View configuration file. The default is critical.cfg in the $XYMONHOME/etc/ directory.  </dd> 
<dt>--env=FILENAME</dt> 
<dd>Loads the environment defined in FILENAME before executing the CGI script.  </dd> 
<dt>--area=NAME</dt> 
<dd>Load environment variables for a specific area. NB: if used, this option must appear before any --env=FILENAME option.  </dd> 
<dt>--debug</dt> 
<dd>Enables debugging output.  </dd>
</dl> <h2>SEE ALSO</h2>
<p>criticalview.cgi(1), critical.cfg(5), xymon(7)</p>
