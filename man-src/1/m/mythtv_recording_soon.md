---
title: "mythtv_recording_soon(1)"
name: "mythtv_recording_soon"
section: "1"
letter: "m"
url: "/docs/linux/man/1-mythtv_recording_soon/"
description: "mythtv_recording_soon – test whether a MythTV backend will be recording soon"
---

<p>mythtv_recording_soon – test whether a MythTV backend will be recording soon</p> <h2>SYNOPSIS</h2>
<pre><code>mythtv_recording_soon [ time in seconds ]</code></pre><h2>DESCRIPTION</h2>
<p><b>mythtv_recording_soon</b> checks to see if a MythTV backend is currently recording, or will be recording soon. It checks the host which is configured in <i>/etc/default/mythtv-status</i> with the HOST setting.</p>
<p><i>time in seconds</i> is how long &quot;soon&quot; is considered to be. It defaults to 600 (10 minutes).</p> <h2>OPTIONS</h2>
<p>None</p> <h2>EXIT STATUS</h2>
<dl> 
<dt><b>0</b></dt> 
<dd>MythTV backend is recording now, or will be recording soon</dd> 
<dt><b>1</b></dt> 
<dd>MythTV backend is not recording now and won't be recording soon</dd>
</dl> <h2>FILES</h2>
<p><b>/etc/default/mythtv-status</b> Config file</p> <h2>SEE ALSO</h2>
<p><b>mythtv-status</b>(1), <b>mythtv_recording_now</b>(1).</p> <h2>AUTHOR</h2>
<p>mythtv_recording_soon and this manpage were written by Andrew Ruthven &lt;andrew@etc.gen.nz&gt;.</p>
