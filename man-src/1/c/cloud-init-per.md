---
title: "cloud-init-per(1)"
name: "cloud-init-per"
section: "1"
letter: "c"
url: "/docs/linux/man/1-cloud-init-per/"
description: "cloud-init-per – Run a command with arguments at a specific frequency"
---

<p>cloud-init-per – Run a command with arguments at a specific frequency</p>
 <h2>SYNOPSIS</h2>
<pre><code>cloud-init-per &lt;frequency&gt; &lt;name&gt; &lt;cmd&gt; [ arg1 [ arg2 [...]]]</code></pre><h2>DESCRIPTION</h2>
<p>Run a command with arguments at a specific frequency.</p>
<p>This utility can make it easier to use boothooks or bootcmd on a per &quot;once&quot; or &quot;always&quot; basis. For example:</p>
<p> <br/> - [ cloud-init-per, once, mymkfs, mkfs, /dev/vdb ]</p>
<p>The cloud-init-per command replaced the cloud-init-run-module command.</p>
 <h2>OPTIONS</h2>
<dl> 
<dt><b>frequency</b></dt> 
<dd>This can be one of the following values: <p><b>once</b>: run only once and do not re-run for new instance-id</p> <p><b>instance</b>: run only once for a given instance-id and re-run for new instance-id</p> <p><b>always</b>: run every boot</p>  </dd> 
<dt><b>name</b></dt> 
<dd>A name to give the command to run to show up in logs.  </dd> 
<dt><b>cmd [ arg1 [ arg2 [...]]]</b></dt> 
<dd>The actual command to run followed by any additional arguments.  </dd>
</dl> <h2>COPYRIGHT</h2>
<p>Copyright (C) 2020 Canonical Ltd. License GPL-3 or Apache-2.0</p>
 <h2>SEE ALSO</h2>
<p>Full documentation at: &lt;https://docs.cloud-init.io&gt;</p>
