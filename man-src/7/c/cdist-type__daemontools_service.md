---
title: "cdist-type__daemontools_service(7)"
name: "cdist-type__daemontools_service"
section: "7"
letter: "c"
url: "/docs/linux/man/7-cdist-type__daemontools_service/"
description: "cdist-type__daemontools_service – Create a daemontools-compatible service dir."
---

<p>cdist-type__daemontools_service – Create a daemontools-compatible service dir.</p> <h2>DESCRIPTION</h2>
<p>Create a directory structure compatible with daemontools-like service management.</p>
<p>Note that svc must be present on the target system.</p>
<p>The object ID will be used as the service name.</p> <h2>REQUIRED PARAMETERS</h2>
<p>None.</p> <h2>OPTIONAL PARAMETERS</h2> <dl> 
<dt><b>run</b></dt> 
<dd>Command to run. exec-ing and stderr redirection will be added. One of run, run-file must be specified. <p>Example: <i>my-program</i></p> </dd> 
<dt><b>run-file</b></dt> 
<dd>File to save as &lt;servicedir&gt;/run. One of run, run-file must be specified. <p>Example:</p> </dd>
</dl>
<pre>#!/bin/sh
exec 2&gt;&amp;1
exec my_program
</pre>
<dl> 
<dt><b>log-run</b></dt> 
<dd>Command to run for log consumption. Default: <i>multilog t ./main</i></dd> 
<dt><b>servicedir</b></dt> 
<dd>Directory to install into. Default: <i>/service</i></dd>
</dl><h2>BOOLEAN PARAMETERS</h2>
<p>None.</p> <h2>EXAMPLES</h2> 
<pre>require=&quot;__daemontools&quot; __daemontools_service prometheus --run &quot;setuidgid prometheus $GOBIN/prometheus $FLAGS&quot;
</pre>
<h2>SEE ALSO</h2>
<p><b>cdist-type__daemontools</b>(7)</p> <h2>AUTHORS</h2>
<p>Kamila Součková &lt;&lt;kamila--@--ksp.sk&gt;&gt;</p> <h2>COPYING</h2>
<p>Copyright (C) 2017 Kamila Součková. You can redistribute it and/or modify it under the terms of the GNU General Public License as published by the Free Software Foundation, either version 3 of the License, or (at your option) any later version.</p> <h2>Copyright</h2>
<p>ungleich GmbH 2021</p>
