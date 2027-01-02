---
title: "kafs-preload(8)"
name: "kafs-preload"
section: "8"
letter: "k"
url: "/docs/linux/man/8-kafs-preload/"
description: "kafs-preload – AFS filesystem configuration preloader"
---

<p>kafs-preload – AFS filesystem configuration preloader</p> <h2>SYNOPSIS</h2>
<pre><code>kafs-preload [-Dv] [&lt;configuration file&gt;]</code></pre><h2>DESCRIPTION</h2>
<p>This program loads static configuration into the AFS filesystem, such as preloading cells, setting the workstation cell (@cell), and the system identifier list (@sys).</p>
<p>This program is not usually invoked directly, but rather is usually called from a systemd service unit file. If the properties sysname or thiscell are changed in the kafs client configuration file running kafs-preload will update the /proc files.</p> <h2>OPTIONS</h2>
<dl> 
<dt><b>-D</b></dt> 
<dd>Execute in debug mode. Instead of writing to various /proc files, write to stdout.</dd> 
<dt><b>-v</b></dt> 
<dd>Increase the verbosity of the output. This may be specified multiple times.</dd>
</dl> <h2>EXIT STATUS</h2>
<dl> 
<dt>0 - On success</dt> 
 
<dt>1 - If an error occurs during processing</dt> 
 
<dt>2 - If a command line error occurs</dt> 
 
<dt>3 - If bad configuration is detected</dt> 

</dl> <h2>EXAMPLE</h2>
<pre>      # kafs-preload -v /etc/kafs/client.conf
      kAFS: Preloading cell database
      INFO: rootcell set to ca-zephyr.org
      INFO: sysname set to x86_64
</pre> <h2>SEE ALSO</h2>
<p><b>kafs-client.conf</b>(5), <b>aklog-kafs</b>(1), <b>kafs</b>(7), <b><a href="/docs/linux/man/5-proc/">proc</a></b>(5)</p> <h2>COPYRIGHT</h2>
<p>Copyright (C) 2020 Red Hat, Inc. All Rights Reserved.</p>
<p>Written by David Howells (dhowells@redhat.com)</p>
<p>This program is free software; you can redistribute it and/or modify it under the terms of the GNU General Public License as published by the Free Software Foundation; either version 2 of the License, or (at your option) any later version.</p>
