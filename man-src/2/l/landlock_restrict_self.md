---
title: "landlock_restrict_self(2)"
name: "landlock_restrict_self"
section: "2"
letter: "l"
url: "/docs/linux/man/2-landlock_restrict_self/"
description: "landlock_restrict_self – enforce a Landlock ruleset"
---

<p>landlock_restrict_self – enforce a Landlock ruleset</p> <h2>LIBRARY</h2>
<p>Standard C library (<i>libc</i>, <i>-lc</i>)</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;linux/landlock.h&gt;  /* Definition of LANDLOCK_* constants */
#include &lt;sys/syscall.h&gt;     /* Definition of SYS_* constants */
int syscall(SYS_landlock_restrict_self, int ruleset_fd,
            uint32_t flags);</code></pre><h2>DESCRIPTION</h2>
<p>Once a Landlock ruleset is populated with the desired rules, the <b>landlock_restrict_self</b>() system call enforces this ruleset on the calling thread. See <b>landlock</b>(7) for a global overview.</p>
<p>A thread can be restricted with multiple rulesets that are then composed together to form the thread's Landlock domain. This can be seen as a stack of rulesets but it is implemented in a more efficient way. A domain can only be updated in such a way that the constraints of each past and future composed rulesets will restrict the thread and its future children for their entire life. It is then possible to gradually enforce tailored access control policies with multiple independent rulesets coming from different sources (e.g., init system configuration, user session policy, built-in application policy). However, most applications should only need one call to <b>landlock_restrict_self</b>() and they should avoid arbitrary numbers of such calls because of the composed rulesets limit. Instead, developers are encouraged to build a single tailored ruleset with multiple calls to <b><a href="/docs/linux/man/2-landlock_add_rule/">landlock_add_rule</a></b>(2).</p>
<p>In order to enforce a ruleset, either the caller must have the <b>CAP_SYS_ADMIN</b> capability in its user namespace, or the thread must already have the <i>no_new_privs</i> bit set. As for <b><a href="/docs/linux/man/2-seccomp/">seccomp</a></b>(2), this avoids scenarios where unprivileged processes can affect the behavior of privileged children (e.g., because of set-user-ID binaries). If that bit was not already set by an ancestor of this thread, the thread must make the following call:</p>
<div><pre>prctl(PR_SET_NO_NEW_PRIVS, 1, 0, 0, 0);
    </pre></div>
<p><i>ruleset_fd</i> is a Landlock ruleset file descriptor obtained with <b><a href="/docs/linux/man/2-landlock_create_ruleset/">landlock_create_ruleset</a></b>(2) and fully populated with a set of calls to <b><a href="/docs/linux/man/2-landlock_add_rule/">landlock_add_rule</a></b>(2).</p>
<p>By default, denied accesses originating from programs that sandbox themselves are logged via the audit subsystem. Such events typically indicate unexpected behavior, such as bugs or exploitation attempts. However, to avoid excessive logging, access requests denied by a domain not created by the originating program are not logged by default. The rationale is that programs should know their own behavior, but not necessarily the behavior of other programs. This default configuration is suitable for most programs that sandbox themselves. For specific use cases, the following flags allow programs to modify this default logging behavior.</p>
<p>The <b>LANDLOCK_RESTRICT_SELF_LOG_SAME_EXEC_OFF</b> and <b>LANDLOCK_RESTRICT_SELF_LOG_NEW_EXEC_ON</b> flags apply to the newly created Landlock domain.</p>
<dl> 
<dt><b>LANDLOCK_RESTRICT_SELF_LOG_SAME_EXEC_OFF</b> (since Landlock ABI version 7)</dt> 
<dd>Disables logging of denied accesses originating from the thread creating the Landlock domain, as well as its children, as long as they continue running the same executable code (i.e., without an intervening <b><a href="/docs/linux/man/2-execve/">execve</a></b>(2) call). This is intended for programs that execute unknown code without invoking <b><a href="/docs/linux/man/2-execve/">execve</a></b>(2), such as script interpreters. Programs that only sandbox themselves should not set this flag, so users can be notified of unauthorized access attempts via system logs.</dd> 
<dt><b>LANDLOCK_RESTRICT_SELF_LOG_NEW_EXEC_ON</b> (since Landlock ABI version 7)</dt> 
<dd>Enables logging of denied accesses after an <b><a href="/docs/linux/man/2-execve/">execve</a></b>(2) call, providing visibility into unauthorized access attempts by newly executed programs within the created Landlock domain. This flag is recommended only when all potential executables in the domain are expected to comply with the access restrictions, as excessive audit log entries could make it more difficult to identify critical events.</dd> 
<dt><b>LANDLOCK_RESTRICT_SELF_LOG_SUBDOMAINS_OFF</b> (since Landlock ABI version 7)</dt> 
<dd>Disables logging of denied accesses originating from nested Landlock domains created by the caller or its descendants. This flag should be set according to runtime configuration, not hardcoded, to avoid suppressing important security events. It is useful for container runtimes or sandboxing tools that may launch programs which themselves create Landlock domains and could otherwise generate excessive logs. Unlike <b>LANDLOCK_RESTRICT_SELF_LOG_SAME_EXEC_OFF</b>, this flag only affects future nested domains, not the one being created. It can also be used with a <i>ruleset_fd</i> value of -1 to mute subdomain logs without creating a domain.</dd>
</dl>
<p>The following flag supports policy enforcement in multithreaded processes:</p>
<dl> 
<dt><b>LANDLOCK_RESTRICT_SELF_TSYNC</b> (since Landlock ABI version 8)</dt> 
<dd>Applies the new Landlock configuration atomically to all threads of the current process, including the Landlock domain and logging configuration. This overrides the Landlock configuration of sibling threads, irrespective of previously established Landlock domains and logging configurations on those threads.</dd>
<dd>If the calling thread is running with <i>no_new_privs</i>, this operation enables <i>no_new_privs</i> on the sibling threads as well.</dd></dl> <h2>RETURN VALUE</h2>
<p>On success, <b>landlock_restrict_self</b>() returns 0. On error, -1 is returned and <i>errno</i> is set to indicate the error.</p> <h2>ERRORS</h2>
<p><b>landlock_restrict_self</b>() can fail for the following reasons:</p>
<dl> 
<dt><b>E2BIG</b></dt> 
<dd>The maximum number of composed rulesets is reached for the calling thread. This limit is currently 64.</dd> 
<dt><b>EBADF</b></dt> 
<dd><i>ruleset_fd</i> is not a file descriptor for the current thread.</dd> 
<dt><b>EBADFD</b></dt> 
<dd><i>ruleset_fd</i> is not a ruleset file descriptor.</dd> 
<dt><b>EINVAL</b></dt> 
<dd>Invalid value in <i>flags</i>.</dd> 
<dt><b>EOPNOTSUPP</b></dt> 
<dd>Landlock is supported by the kernel but disabled at boot time.</dd> 
<dt><b>EPERM</b></dt> 
<dd><i>ruleset_fd</i> has no read access to the underlying ruleset, or the calling thread is not running with <i>no_new_privs</i>, or it doesn't have the <b>CAP_SYS_ADMIN</b> in its user namespace.</dd>
</dl> <h2>STANDARDS</h2>
<p>Linux.</p> <h2>HISTORY</h2>
<p>Linux 5.13.</p> <h2>EXAMPLES</h2>
<p>See <b>landlock</b>(7).</p> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/2-landlock_create_ruleset/">landlock_create_ruleset</a></b>(2), <b><a href="/docs/linux/man/2-landlock_add_rule/">landlock_add_rule</a></b>(2), <b>landlock</b>(7)</p>
