---
title: "audit_set_loginuid_immutable(3)"
name: "audit_set_loginuid_immutable"
section: "3"
letter: "a"
url: "/docs/linux/man/3-audit_set_loginuid_immutable/"
description: "audit_set_loginuid_immutable – make loginuid value immutable"
---

<p>audit_set_loginuid_immutable – make loginuid value immutable</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;libaudit.h&gt;</code></pre><p>int audit_set_loginuid_immutable(int fd);"</p><h2>DESCRIPTION</h2>
<p><b>audit_set_loginuid_immutable</b>() locks the loginuid so that it can no longer be changed. The descriptor <i>fd</i> must be an open audit netlink socket. This call is equivalent to using <b>audit_set_feature</b>() to enable and lock the <b>AUDIT_FEATURE_LOGINUID_IMMUTABLE</b> bit.</p> <h2>RETURN VALUE</h2>
<p>The return value is &lt;= 0 on error, otherwise it is the netlink sequence id number.</p> <h2>SEE ALSO</h2>
<p><b>audit_set_feature</b>(3), <b><a href="/docs/linux/man/3-audit_open/">audit_open</a></b>(3).</p> <h2>AUTHOR</h2>
<p>Steve Grubb</p>
