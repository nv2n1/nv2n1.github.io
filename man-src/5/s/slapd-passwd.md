---
title: "slapd-passwd(5)"
name: "slapd-passwd"
section: "5"
letter: "s"
url: "/docs/linux/man/5-slapd-passwd/"
description: "slapd-passwd – /etc/passwd backend to slapd"
---

<p>slapd-passwd – /etc/passwd backend to slapd</p> <h2>SYNOPSIS</h2>
<pre><code>/etc/ldap/slapd.conf</code></pre><h2>DESCRIPTION</h2>
<p>The PASSWD backend to <b><a href="/docs/linux/man/8-slapd/">slapd</a></b>(8) serves up the user account information listed in the system <b><a href="/docs/linux/man/5-passwd/">passwd</a></b>(5) file. This backend is provided for demonstration purposes only. The DN of each entry is &quot;uid=&lt;username&gt;,&lt;suffix&gt;&quot;. Note that non-base searches scan the entire passwd file, and are best suited for hosts with small passwd files.</p> <h2>CONFIGURATION</h2>
<p>This <b>slapd.conf</b> option applies to the PASSWD backend database. That is, it must follow a &quot;database passwd&quot; line and come before any subsequent &quot;backend&quot; or &quot;database&quot; lines. Other database options are described in the <b><a href="/docs/linux/man/5-slapd-conf/">slapd.conf</a></b>(5) manual page.</p>
<dl> 
<dt><b>file &lt;filename&gt;</b></dt> 
<dd>Specifies an alternate passwd file to use. The default is <b>/etc/passwd</b>.</dd>
</dl> <h2>ACCESS CONTROL</h2>
<p>The <b>passwd</b> backend does not honor any of the access control semantics described in <b><a href="/docs/linux/man/5-slapd-access/">slapd.access</a></b>(5). Only <b>read (=r)</b> access to the <b>entry</b> pseudo-attribute and to the other attribute values of the entries returned by the <b>search</b> operation is honored, which is performed by the frontend.</p>
 <h2>FILES</h2>
<dl> 
<dt>/etc/ldap/slapd.conf</dt> 
<dd>default slapd configuration file</dd> 
<dt>/etc/passwd</dt> 
<dd>user account information</dd>
</dl> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/5-slapd-conf/">slapd.conf</a></b>(5), <b><a href="/docs/linux/man/8-slapd/">slapd</a></b>(8), <b><a href="/docs/linux/man/5-passwd/">passwd</a></b>(5).</p>
