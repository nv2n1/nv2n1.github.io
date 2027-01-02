---
title: "kafs(7)"
name: "kafs"
section: "7"
letter: "k"
url: "/docs/linux/man/7-kafs/"
description: "kafs – In-kernel AFS filesystem"
---

<p>kafs – In-kernel AFS filesystem</p> <h2></h2> <h2>DESCRIPTION</h2>
<p>&quot;kafs&quot; is a network filesystem driver in the Linux kernel that is able to access AFS cells and the servers contained therein to locate the logical volumes that comprise the cell and the files contained in each volume.</p>
<p>It supports transport over IPv4 UDP and IPv6 UDP and security based on Kerberos. The authentication token is used to define the user for the purpose of providing access control as well as providing communications security.</p>
<p>The filesystem is of type &quot;afs&quot; and the mount command can be used to mount afs volumes manually using the &quot;-t&quot; flag on <b><a href="/docs/linux/man/8-mount/">mount</a></b>(8).</p> <h2>SETTING UP</h2>
<p>The &quot;kafs-client&quot; package should be installed to so that systemd is configured to include a mount of AFS dynamic root on /afs. Note that mounting /afs is not enabled by default, so if it is needed, then &quot;systemd&quot; should be told to enable it. This can be done with the following step:</p>

<pre>      systemctl enable afs.mount
</pre>
<p>This will mount a special directory on &quot;/afs&quot; which will be populated by an automount directory for each cell listed in the configuration. Doing a pathwalk into one of these directories will result in the &quot;afs.cell&quot; volume from the cell being mounted onto that directory.</p>
<p>Local configuration should be placed in a file in the /etc/kafs/client.d/ directory. This will be included from /etc/client.conf file.</p>
<p>Typically in the local configuration, the local cell name would be specified and backup details of its Volume Location server addresses would be given.</p>
<p>Also any overrides for the @sys filename substitution would be specified. See <b>kafs-client.conf</b>(5).</p> <h2>OPERATION</h2>
<p>Once the kafs-client is set up (and if there's no local cell, this is practically zero-conf, provided the cells to be accessed are properly set up with AFSDB or SRV records in the DNS), the /afs directory can be accessed:</p>

<pre>      ls /afs/&lt;cell&gt;/location/within/cell
</pre>
<p>For example:</p>

<pre>      ls /afs/rivendell.example.com/doc
</pre>
<p>The user isn't limited to cells listed in /afs, but any cell can be tried by just substituting the name of the cell into the above formula. It does require the target to have DNS-based configuration provided.</p>
<p>Note that each logical volume gets a discrete superblock and links between volumes turn into kernel mountpoints that, if stepped on, cause the appropriate volume to be mounted over them.</p> <h2>SECURITY</h2>
<p>kafs supports Kerberos-based authentication and communication encryption through the use of Kerberos. &quot;kinit&quot; program can be use to authenticate with a Kerberos server:</p>

<pre>      kinit myname@RIVENDELL.EXAMPLE.COM
</pre>
<p>and then the &quot;aklog-kafs&quot; program to get a ticket for the kernel filesystem to use:</p>

<pre>      aklog-kafs rivendell.example.com
</pre>
<p>This will be placed on the caller's session keyring and can be viewed there with:</p>

<pre>      keyctl show
</pre>
<p>Note that the default realm is assumed to be the same as the cell name, but in all upper case.</p> <h2>SEE ALSO</h2>
<p><b>aklog-kafs</b>(1), <b>kafs-client.conf</b>(5), <b><a href="/docs/linux/man/1-keyctl/">keyctl</a></b>(1), <b><a href="/docs/linux/man/1-kinit/">kinit</a></b>(1), <b>rxrpc</b>(7), <b><a href="/docs/linux/man/7-session-keyring/">session-keyring</a></b>(7), <b><a href="/docs/linux/man/1-systemctl/">systemctl</a></b>(1)</p> <h2>COPY RIGHT</h2>
<p>Copyright (C) 2019 Red Hat, Inc. All Rights Reserved.</p>
<p>Written by David Howells (dhowells@redhat.com)</p>
<p>This program is free software; you can redistribute it and/or modify it under the terms of the GNU General Public License as published by the Free Software Foundation; either version 2 of the License, or (at your option) any later version.</p>
