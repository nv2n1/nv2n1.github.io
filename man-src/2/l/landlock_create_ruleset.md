---
title: "landlock_create_ruleset(2)"
name: "landlock_create_ruleset"
section: "2"
letter: "l"
url: "/docs/linux/man/2-landlock_create_ruleset/"
description: "landlock_create_ruleset – create a new Landlock ruleset"
---

<p>landlock_create_ruleset – create a new Landlock ruleset</p> <h2>LIBRARY</h2>
<p>Standard C library (<i>libc</i>, <i>-lc</i>)</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;linux/landlock.h&gt;  /* Definition of LANDLOCK_* constants */
#include &lt;sys/syscall.h&gt;     /* Definition of SYS_* constants */
#include &lt;unistd.h&gt;
int syscall(SYS_landlock_create_ruleset,
            const struct landlock_ruleset_attr *attr,
            size_t size , uint32_t flags);</code></pre><h2>DESCRIPTION</h2>
<p>A Landlock ruleset identifies a set of rules (i.e., actions on objects). This <b>landlock_create_ruleset</b>() system call creates a new file descriptor which identifies a ruleset. This file descriptor can then be used by <b><a href="/docs/linux/man/2-landlock_add_rule/">landlock_add_rule</a></b>(2) and <b><a href="/docs/linux/man/2-landlock_restrict_self/">landlock_restrict_self</a></b>(2). See <b>landlock</b>(7) for a global overview.</p>
<p><i>attr</i> specifies the properties of the new ruleset. It points to the following structure:</p>
<div><pre>struct landlock_ruleset_attr {
    __u64 handled_access_fs;
    __u64 handled_access_net;
    __u64 scoped;
};
    </pre>  
 
<i>handled_access_fs</i> is a bitmask of handled filesystem actions (see <b>Filesystem actions</b> in <b>landlock</b>(7)). 
 
<i>handled_access_net</i> is a bitmask of handled network actions (see <b>Network actions</b> in <b>landlock</b>(7)). 
 
<i>scoped</i> is a bitmask of scope flags (see <b>Scope flags</b> in <b>landlock</b>(7)). 
 
This structure defines a set of <i>handled access rights</i>, a set of actions on different object types, which should be denied by default when the ruleset is enacted. Vice versa, access rights that are not specifically listed here are not going to be denied by this ruleset when it is enacted. 
 
For historical reasons, the <b>LANDLOCK_ACCESS_FS_REFER</b> right is always denied by default, even when its bit is not set in <i>handled_access_fs</i>. In order to add new rules with this access right, the bit must still be set explicitly (see <b>Filesystem actions</b> in <b>landlock</b>(7)). 
 
The explicit listing of <i>handled access rights</i> is required for backwards compatibility reasons. In most use cases, processes that use Landlock will <i>handle</i> a wide range or all access rights that they know about at build time (and that they have tested with a kernel that supported them all). 
 
This structure can grow in future Landlock versions.</div>
<p><i>size</i> must be specified as <i>sizeof(struct landlock_ruleset_attr)</i> for compatibility reasons.</p>
<p><i>flags</i> must be 0 if <i>attr</i> is used. Otherwise, <i>flags</i> can be set to:</p>
<dl> 
<dt><b>LANDLOCK_CREATE_RULESET_VERSION</b></dt> 
<dd>Return the highest supported Landlock ABI version (starting at 1). This version can be used for a best-effort security approach, which is encouraged when user space is not pinned to a specific kernel version.</dd>
<dd>Unless noted otherwise, all features documented in these manual pages are available with the version 1.</dd></dl>
<dl> 
<dt><b>LANDLOCK_CREATE_RULESET_ERRATA</b></dt> 
<dd>Return a bitmask of fixed issues for the current Landlock ABI version. If bit N is set (i.e., <i>errata &amp; (1 &lt;&lt; (N - 1))</i>), then erratum N has been fixed in the running kernel.</dd>
<dd>In addition to ABI versions, Landlock's errata mechanism tracks fixes for issues that may affect backwards compatibility or require userspace awareness.</dd> 
 
<dd>Only check errata if your application specifically relies on behavior that changed due to the fix.</dd> 
 
<dd>The full list of Landlock errata is available at <a href="https://docs.kernel.org/userspace-api/landlock.html#landlock-errata">https://docs.kernel.org/userspace-api/landlock.html#landlock-errata</a>.</dd> 
 
<dd>This flag is available on all Linux versions where Landlock errata were fixed. This specifically includes all newest bugfix releases of stable kernels where Landlock is supported.</dd></dl>
<p>If <b>LANDLOCK_CREATE_RULESET_VERSION</b> or <b>LANDLOCK_CREATE_RULESET_ERRATA</b> is set, then <i>attr</i> must be NULL and <i>size</i> must be 0.</p> <h2>RETURN VALUE</h2>
<p>On success, <b>landlock_create_ruleset</b>() returns a new Landlock ruleset file descriptor, a Landlock ABI version, or a Landlock errata bitmask, according to <i>flags</i>.</p>
<p>On error, -1 is returned and <i>errno</i> is set to indicate the error.</p> <h2>ERRORS</h2>
<p><b>landlock_create_ruleset</b>() can fail for the following reasons:</p>
<dl> 
<dt><b>E2BIG</b></dt> 
<dd><i>size</i> is too big.</dd> 
<dt><b>EFAULT</b></dt> 
<dd><i>attr</i> was not a valid address.</dd> 
<dt><b>EINVAL</b></dt> 
<dd>Unknown <i>flags</i>, or unknown access, or unknown scope, or too small <i>size</i>.</dd> 
<dt><b>EINVAL</b></dt> 
<dd>Non-NULL <i>attr</i> or non-zero <i>size</i> in combination with <b>LANDLOCK_CREATE_RULESET_VERSION</b> or <b>LANDLOCK_CREATE_RULESET_ERRATA</b>.</dd> 
<dt><b>ENOMSG</b></dt> 
<dd>Empty accesses (i.e., <i>attr</i> did not specify any access rights to restrict).</dd> 
<dt><b>EOPNOTSUPP</b></dt> 
<dd>Landlock is supported by the kernel but disabled at boot time.</dd>
</dl> <h2>STANDARDS</h2>
<p>Linux.</p> <h2>HISTORY</h2>
<p>Linux 5.13.</p> <h2>EXAMPLES</h2>
<p>See <b>landlock</b>(7).</p> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/2-landlock_add_rule/">landlock_add_rule</a></b>(2), <b><a href="/docs/linux/man/2-landlock_restrict_self/">landlock_restrict_self</a></b>(2), <b>landlock</b>(7)</p>
