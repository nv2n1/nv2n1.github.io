---
title: "DNS::nsdiff(3)"
name: "dns-nsdiff"
section: "3"
letter: "d"
url: "/docs/linux/man/3-dns-nsdiff/"
description: "DNS::nsdiff – the nsdiff, nspatch, and nsvi scripts"
---

<p>DNS::nsdiff – the nsdiff, nspatch, and nsvi scripts</p> <h2>DESCRIPTION</h2>
<p>This is a stub module for overview documentation. There are three scripts in the DNS::nsdiff distribution:</p>
<dl> 
<dt><b>nsdiff</b></dt> 
<dd>The <b>nsdiff</b> program examines the old and new versions of a DNS zone, and outputs the differences as a script for use by BIND's <b>nsupdate</b> program. It provides a bridge between static zone files and dynamic updates.</dd> 
<dt><b>nspatch</b></dt> 
<dd>The <b>nspatch</b> script is a wrapper around &quot;nsdiff | nsupdate&quot; that checks and reports errors in a manner suitable for running from <b>cron</b>.</dd> 
<dt><b>nsvi</b></dt> 
<dd>The <b>nsvi</b> script makes it easy to edit a dynamic zone.</dd>
</dl> <h2>VERSION</h2>
<pre>  This is DNS::nsdiff-1.85 &lt;https://dotat.at/prog/nsdiff/&gt;
  Written by Tony Finch &lt;fanf2@cam.ac.uk&gt; &lt;dot@dotat.at&gt;
  at Cambridge University Information Services.
  You may do anything with this. It has no warranty.
</pre> <h2>SEE ALSO</h2>
<p><b>nsdiff</b>(1), <b>nspatch</b>(1), <b>nsvi</b>(1), <b><a href="/docs/linux/man/1-nsupdate/">nsupdate</a></b>(1)</p>
