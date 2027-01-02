---
title: "flappclient(1)"
name: "flappclient"
section: "1"
letter: "f"
url: "/docs/linux/man/1-flappclient/"
description: "flappclient – foolscap client"
---

<p>flappclient – foolscap client</p> <h2>SYNOPSIS</h2>
<pre><code>flappclient (upload-file|run-command)</code></pre><h2>DESCRIPTION</h2>
<p>This client invokes a remote services that is running as part of a 'flappserver'. Each service lives at the specific secret FURL, which starts with 'pb://'. This FURL can be passed on the command line with --furl=FURL, or it can be stored in a file (along with the comment lines that start with '#') and passed with --furlfile=FILE.</p>
<p>The options are described below.</p> <h2>OPTIONS</h2>
<dl> 
<dt><b>furl</b></dt> 
<dd>FURL of the service to contact.</dd> 
<dt><b>furlfile</b></dt> 
<dd>File containing the FURL of the service.</dd> 
<dt><b>version</b></dt> 
<dd>Show the version.</dd> 
<dt><b>help</b></dt> 
<dd>Show the embedded help.</dd>
</dl> <h2>AUTHOR</h2>
<p><b>flappclient</b> is a tool that ships with foolscap, created by Brian Warner.</p>
<p>This manual page was written by Elliot Murphy &lt;elliot@ubuntu.com&gt;, for the Debian project (but may be used by others).</p>
