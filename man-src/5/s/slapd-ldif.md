---
title: "slapd-ldif(5)"
name: "slapd-ldif"
section: "5"
letter: "s"
url: "/docs/linux/man/5-slapd-ldif/"
description: "slapd-ldif – LDIF backend to slapd"
---

<p>slapd-ldif – LDIF backend to slapd</p> <h2>SYNOPSIS</h2>
<pre><code>/etc/ldap/slapd.conf</code></pre><h2>DESCRIPTION</h2>
<p>The LDIF backend to <b><a href="/docs/linux/man/8-slapd/">slapd</a></b>(8) is a basic storage backend that stores entries in text files in LDIF format, and exploits the filesystem to create the tree structure of the database. It is intended as a cheap, low performance easy to use backend, and it is exploited by higher-level internal structures to provide a permanent storage.</p> <h2>CONFIGURATION</h2>
<p>These <b>slapd.conf</b> options apply to the LDIF backend database. That is, they must follow a &quot;database ldif&quot; line and come before any subsequent &quot;backend&quot; or &quot;database&quot; lines. Other database options are described in the <b><a href="/docs/linux/man/5-slapd-conf/">slapd.conf</a></b>(5) manual page.</p>
<dl> 
<dt><b>directory &lt;dir&gt;</b></dt> 
<dd>Specify the directory where the database tree starts. The directory must exist and grant appropriate permissions (rwx) to the identity slapd is running with.</dd>
</dl> <h2>ACCESS CONTROL</h2>
<p>The <b>LDIF</b> backend does not honor any of the access control semantics described in <b><a href="/docs/linux/man/5-slapd-access/">slapd.access</a></b>(5). Only <b>read (=r)</b> access to the <b>entry</b> pseudo-attribute and to the other attribute values of the entries returned by the <b>search</b> operation is honored, which is performed by the frontend.</p> <h2>FILES</h2>
<dl> 
<dt>/etc/ldap/slapd.conf</dt> 
<dd>default slapd configuration file</dd>
</dl> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/5-slapd-conf/">slapd.conf</a></b>(5), <b><a href="/docs/linux/man/5-slapd-config/">slapd-config</a></b>(5), <b><a href="/docs/linux/man/8-slapd/">slapd</a></b>(8), <b><a href="/docs/linux/man/5-ldif/">ldif</a></b>(5).</p> <h2>AUTHOR</h2>
<p>Eric Stokes</p>
