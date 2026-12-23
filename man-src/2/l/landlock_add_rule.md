---
title: "landlock_add_rule(2)"
name: "landlock_add_rule"
section: "2"
letter: "l"
url: "/docs/linux/man/2-landlock_add_rule/"
description: "landlock_add_rule – add a new Landlock rule to a ruleset"
---

<p>landlock_add_rule – add a new Landlock rule to a ruleset</p> <h2>LIBRARY</h2>
<p>Standard C library (<i>libc</i>, <i>-lc</i>)</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;linux/landlock.h&gt;  /* Definition of LANDLOCK_* constants */
#include &lt;sys/syscall.h&gt;     /* Definition of SYS_* constants */
int syscall(SYS_landlock_add_rule, int ruleset_fd,
            enum landlock_rule_type rule_type,
            const void *rule_attr, uint32_t flags);</code></pre><h2>DESCRIPTION</h2>
<p>A Landlock rule describes an action on an object which the process intends to perform. A set of rules is aggregated in a ruleset, which can then restrict the thread enforcing it, and its future children.</p>
<p>The <b>landlock_add_rule</b>() system call adds a new Landlock rule to an existing ruleset. See <b>landlock</b>(7) for a global overview.</p>
<p><i>ruleset_fd</i> is a Landlock ruleset file descriptor obtained with <b><a href="/docs/linux/man/2-landlock_create_ruleset/">landlock_create_ruleset</a></b>(2).</p>
<p><i>rule_type</i> identifies the structure type pointed to by <i>rule_attr</i>. Currently, Linux supports the following <i>rule_type</i> values:</p>
<dl> 
<dt><b>LANDLOCK_RULE_PATH_BENEATH</b></dt> 
<dd>For these rules, the object is a file hierarchy, and the related filesystem actions are defined with <i>filesystem access rights</i>.</dd>
<dd>In this case, <i>rule_attr</i> points to the following structure:</dd> 
 
<dd><pre>struct landlock_path_beneath_attr {
    __u64 allowed_access;
    __s32 parent_fd;
} __attribute__((packed));
    </pre> </dd> 
 
<dd><i>allowed_access</i> contains a bitmask of allowed filesystem actions, which can be applied on the given <i>parent_fd</i> (see <b>Filesystem actions</b> in <b>landlock</b>(7)).</dd> 
 
<dd><i>parent_fd</i> is an opened file descriptor, preferably with the <i>O_PATH</i> flag, which identifies the parent directory of the file hierarchy or just a file.</dd></dl>
<dl> 
<dt><b>LANDLOCK_RULE_NET_PORT</b> (since Landlock ABI version 4)</dt> 
<dd>For these rules, the object is a TCP port, and the related actions are defined with <i>network access rights</i>.</dd>
<dd>In this case, <i>rule_attr</i> points to the following structure:</dd> 
 
<dd><pre>struct landlock_net_port_attr {
    __u64 allowed_access;
    __u64 port;
};
    </pre> </dd> 
 
<dd><i>allowed_access</i> contains a bitmask of allowed network actions, which can be applied on the given port.</dd> 
 
<dd><i>port</i> is the network port in host endianness.</dd> 
 
<dd>It should be noted that port 0 passed to <b><a href="/docs/linux/man/2-bind/">bind</a></b>(2) will bind to an available port from the ephemeral port range. This can be configured in the <i>/proc/sys/net/ipv4/ip_local_port_range</i> sysctl (also used for IPv6).</dd> 
 
<dd>A Landlock rule with port 0 and the <b>LANDLOCK_ACCESS_NET_BIND_TCP</b> right means that requesting to bind on port 0 is allowed and it will automatically translate to binding on the related port range.</dd></dl>
<p><i>flags</i> must be 0.</p> <h2>RETURN VALUE</h2>
<p>On success, <b>landlock_add_rule</b>() returns 0. On error, -1 is returned and <i>errno</i> is set to indicate the error.</p> <h2>ERRORS</h2>
<p><b>landlock_add_rule</b>() can fail for the following reasons:</p>
<dl> 
<dt><b>EAFNOSUPPORT</b></dt> 
<dd><i>rule_type</i> is <b>LANDLOCK_RULE_NET_PORT</b>, but TCP is not supported by the running kernel.</dd> 
<dt><b>EBADF</b></dt> 
<dd><i>ruleset_fd</i> is not a file descriptor for the current thread, or a member of <i>rule_attr</i> is not a file descriptor as expected.</dd> 
<dt><b>EBADFD</b></dt> 
<dd><i>ruleset_fd</i> is not a ruleset file descriptor, or a member of <i>rule_attr</i> is not the expected file descriptor type.</dd> 
<dt><b>EFAULT</b></dt> 
<dd><i>rule_attr</i> was not a valid address.</dd> 
<dt><b>EINVAL</b></dt> 
<dd><i>flags</i> is not 0.</dd> 
<dt><b>EINVAL</b></dt> 
<dd>The rule accesses are inconsistent (i.e., <i>rule_attr-&gt;allowed_access</i> is not a subset of the ruleset handled accesses).</dd> 
<dt><b>EINVAL</b></dt> 
<dd>In <i>struct landlock_path_beneath_attr</i>, the rule accesses are not applicable to the file (i.e., some access rights in <i>rule_attr-&gt;allowed_access</i> are only applicable to directories, but <i>rule_attr-&gt;parent_fd</i> does not refer to a directory).</dd> 
<dt><b>EINVAL</b></dt> 
<dd>In <i>struct landlock_net_port_attr</i>, the port number is greater than 65535.</dd> 
<dt><b>ENOMSG</b></dt> 
<dd>Empty accesses (i.e., <i>rule_attr-&gt;allowed_access</i> is 0).</dd> 
<dt><b>EOPNOTSUPP</b></dt> 
<dd>Landlock is supported by the kernel but disabled at boot time.</dd> 
<dt><b>EPERM</b></dt> 
<dd><i>ruleset_fd</i> has no write access to the underlying ruleset.</dd>
</dl> <h2>STANDARDS</h2>
<p>Linux.</p> <h2>HISTORY</h2>
<p>Linux 5.13.</p> <h2>EXAMPLES</h2>
<p>See <b>landlock</b>(7).</p> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/2-landlock_create_ruleset/">landlock_create_ruleset</a></b>(2), <b><a href="/docs/linux/man/2-landlock_restrict_self/">landlock_restrict_self</a></b>(2), <b>landlock</b>(7)</p>
