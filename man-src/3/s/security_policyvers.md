---
title: "security_policyvers(3)"
name: "security_policyvers"
section: "3"
letter: "s"
url: "/docs/linux/man/3-security_policyvers/"
description: "security_policyvers – get the version of the SELinux policy"
---

<p>security_policyvers – get the version of the SELinux policy</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;selinux/selinux.h&gt;
int security_policyvers(void);</code></pre><h2>DESCRIPTION</h2>
<p><b>security_policyvers</b>() returns the version of the policy (a positive integer) on success, or -1 on error.</p> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/8-selinux/">selinux</a></b>(8)</p>
