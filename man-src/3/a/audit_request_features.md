---
title: "audit_request_features(3)"
name: "audit_request_features"
section: "3"
letter: "a"
url: "/docs/linux/man/3-audit_request_features/"
description: "audit_request_features – request audit feature bitmap"
---

<p>audit_request_features – request audit feature bitmap</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;libaudit.h&gt;
int audit_request_features(int fd);</code></pre><h2>DESCRIPTION</h2>
<p><b>audit_request_features</b>() requests that the kernel send a structure describing supported audit features on <i>fd</i> which must be an open audit netlink socket.</p> <h2>RETURN VALUE</h2>
<p>The return value is &lt;= 0 on error, otherwise it is the netlink sequence id number. This function can have any error that <b><a href="/docs/linux/man/2-sendto/">sendto</a></b>(2) would encounter.</p> <h2>SEE ALSO</h2>
<p><b>audit_get_features</b>(3), <b><a href="/docs/linux/man/3-audit_open/">audit_open</a></b>(3), <b><a href="/docs/linux/man/8-auditd/">auditd</a></b>(8).</p> <h2>AUTHOR</h2>
<p>Steve Grubb</p>
