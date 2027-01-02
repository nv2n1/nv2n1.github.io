---
title: "mythtv_recording_now(1)"
name: "mythtv_recording_now"
section: "1"
letter: "m"
url: "/docs/linux/man/1-mythtv_recording_now/"
description: "mythtv_recording_now – test whether a MythTV backend is recording now"
---

<p>mythtv_recording_now – test whether a MythTV backend is recording now</p> <h2>SYNOPSIS</h2>
<pre><code>mythtv_recording_now</code></pre><h2>DESCRIPTION</h2>
<p><b>mythtv_recording_now</b> checks to see if a MythTV backend is recording now. It checks the host which is configured in <i>/etc/default/mythtv-status</i> with the HOST setting.</p> <h2>OPTIONS</h2>
<p>None</p> <h2>EXIT STATUS</h2>
<dl> 
<dt><b>0</b></dt> 
<dd>MythTV backend is recording</dd> 
<dt><b>1</b></dt> 
<dd>MythTV backend is not recording</dd>
</dl> <h2>FILES</h2>
<p><b>/etc/default/mythtv-status</b> Config file</p> <h2>SEE ALSO</h2>
<p><b>mythtv-status</b>(1), <b>mythtv_recording_soon</b>(1).</p> <h2>AUTHOR</h2>
<p>mythtv_recording_now and this manpage were written by Andrew Ruthven &lt;andrew@etc.gen.nz&gt;.</p>
