---
title: "selinux_set_policy_root(3)"
name: "selinux_set_policy_root"
section: "3"
letter: "s"
url: "/docs/linux/man/3-selinux_set_policy_root/"
description: "selinux_policy_root – return the path of the SELinux policy files for this machine selinux_set_policy_root – Set an alternate SELinux root path for the SELinux policy files for this machine."
---

<p>selinux_policy_root – return the path of the SELinux policy files for this machine selinux_set_policy_root - Set an alternate SELinux root path for the SELinux policy files for this machine.</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;selinux/selinux.h&gt;
const char *selinux_policy_root(void);
int selinux_set_policy_root(const char *policypath);</code></pre><h2>DESCRIPTION</h2>
<p><b>selinux_policy_root</b>() reads the contents of the <i>/etc/selinux/config</i> file to determine which policy files should be used for this machine. <b>selinux_set_policy_root</b>() sets up all policy paths based on the alternate root</p>
<p><i>/etc/selinux/config</i> file to determine which policy files should be used for this machine.</p> <h2>RETURN VALUE</h2>
<p>On success, selinux_policy_root returns a directory path containing the SELinux policy files. On failure, selinux_policy_root returns NULL.</p>
<p>On success, selinux_set_policy_root returns 0 on success -1 on failure.</p>
 <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/8-selinux/">selinux</a></b>(8)</p>
