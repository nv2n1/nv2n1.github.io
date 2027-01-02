---
title: "cloud-id(1)"
name: "cloud-id"
section: "1"
letter: "c"
url: "/docs/linux/man/1-cloud-id/"
description: "cloud-id – Report the canonical cloud-id for this instance"
---

<p>cloud-id – Report the canonical cloud-id for this instance</p>
 <h2>SYNOPSIS</h2>
<pre><code>cloud-id [-h] [-j] [-l] [-i &lt;INSTANCE_DATA&gt;]</code></pre><h2>DESCRIPTION</h2>
<p>cloud-id is the lowercase name of the cloud datasource discovered.</p>
<p>The cloud-id will be 'not run' when systemd generator has not run yet. The cloud-id will be 'disabled' when cloud-init is disabled or when ds-identify did not find a valid datasource.</p>
<p>See cloud-init status --long for more information.</p>
 <h2>OPTIONS</h2>
<dl> 
<dt><b>-h, --help</b></dt> 
<dd>Show help message and exit  </dd> 
<dt><b>-j, --json</b></dt> 
<dd>Report all standardized cloud-id information as json  </dd> 
<dt><b>-l, --long</b></dt> 
<dd>Report extended cloud-id information as tab-delimited string  </dd>
</dl> <h2>EXIT STATUS</h2>
<dl> 
<dt>0</dt> 
<dd>On success</dd> 
<dt>1</dt> 
<dd>Due to an error</dd> 
<dt>2</dt> 
<dd>Due to cloud-init in a disabled state. See: cloud-init status --long</dd> 
<dt>3</dt> 
<dd>The cloud-init generator and discovery has not yet run.  </dd>
</dl> <h2>COPYRIGHT</h2>
<p>Copyright (C) 2021 Canonical Ltd. License GPL-3 or Apache-2.0</p>
 <h2>SEE ALSO</h2>
<p>Full documentation at: &lt;https://docs.cloud-init.io&gt;</p>
