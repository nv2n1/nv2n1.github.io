---
title: "ramanage(1)"
name: "ramanage"
section: "1"
letter: "r"
url: "/docs/linux/man/1-ramanage/"
description: "ramanage – utility for argus file archive management"
---

<p><b>ramanage</b> - utility for argus file archive management</p> <h2>SYNOPSIS</h2>
<pre><code>ramanage [raoptions] -r filename</code></pre><h2>DESCRIPTION</h2>
<p><b>Ramanage</b> is a utility to handle the common tasks associated with managing long-term storage of argus data files. It provides three operations: compress, upload and delete. Compression is always gzip and is built into the command via libz. Uploads are handled by libcurl, if available, and handled by an external curl executable otherwise. Uploads use HTTPS for transport and can be authenticated with either BasicAuth or SPNEGO. On Windows systems, SPNEGO will provide Kerberos V5 authentication if the system is part of a Domain (and has a host key).</p>
 <h2>OPTIONS</h2>
<p>Ramanage ignores most client options. It does pay attention to the &quot;-f&quot; option to read a configuration file, and requires a single &quot;-r&quot; option (only one file). The configuration must enable at least one command since all are off by default.</p>
 <h2>EXAMPLE INVOCATION</h2>
<p>This example runs <b>racount</b> with a specific configuration file.</p>

<pre>% ramanage -f ./ramanage-alt-config.conf \
-r argus.2012.02.13.17.20.00.out
</pre>
 <h2>AUTHORS</h2>
<pre>Eric Kinzie &lt;eric@qosient.com&gt;</pre>
 <h2>SEE ALSO</h2>
<p><b>ramanage.conf</b>(5)</p>
 <h2>COPYRIGHT</h2>
<p>Copyright (c) 2000-2024 QoSient. All rights reserved.</p>
