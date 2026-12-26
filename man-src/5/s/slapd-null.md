---
title: "slapd-null(5)"
name: "slapd-null"
section: "5"
letter: "s"
url: "/docs/linux/man/5-slapd-null/"
description: "slapd-null – Null backend to slapd"
---

<p>slapd-null – Null backend to slapd</p> <h2>SYNOPSIS</h2>
<pre><code>/etc/ldap/slapd.conf</code></pre><h2>DESCRIPTION</h2>
<p>The Null backend to <b><a href="/docs/linux/man/8-slapd/">slapd</a></b>(8) is surely the most useful part of <b>slapd</b>: <br/> - Searches return success but no entries. <br/> - Compares return compareFalse. <br/> - Updates return success (unless readonly is on) but do nothing. <br/> - Binds other than as the rootdn fail unless the database option &quot;bind on&quot; is given. <br/> - The <b><a href="/docs/linux/man/8-slapadd/">slapadd</a></b>(8) and <b><a href="/docs/linux/man/8-slapcat/">slapcat</a></b>(8) tools are equally exciting. <br/> Inspired by the /dev/null device.</p> <h2>CONFIGURATION</h2>
<p>This <b>slapd.conf</b> option applies to the NULL backend database. That is, it must follow a &quot;database null&quot; line and come before any subsequent &quot;database&quot; lines. Other database options are described in the <b><a href="/docs/linux/man/5-slapd-conf/">slapd.conf</a></b>(5) manual page.</p>
<dl> 
<dt><b>bind &lt;on/off&gt;</b></dt> 
<dd>Allow binds as any DN in this backend's suffix, with any password. The default is &quot;off&quot;.</dd> 
<dt><b>dosearch &lt;on/off&gt;</b></dt> 
<dd>If enabled, a single entry will be returned on all search requests. The entry's DN will be the same as the database suffix. The default is &quot;off&quot;.</dd>
</dl> <h2>EXAMPLE</h2>
<p>Here is a possible slapd.conf extract using the Null backend:</p>
 <pre>database null
suffix   &quot;cn=Nothing&quot;
bind     on</pre> <h2>ACCESS CONTROL</h2>
<p>The <b>null</b> backend does not honor any of the access control semantics described in <b><a href="/docs/linux/man/5-slapd-access/">slapd.access</a></b>(5).</p> <h2>FILES</h2>
<dl> 
<dt>/etc/ldap/slapd.conf</dt> 
<dd>default slapd configuration file</dd>
</dl> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/5-slapd-conf/">slapd.conf</a></b>(5), <b><a href="/docs/linux/man/8-slapd/">slapd</a></b>(8), <b><a href="/docs/linux/man/8-slapadd/">slapadd</a></b>(8), <b><a href="/docs/linux/man/8-slapcat/">slapcat</a></b>(8).</p>
