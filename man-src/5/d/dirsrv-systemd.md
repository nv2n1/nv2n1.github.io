---
title: "dirsrv.systemd(5)"
name: "dirsrv-systemd"
section: "5"
letter: "d"
url: "/docs/linux/man/5-dirsrv-systemd/"
description: "/etc/sysconfig/dirsrv.systemd – Systemd EnvironmentFile for Directory Server."
---

<p>/etc/sysconfig/dirsrv.systemd – Systemd EnvironmentFile for Directory Server.</p>
 <h2>SYNOPSIS</h2>
<pre><code>/etc/sysconfig/dirsrv.systemd</code></pre><h2>DESCRIPTION</h2>
<p>dirsrv.systemd</p>
<p>This controls the resources to the direct child of systemd, in this case ns-slapd. Because we are type notify we receive these limits correctly.</p>
<p>For more information see man systemd.exec and man systemd.resource-control</p>
 <h2>AUTHOR</h2>
<p>dirsrv.systemd was written by the 389 Project.</p> <h2>REPORTING BUGS</h2>
<p>Report bugs to https://github.com/389ds/389-ds-base/issues/new</p> <h2>COPYRIGHT</h2>
<p>Copyright © 2018 Red Hat, Inc.</p>
