---
title: "snapshot.cgi(1)"
name: "snapshot-cgi"
section: "1"
letter: "s"
url: "/docs/linux/man/1-snapshot-cgi/"
description: "snapshot.cgi – CGI program to rebuild the Xymon webpages for a specific point in time."
---

<p>snapshot.cgi – CGI program to rebuild the Xymon webpages for a specific point in time.</p> <h2>SYNOPSIS</h2>
<pre><code>snapshot.cgi</code></pre><h2>DESCRIPTION</h2>
<p><b>snapshot.cgi</b> is invoked as a CGI script via the snapshot.sh CGI wrapper. It rebuilds the Xymon web pages to the look they had at a particular point in time, based upon the historical information logged about events.</p>
<p>snapshot.cgi is passed a QUERY_STRING environment variable with the following parameters:</p>
<p> <br/> mon (Start month of the snapshot) <br/> day (Start day-of-month of the snapshot) <br/> yr (Start year of the snapshot) <br/> hour (Start hour of the snapshot) <br/> min (Start minute of the snapshot) <br/> sec (Start second of the snapshot)</p>
<p>The &quot;month&quot; parameters must be specified as the three-letter english month name abbreviation: Jan, Feb, Mar ...</p>
<p>&quot;day&quot; must be in the range 1..31; &quot;yr&quot; must be specified including century (e.g. &quot;2003&quot;). &quot;hour&quot; must be specified using a 24-hour clock.</p>
<p>All of the processing involved in generating the report is done by invoking <i>xymongen(1)</i> with the proper &quot;--snapshot&quot; option.</p>
 <h2>OPTIONS</h2>
<dl> 
<dt>--env=FILENAME</dt> 
<dd>Load environment from FILENAME before executing the CGI.  </dd> 
<dt>xymongen-options</dt> 
<dd>All options except &quot;--env&quot; are passed on to the <i>xymongen(1)</i> program building the snapshot files.  </dd>
</dl> <h2>ENVIRONMENT VARIABLES</h2>
<dl> 
<dt>XYMONGENSNAPOPTS</dt> 
<dd>xymongen options passed by default to the snapshot.cgi script. This happens in the snapshot.sh CGI wrapper script.</dd> 
<dt>XYMONHOME</dt> 
<dd>Home directory of the Xymon server files</dd> 
<dt>XYMONSNAPDIR</dt> 
<dd>Directory where generated snapshots are stored. This directory must be writable by the userid executing the CGI script, typically &quot;www&quot;, &quot;apache&quot; or &quot;nobody&quot;. Default: $XYMONHOME/www/snap/</dd> 
<dt>XYMONSNAPURL</dt> 
<dd>The URL prefix to use when accessing the reports via a browser. Default: $XYMONWEB/snap   </dd>
</dl> <h2>SEE ALSO</h2>
<p>xymongen(1), hosts.cfg(5), xymonserver.cfg(5)</p>
