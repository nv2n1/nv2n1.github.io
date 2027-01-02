---
title: "kafs-check-config(8)"
name: "kafs-check-config"
section: "8"
letter: "k"
url: "/docs/linux/man/8-kafs-check-config/"
description: "kafs-check-config – AFS configuration check tool"
---

<p>kafs-check-config – AFS configuration check tool</p> <h2>SYNOPSIS</h2>
<pre><code>kafs-check-config [-46PDvv] [-c &lt;conffile&gt;]* [-N &lt;restriction&gt;] [&lt;cellname&gt;]*</code></pre><h2>DESCRIPTION</h2>
<p>This program is used to check the configuration for the in-kernel AFS filesystem (kAFS). This configuration is used when systemd mounts the filesystem to load up the cell database and create cell automounts in the /afs directory.</p>
<p>The configuration is also used by the kernel name resolver upcall to provide static configuration for some cells and to specify overrides and limits on DNS lookups.</p>
<p>If a list of &quot;cellname&quot; arguments is given, the listed cells will be dumped, including the sources of the Volume Location records and address records.</p> <h2>OPTIONS</h2>
<dl> 
<dt><b>-4</b></dt> 
<dd>Only show IPv4 addresses in the dump.</dd> 
<dt><b>-6</b></dt> 
<dd>Only show IPv6 addresses in the dump.</dd> 
<dt><b>-P</b></dt> 
<dd>Dump the parse tree of the configuration file(s).</dd> 
<dt><b>-D</b></dt> 
<dd>Dump the cell database extracted from the configuration.</dd> 
<dt><b>-v</b></dt> 
<dd>Increase the verbosity of the output. This may be specified multiple times.</dd> 
<dt><b>-c &lt;conffile</b>&gt;</dt> 
<dd>Specify a configuration file to read instead of the system default. This may be specified multiple times and the configuration files are read and applied in order.</dd> 
<dt><b>-N &lt;restriction</b>&gt;</dt> 
<dd>Apply a restriction to the lookup performed for the listed cells (if any are). Valid restrictions include:</dd>
</dl> <dl> 
<dt>vl-srv</dt> 
<dd>Don't use SRV records to find Volume Location servers.</dd> 
<dt>vl-afsdb</dt> 
<dd>Don't use AFSDB records to find Volume Location servers.</dd> 
<dt>vl-all</dt> 
<dd>Don't use SRV or AFSDB records to find Volume Location servers.</dd> 
<dt>vl-host</dt> 
<dd>Don't look cell name up as hostname to find a Volume Location server. <p>vl-dns</p> <p>Don't do any lookups to find Volume Location servers. Use only the static configuration.</p> </dd>
</dl>  <h2>ARGUMENT</h2>
<dl> 
<dt>&lt;cellname&gt;</dt> 
<dd>The AFS cell name to display. Multiple cells may be specified. If no cell name is specified the default cell specified in &quot;/proc/net/afs/rootcell&quot; is displayed.</dd>
</dl> <h2>EXIT STATUS</h2>
<dl> 
<dt>0 - If check okay and any dumping succeeded</dt> 
 
<dt>1 - If an error occurs during processing</dt> 
 
<dt>2 - If a command line error occurs</dt> 

</dl> <h2>EXAMPLES</h2>
<p>To display the configuration for the default cell:</p>

<pre>        # kafs-check-config
        === Found cell some-cell.org ===
          - use-dns=no
          - show-cell=no
          - status: no-lookup, from config
          - VLSERVER shelter-4.some-cell.org [good; nss]
            - address 10.0.0.48
          - VLSERVER shelter-5.some-cell.org [good; nss]
            - address 10.0.0.54
</pre>
<p>To display two specific cells:</p>

<pre>        # kafs-check-config ir.stanford.edu grand.central.org
        === Found cell ir.stanford.edu ===
          - show-cell=no
          - status: good, from SRV
          - VLSERVER afsdb3.stanford.edu [good; nss]
            - udp
            - port 7003, pref 0, weight 0
            - address 171.64.7.246
          - VLSERVER afsdb2.stanford.edu [good; nss]
            - udp
            - port 7003, pref 0, weight 0
            - address 171.64.7.234
          - VLSERVER afsdb1.stanford.edu [good; nss]
            - udp
            - port 7003, pref 0, weight 0
            - address 171.64.7.222
        === Found cell grand.central.org ===
          - show-cell=no
          - status: good, from SRV
          - VLSERVER grand.mit.edu [good; nss]
            - udp
            - port 7003, pref 0, weight 0
            - address 18.9.48.14
          - VLSERVER grand-old-opry.central.org [good; nss]
            - udp
            - port 7003, pref 0, weight 0
            - address 128.2.13.219
</pre> <h2>SEE ALSO</h2>
<p><b>kafs</b>(7), <b>kafs-client.conf</b>(5), <b>kafs-preload</b>(8)</p> <h2>COPYRIGHT</h2>
<p>Copyright (C) 2019 Red Hat, Inc. All Rights Reserved.</p>
<p>Written by David Howells (dhowells@redhat.com)</p>
<p>This program is free software; you can redistribute it and/or modify it under the terms of the GNU General Public License as published by the Free Software Foundation; either version 2 of the License, or (at your option) any later version.</p>
