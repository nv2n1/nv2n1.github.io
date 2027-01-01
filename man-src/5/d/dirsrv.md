---
title: "dirsrv(5)"
name: "dirsrv"
section: "5"
letter: "d"
url: "/docs/linux/man/5-dirsrv/"
description: "/etc/sysconfig/dirsrv – Systemd EnvironmentFile that affects all Directory Server instances."
---

<p>/etc/sysconfig/dirsrv – Systemd EnvironmentFile that affects all Directory Server instances.</p>
 <h2>SYNOPSIS</h2>
<pre><code>/etc/sysconfig/dirsrv</code></pre><h2>DESCRIPTION</h2>
<p>dirsrv</p>
<p>This file is sourced by dirsrv upon startup to set the default environment for all directory server instances. To set instance specific defaults, use the file in the same directory called dirsrv-instance where &quot;instance&quot; is the name of your directory server instance e.g. dirsrv-localhost for the slapd-localhost instance.</p>
<p>This file is in systemd EnvironmentFile format - see man systemd.exec</p>
 <h2>EXAMPLE</h2>
<p>LD_PRELOAD=/usr/lib64/dirsrv/lib/libjemalloc.so.2</p>

 <h2>AUTHOR</h2>
<p>dirsrv was written by the 389 Project.</p> <h2>REPORTING BUGS</h2>
<p>Report bugs to https://github.com/389ds/389-ds-base/issues/new</p> <h2>COPYRIGHT</h2>
<p>Copyright © 2018 Red Hat, Inc.</p>
