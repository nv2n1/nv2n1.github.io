---
title: "landlock(7)"
name: "landlock"
section: "7"
letter: "l"
url: "/docs/linux/man/7-landlock/"
description: "landlock – unprivileged access-control"
---

<p>Landlock – unprivileged access-control</p> <h2>DESCRIPTION</h2>
<p>Landlock is an access-control system that enables any processes to securely restrict themselves and their future children. Because Landlock is a stackable Linux Security Module (LSM), it makes it possible to create safe security sandboxes as new security layers in addition to the existing system-wide access-controls. This kind of sandbox is expected to help mitigate the security impact of bugs, and unexpected or malicious behaviors in applications.</p>
<p>A Landlock security policy is a set of access rights (e.g., open a file in read-only, make a directory, etc.) tied to a file hierarchy. Such policy can be configured and enforced by processes for themselves using three system calls:</p>
<dl> 
<dt>•</dt> 
<dd><b><a href="/docs/linux/man/2-landlock_create_ruleset/">landlock_create_ruleset</a></b>(2) creates a new ruleset;</dd> 
<dt>•</dt> 
<dd><b><a href="/docs/linux/man/2-landlock_add_rule/">landlock_add_rule</a></b>(2) adds a new rule to a ruleset;</dd> 
<dt>•</dt> 
<dd><b><a href="/docs/linux/man/2-landlock_restrict_self/">landlock_restrict_self</a></b>(2) enforces a ruleset on the calling thread.</dd>
</dl>
<p>To be able to use these system calls, the running kernel must support Landlock and it must be enabled at boot time.</p> <h3>Landlock rules</h3>
<p>A Landlock rule describes an action on an object which the process intends to perform. A set of rules is aggregated in a ruleset, which can then restrict the thread enforcing it, and its future children.</p>
<p>The two existing types of rules are:</p>
<dl> 
<dt><b>Filesystem rules</b></dt> 
<dd>For these rules, the object is a file hierarchy, and the related filesystem actions are defined with <i>filesystem access rights</i>.</dd> 
<dt><b>Network rules</b> (since ABI v4)</dt> 
<dd>For these rules, the object is a TCP port, and the related actions are defined with <i>network access rights</i>.</dd>
</dl> <h3>Filesystem actions</h3>
<p>These flags enable to restrict a sandboxed process to a set of actions on files and directories. Files or directories opened before the sandboxing are not subject to these restrictions. See <b><a href="/docs/linux/man/2-landlock_add_rule/">landlock_add_rule</a></b>(2) and <b><a href="/docs/linux/man/2-landlock_create_ruleset/">landlock_create_ruleset</a></b>(2) for more context.</p>
<p>The following access rights apply only to files:</p>
<dl> 
<dt><b>LANDLOCK_ACCESS_FS_EXECUTE</b></dt> 
<dd>Execute a file.</dd> 
<dt><b>LANDLOCK_ACCESS_FS_WRITE_FILE</b></dt> 
<dd>Open a file with write access.</dd>
<dd>When opening files for writing, you will often additionally need the <b>LANDLOCK_ACCESS_FS_TRUNCATE</b> right. In many cases, these system calls truncate existing files when overwriting them (e.g., <b><a href="/docs/linux/man/2-creat/">creat</a></b>(2)).</dd></dl>
<dl> 
<dt><b>LANDLOCK_ACCESS_FS_READ_FILE</b></dt> 
<dd>Open a file with read access.</dd> 
<dt><b>LANDLOCK_ACCESS_FS_TRUNCATE</b> (since Landlock ABI version 3)</dt> 
<dd>Truncate a file with <b><a href="/docs/linux/man/2-truncate/">truncate</a></b>(2), <b><a href="/docs/linux/man/2-ftruncate/">ftruncate</a></b>(2), <b><a href="/docs/linux/man/2-creat/">creat</a></b>(2), or <b><a href="/docs/linux/man/2-open/">open</a></b>(2) with <b>O_TRUNC</b>.</dd> 
<dt><b>LANDLOCK_ACCESS_FS_IOCTL_DEV</b> (since Landlock ABI version 5)</dt> 
<dd>Invoke <b><a href="/docs/linux/man/2-ioctl/">ioctl</a></b>(2) commands on an opened character or block device.</dd>
<dd>This access right applies to all <b><a href="/docs/linux/man/2-ioctl/">ioctl</a></b>(2) commands implemented by device drivers. However, the following common IOCTL commands continue to be invokable independent of the <b>LANDLOCK_ACCESS_FS_IOCTL_DEV</b> right:</dd></dl> <dl> 
<dt>•</dt> 
<dd>IOCTL commands targeting file descriptors (<b>FIOCLEX</b>, <b>FIONCLEX</b>),</dd> 
<dt>•</dt> 
<dd>IOCTL commands targeting file descriptions (<b>FIONBIO</b>, <b>FIOASYNC</b>),</dd> 
<dt>•</dt> 
<dd>IOCTL commands targeting file systems (<b>FIFREEZE</b>, <b>FITHAW</b>, <b>FIGETBSZ</b>, <b>FS_IOC_GETFSUUID</b>, <b>FS_IOC_GETFSSYSFSPATH</b>)</dd> 
<dt>•</dt> 
<dd>Some IOCTL commands which do not make sense when used with devices, but whose implementations are safe and return the right error codes (<b>FS_IOC_FIEMAP</b>, <b>FICLONE</b>, <b>FICLONERANGE</b>, <b>FIDEDUPERANGE</b>)</dd>
</dl> <dl> 
<dt><b>LANDLOCK_ACCESS_FS_RESOLVE_UNIX</b> (since Landlock ABI version 9)</dt> 
<dd>Look up pathname UNIX domain sockets (<b><a href="/docs/linux/man/7-unix/">unix</a></b>(7)). On UNIX domain sockets, this restricts both calls to <b><a href="/docs/linux/man/2-connect/">connect</a></b>(2) and <b><a href="/docs/linux/man/2-sendmsg/">sendmsg</a></b>(2) with an explicit recipient address.</dd>
<dd>This access right applies only to connections to UNIX server sockets which were created outside the newly created Landlock domain (e.g., from within a parent domain or from an unrestricted process). Newly created UNIX servers within the same Landlock domain continue to be accessible. In this regard, <b>LANDLOCK_ACCESS_FS_RESOLVE_UNIX</b> has the same semantics as the <b>LANDLOCK_SCOPE_</b><i>*</i> flags.</dd> 
 
<dd>If a resolution attempt is denied, the operation returns an <b>EACCES</b> error, in line with other filesystem access rights (but different to denials for abstract UNIX domain sockets).</dd></dl>
<p>Whether an opened file can be truncated with <b><a href="/docs/linux/man/2-ftruncate/">ftruncate</a></b>(2) or used with <b><a href="/docs/linux/man/2-ioctl/">ioctl</a></b>(2) is determined during <b><a href="/docs/linux/man/2-open/">open</a></b>(2), in the same way as read and write permissions are checked during <b><a href="/docs/linux/man/2-open/">open</a></b>(2) using <b>LANDLOCK_ACCESS_FS_READ_FILE</b> and <b>LANDLOCK_ACCESS_FS_WRITE_FILE</b>.</p>
<p>A directory can receive access rights related to files or directories. The following access right is applied to the directory itself, and the directories beneath it:</p>
<dl> 
<dt><b>LANDLOCK_ACCESS_FS_READ_DIR</b></dt> 
<dd>Open a directory or list its content.</dd>
</dl>
<p>However, the following access rights only apply to the content of a directory, not the directory itself:</p>
<dl> 
<dt><b>LANDLOCK_ACCESS_FS_REMOVE_DIR</b></dt> 
<dd>Remove an empty directory or rename one.</dd> 
<dt><b>LANDLOCK_ACCESS_FS_REMOVE_FILE</b></dt> 
<dd>Unlink (or rename) a file.</dd> 
<dt><b>LANDLOCK_ACCESS_FS_MAKE_CHAR</b></dt> 
<dd>Create (or rename or link) a character device.</dd> 
<dt><b>LANDLOCK_ACCESS_FS_MAKE_DIR</b></dt> 
<dd>Create (or rename) a directory.</dd> 
<dt><b>LANDLOCK_ACCESS_FS_MAKE_REG</b></dt> 
<dd>Create (or rename or link) a regular file.</dd> 
<dt><b>LANDLOCK_ACCESS_FS_MAKE_SOCK</b></dt> 
<dd>Create (or rename or link) a UNIX domain socket.</dd> 
<dt><b>LANDLOCK_ACCESS_FS_MAKE_FIFO</b></dt> 
<dd>Create (or rename or link) a named pipe.</dd> 
<dt><b>LANDLOCK_ACCESS_FS_MAKE_BLOCK</b></dt> 
<dd>Create (or rename or link) a block device.</dd> 
<dt><b>LANDLOCK_ACCESS_FS_MAKE_SYM</b></dt> 
<dd>Create (or rename or link) a symbolic link.</dd> 
<dt><b>LANDLOCK_ACCESS_FS_REFER</b> (since Landlock ABI version 2)</dt> 
<dd>Link or rename a file from or to a different directory (i.e., reparent a file hierarchy).</dd>
<dd>This is the only access right which is denied by default by any ruleset, even if the right is not specified as handled at ruleset creation time. The only way to make a ruleset grant this right is to explicitly allow it for a specific directory by adding a matching rule to the ruleset.</dd> 
 
<dd>In particular, when using Landlock ABI version 1, Landlock will always deny attempts to reparent files between different directories.</dd> 
 
<dd>In addition to the source and destination directories having the <b>LANDLOCK_ACCESS_FS_REFER</b> access right, the attempted link or rename operation must meet the following constraints:</dd></dl> <dl> 
<dt>•</dt> 
<dd>The reparented file may not gain more access rights in the destination directory than it previously had in the source directory. If this is attempted, the operation results in an <b>EXDEV</b> error.</dd> 
<dt>•</dt> 
<dd>When linking or renaming, the <b>LANDLOCK_ACCESS_FS_MAKE_</b><i>*</i> right for the respective file type must be granted for the destination directory. Otherwise, the operation results in an <b>EACCES</b> error.</dd> 
<dt>•</dt> 
<dd>When renaming, the <b>LANDLOCK_ACCESS_FS_REMOVE_</b><i>*</i> right for the respective file type must be granted for the source directory. Otherwise, the operation results in an <b>EACCES</b> error.</dd>
<dd>If multiple requirements are not met, the <b>EACCES</b> error code takes precedence over <b>EXDEV</b>.</dd></dl> <h3>Network flags</h3>
<p>These flags enable to restrict a sandboxed process to a set of network actions.</p>
<p>The following access rights apply to TCP port numbers:</p>
<dl> 
<dt><b>LANDLOCK_ACCESS_NET_BIND_TCP</b> (since Landlock ABI version 4)</dt> 
<dd>Bind a TCP socket to a local port.</dd> 
<dt><b>LANDLOCK_ACCESS_NET_CONNECT_TCP</b> (since Landlock ABI version 4)</dt> 
<dd>Connect an active TCP socket to a remote port.</dd>
</dl> <h3>Scope flags</h3>
<p>These flags enable isolating a sandboxed process from a set of IPC actions. Setting a flag for a ruleset will isolate the Landlock domain to forbid connections to resources outside the domain.</p>
<p>The following scopes exist:</p>
<dl> 
<dt><b>LANDLOCK_SCOPE_ABSTRACT_UNIX_SOCKET</b> (since Landlock ABI version 6)</dt> 
<dd>Restrict a sandboxed process from connecting to an abstract UNIX socket created by a process outside the related Landlock domain (e.g., a parent domain or a non-sandboxed process).</dd> 
<dt><b>LANDLOCK_SCOPE_SIGNAL</b> (since Landlock ABI version 6)</dt> 
<dd>Restrict a sandboxed process from sending a signal to another process outside the domain.</dd>
</dl> <h3>Layers of file path access rights</h3>
<p>Each time a thread enforces a ruleset on itself, it updates its Landlock domain with a new layer of policy. This complementary policy is stacked with any other rulesets potentially already restricting this thread. A sandboxed thread can then safely add more constraints to itself with a new enforced ruleset.</p>
<p>One policy layer grants access to a file path if at least one of its rules encountered on the path grants the access. A sandboxed thread can only access a file path if all its enforced policy layers grant the access as well as all the other system access controls (e.g., filesystem DAC, other LSM policies, etc.).</p> <h3>Bind mounts and OverlayFS</h3>
<p>Landlock enables restricting access to file hierarchies, which means that these access rights can be propagated with bind mounts (cf. <b><a href="/docs/linux/man/7-mount_namespaces/">mount_namespaces</a></b>(7)) but not with OverlayFS.</p>
<p>A bind mount mirrors a source file hierarchy to a destination. The destination hierarchy is then composed of the exact same files, on which Landlock rules can be tied, either via the source or the destination path. These rules restrict access when they are encountered on a path, which means that they can restrict access to multiple file hierarchies at the same time, whether these hierarchies are the result of bind mounts or not.</p>
<p>An OverlayFS mount point consists of upper and lower layers. These layers are combined in a merge directory, result of the mount point. This merge hierarchy may include files from the upper and lower layers, but modifications performed on the merge hierarchy only reflect on the upper layer. From a Landlock policy point of view, each of the OverlayFS layers and merge hierarchies is standalone and contains its own set of files and directories, which is different from a bind mount. A policy restricting an OverlayFS layer will not restrict the resulted merged hierarchy, and vice versa. Landlock users should then only think about file hierarchies they want to allow access to, regardless of the underlying filesystem.</p> <h3>Inheritance</h3>
<p>Every new thread resulting from a <b><a href="/docs/linux/man/2-clone/">clone</a></b>(2) inherits Landlock domain restrictions from its parent. This is similar to the <b><a href="/docs/linux/man/2-seccomp/">seccomp</a></b>(2) inheritance or any other LSM dealing with tasks' <b><a href="/docs/linux/man/7-credentials/">credentials</a></b>(7). For instance, one process's thread may apply Landlock rules to itself, but they will not be automatically applied to other sibling threads (unlike POSIX thread credential changes, cf. <b><a href="/docs/linux/man/7-nptl/">nptl</a></b>(7)).</p>
<p>When a thread sandboxes itself, we have the guarantee that the related security policy will stay enforced on all this thread's descendants. This allows creating standalone and modular security policies per application, which will automatically be composed between themselves according to their run-time parent policies.</p> <h3>Ptrace restrictions</h3>
<p>A sandboxed process has less privileges than a non-sandboxed process and must then be subject to additional restrictions when manipulating another process. To be allowed to use <b><a href="/docs/linux/man/2-ptrace/">ptrace</a></b>(2) and related syscalls on a target process, a sandboxed process should have a subset of the target process rules, which means the tracee must be in a sub-domain of the tracer.</p> <h3>IPC scoping</h3>
<p>Similar to the implicit <b>Ptrace restrictions</b>, we may want to further restrict interactions between sandboxes. Therefore, at ruleset creation time, each Landlock domain can restrict the scope for certain operations, so that these operations can only reach out to processes within the same Landlock domain or in a nested Landlock domain (the &quot;scope&quot;).</p>
<p>The operations which can be scoped are:</p>
<dl> 
<dt><b>LANDLOCK_SCOPE_SIGNAL</b></dt> 
<dd>This limits the sending of signals to target processes which run within the same or a nested Landlock domain.</dd> 
<dt><b>LANDLOCK_SCOPE_ABSTRACT_UNIX_SOCKET</b></dt> 
<dd>This limits the set of abstract <b><a href="/docs/linux/man/7-unix/">unix</a></b>(7) sockets to which we can <b><a href="/docs/linux/man/2-connect/">connect</a></b>(2) to socket addresses which were created by a process in the same or a nested Landlock domain.</dd>
<dd>A <b><a href="/docs/linux/man/2-sendto/">sendto</a></b>(2) on a non-connected datagram socket is treated as if it were doing an implicit <b><a href="/docs/linux/man/2-connect/">connect</a></b>(2) and will be blocked if the remote end does not stem from the same or a nested Landlock domain.</dd> 
 
<dd>A <b><a href="/docs/linux/man/2-sendto/">sendto</a></b>(2) on a socket which was previously connected will not be restricted. This works for both datagram and stream sockets.</dd></dl>
<p>IPC scoping does not support exceptions via <b><a href="/docs/linux/man/2-landlock_add_rule/">landlock_add_rule</a></b>(2). If an operation is scoped within a domain, no rules can be added to allow access to resources or processes outside of the scope.</p> <h3>Truncating files</h3>
<p>The operations covered by <b>LANDLOCK_ACCESS_FS_WRITE_FILE</b> and <b>LANDLOCK_ACCESS_FS_TRUNCATE</b> both change the contents of a file and sometimes overlap in non-intuitive ways. It is recommended to always specify both of these together.</p>
<p>A particularly surprising example is <b><a href="/docs/linux/man/2-creat/">creat</a></b>(2). The name suggests that this system call requires the rights to create and write files. However, it also requires the truncate right if an existing file under the same name is already present.</p>
<p>It should also be noted that truncating files does not require the <b>LANDLOCK_ACCESS_FS_WRITE_FILE</b> right. Apart from the <b><a href="/docs/linux/man/2-truncate/">truncate</a></b>(2) system call, this can also be done through <b><a href="/docs/linux/man/2-open/">open</a></b>(2) with the flags <i>O_RDONLY | O_TRUNC</i>.</p>
<p>When opening a file, the availability of the <b>LANDLOCK_ACCESS_FS_TRUNCATE</b> right is associated with the newly created file descriptor and will be used for subsequent truncation attempts using <b><a href="/docs/linux/man/2-ftruncate/">ftruncate</a></b>(2). The behavior is similar to opening a file for reading or writing, where permissions are checked during <b><a href="/docs/linux/man/2-open/">open</a></b>(2), but not during the subsequent <b><a href="/docs/linux/man/2-read/">read</a></b>(2) and <b><a href="/docs/linux/man/2-write/">write</a></b>(2) calls.</p>
<p>As a consequence, it is possible to have multiple open file descriptors for the same file, where one grants the right to truncate the file and the other does not. It is also possible to pass such file descriptors between processes, keeping their Landlock properties, even when these processes do not have an enforced Landlock ruleset.</p> <h2>VERSIONS</h2>
<p>Landlock was introduced in Linux 5.13.</p>
<p>To determine which Landlock features are available, users should query the Landlock ABI version:</p>
<table style="border-style: solid;"> <tr> <td style="vertical-align: top; text-align: right; border-right-style: solid;"><b>ABI</b></td> <td style="vertical-align: top; text-align: right; border-right-style: solid;"><b>Kernel</b><b> </b><b> </b></td> <td><b>Newly introduced constants</b></td> </tr> <tr> <td style="vertical-align: top; text-align: right; border-right-style: solid;"></td> <td style="vertical-align: top; text-align: right; border-right-style: solid;"></td> <td></td> </tr> <tr> <td rowspan="13" style="vertical-align: top; text-align: right; border-right-style: solid;">1</td> <td rowspan="13" style="vertical-align: top; text-align: right; border-right-style: solid;">5.13</td> <td><b>LANDLOCK_ACCESS_FS_EXECUTE</b></td> </tr> <tr> <td><b>LANDLOCK_ACCESS_FS_WRITE_FILE</b></td> </tr> <tr> <td><b>LANDLOCK_ACCESS_FS_READ_FILE</b></td> </tr> <tr> <td><b>LANDLOCK_ACCESS_FS_READ_DIR</b></td> </tr> <tr> <td><b>LANDLOCK_ACCESS_FS_REMOVE_DIR</b></td> </tr> <tr> <td><b>LANDLOCK_ACCESS_FS_REMOVE_FILE</b></td> </tr> <tr> <td><b>LANDLOCK_ACCESS_FS_MAKE_CHAR</b></td> </tr> <tr> <td><b>LANDLOCK_ACCESS_FS_MAKE_DIR</b></td> </tr> <tr> <td><b>LANDLOCK_ACCESS_FS_MAKE_REG</b></td> </tr> <tr> <td><b>LANDLOCK_ACCESS_FS_MAKE_SOCK</b></td> </tr> <tr> <td><b>LANDLOCK_ACCESS_FS_MAKE_FIFO</b></td> </tr> <tr> <td><b>LANDLOCK_ACCESS_FS_MAKE_BLOCK</b></td> </tr> <tr> <td><b>LANDLOCK_ACCESS_FS_MAKE_SYM</b></td> </tr> <tr> <td style="vertical-align: top; text-align: right; border-right-style: solid;"></td> <td style="vertical-align: top; text-align: right; border-right-style: solid;"></td> <td></td> </tr> <tr> <td style="vertical-align: top; text-align: right; border-right-style: solid;">2</td> <td style="vertical-align: top; text-align: right; border-right-style: solid;">5.19</td> <td><b>LANDLOCK_ACCESS_FS_REFER</b></td> </tr> <tr> <td style="vertical-align: top; text-align: right; border-right-style: solid;"></td> <td style="vertical-align: top; text-align: right; border-right-style: solid;"></td> <td></td> </tr> <tr> <td style="vertical-align: top; text-align: right; border-right-style: solid;">3</td> <td style="vertical-align: top; text-align: right; border-right-style: solid;">6.2</td> <td><b>LANDLOCK_ACCESS_FS_TRUNCATE</b></td> </tr> <tr> <td style="vertical-align: top; text-align: right; border-right-style: solid;"></td> <td style="vertical-align: top; text-align: right; border-right-style: solid;"></td> <td></td> </tr> <tr> <td rowspan="2" style="vertical-align: top; text-align: right; border-right-style: solid;">4</td> <td rowspan="2" style="vertical-align: top; text-align: right; border-right-style: solid;">6.7</td> <td><b>LANDLOCK_ACCESS_NET_BIND_TCP</b></td> </tr> <tr> <td><b>LANDLOCK_ACCESS_NET_CONNECT_TCP</b></td> </tr> <tr> <td style="vertical-align: top; text-align: right; border-right-style: solid;"></td> <td style="vertical-align: top; text-align: right; border-right-style: solid;"></td> <td></td> </tr> <tr> <td style="vertical-align: top; text-align: right; border-right-style: solid;">5</td> <td style="vertical-align: top; text-align: right; border-right-style: solid;">6.10</td> <td><b>LANDLOCK_ACCESS_FS_IOCTL_DEV</b></td> </tr> <tr> <td style="vertical-align: top; text-align: right; border-right-style: solid;"></td> <td style="vertical-align: top; text-align: right; border-right-style: solid;"></td> <td></td> </tr> <tr> <td rowspan="2" style="vertical-align: top; text-align: right; border-right-style: solid;">6</td> <td rowspan="2" style="vertical-align: top; text-align: right; border-right-style: solid;">6.12</td> <td><b>LANDLOCK_SCOPE_ABSTRACT_UNIX_SOCKET</b></td> </tr> <tr> <td><b>LANDLOCK_SCOPE_SIGNAL</b></td> </tr> <tr> <td style="vertical-align: top; text-align: right; border-right-style: solid;"></td> <td style="vertical-align: top; text-align: right; border-right-style: solid;"></td> <td></td> </tr> <tr> <td rowspan="3" style="vertical-align: top; text-align: right; border-right-style: solid;">7</td> <td rowspan="3" style="vertical-align: top; text-align: right; border-right-style: solid;">6.15</td> <td><b>LANDLOCK_RESTRICT_SELF_LOG_SAME_EXEC_OFF</b></td> </tr> <tr> <td><b>LANDLOCK_RESTRICT_SELF_LOG_NEW_EXEC_ON</b></td> </tr> <tr> <td><b>LANDLOCK_RESTRICT_SELF_LOG_SUBDOMAINS_OFF</b></td> </tr> <tr> <td style="vertical-align: top; text-align: right; border-right-style: solid;"></td> <td style="vertical-align: top; text-align: right; border-right-style: solid;"></td> <td></td> </tr> <tr> <td style="vertical-align: top; text-align: right; border-right-style: solid;">8</td> <td style="vertical-align: top; text-align: right; border-right-style: solid;">7.0</td> <td><b>LANDLOCK_RESTRICT_SELF_TSYNC</b></td> </tr> <tr> <td style="vertical-align: top; text-align: right; border-right-style: solid;"></td> <td style="vertical-align: top; text-align: right; border-right-style: solid;"></td> <td></td> </tr> <tr> <td style="vertical-align: top; text-align: right; border-right-style: solid;">9</td> <td style="vertical-align: top; text-align: right; border-right-style: solid;">7.1</td> <td><b>LANDLOCK_ACCESS_FS_RESOLVE_UNIX</b></td> </tr>
</table>
<p>Users should use the Landlock ABI version rather than the kernel version to determine which features are available. The mainline kernel versions listed here are only included for orientation. Kernels from other sources may contain backported features, and their version numbers may not match.</p>
<p>To query the running kernel's Landlock ABI version, programs may pass the <b>LANDLOCK_CREATE_RULESET_VERSION</b> flag to <b><a href="/docs/linux/man/2-landlock_create_ruleset/">landlock_create_ruleset</a></b>(2).</p>
<p>When building fallback mechanisms for compatibility with older kernels, users are advised to consider the special semantics of the <b>LANDLOCK_ACCESS_FS_REFER</b> access right: In ABI v1, linking and moving of files between different directories is always forbidden, so programs relying on such operations are only compatible with Landlock ABI v2 and higher.</p> <h2>NOTES</h2>
<p>Landlock is enabled by <b>CONFIG_SECURITY_LANDLOCK</b>. The <i>lsm=lsm1,...,lsmN</i> command line parameter controls the sequence of the initialization of Linux Security Modules. It must contain the string <i>landlock</i> to enable Landlock. If the command line parameter is not specified, the initialization falls back to the value of the deprecated <i>security=</i> command line parameter and further to the value of <b>CONFIG_LSM</b>. We can check that Landlock is enabled by looking for <i>landlock: Up and running.</i> in kernel logs.</p> <h2>CAVEATS</h2>
<p>It is currently not possible to restrict some file-related actions accessible through these system call families: <b><a href="/docs/linux/man/2-chdir/">chdir</a></b>(2), <b><a href="/docs/linux/man/2-stat/">stat</a></b>(2), <b><a href="/docs/linux/man/2-flock/">flock</a></b>(2), <b><a href="/docs/linux/man/2-chmod/">chmod</a></b>(2), <b><a href="/docs/linux/man/2-chown/">chown</a></b>(2), <b><a href="/docs/linux/man/2-setxattr/">setxattr</a></b>(2), <b><a href="/docs/linux/man/2-utime/">utime</a></b>(2), <b><a href="/docs/linux/man/2-fcntl/">fcntl</a></b>(2), <b><a href="/docs/linux/man/2-access/">access</a></b>(2). Future Landlock evolutions will enable to restrict them.</p> <h2>EXAMPLES</h2>
<p>We first need to create the ruleset that will contain our rules.</p>
<p>For this example, the ruleset will contain rules that only allow read actions, but write actions will be denied. The ruleset then needs to handle both of these kinds of actions. See the <b>DESCRIPTION</b> section for the description of filesystem actions.</p>

<pre>struct landlock_ruleset_attr attr = {0};
int ruleset_fd;
attr.handled_access_fs =
        LANDLOCK_ACCESS_FS_EXECUTE |
        LANDLOCK_ACCESS_FS_WRITE_FILE |
        LANDLOCK_ACCESS_FS_READ_FILE |
        LANDLOCK_ACCESS_FS_READ_DIR |
        LANDLOCK_ACCESS_FS_REMOVE_DIR |
        LANDLOCK_ACCESS_FS_REMOVE_FILE |
        LANDLOCK_ACCESS_FS_MAKE_CHAR |
        LANDLOCK_ACCESS_FS_MAKE_DIR |
        LANDLOCK_ACCESS_FS_MAKE_REG |
        LANDLOCK_ACCESS_FS_MAKE_SOCK |
        LANDLOCK_ACCESS_FS_MAKE_FIFO |
        LANDLOCK_ACCESS_FS_MAKE_BLOCK |
        LANDLOCK_ACCESS_FS_MAKE_SYM |
        LANDLOCK_ACCESS_FS_REFER |
        LANDLOCK_ACCESS_FS_TRUNCATE |
        LANDLOCK_ACCESS_FS_IOCTL_DEV |
        LANDLOCK_ACCESS_FS_RESOLVE_UNIX;
</pre><p>To be compatible with older Linux versions, we detect the available Landlock ABI version, and only use the available subset of access rights:</p>

<pre>/*
 * Table of available file system access rights by ABI version,
 * numbers hardcoded to keep the example short.
 */
__u64 landlock_fs_access_rights[] = {
    (LANDLOCK_ACCESS_FS_MAKE_SYM     &lt;&lt; 1) - 1,  // v1
    (LANDLOCK_ACCESS_FS_REFER        &lt;&lt; 1) - 1,  // v2: add &quot;refer&quot;
    (LANDLOCK_ACCESS_FS_TRUNCATE     &lt;&lt; 1) - 1,  // v3: add &quot;truncate&quot;
    (LANDLOCK_ACCESS_FS_TRUNCATE     &lt;&lt; 1) - 1,  // v4: TCP support
    (LANDLOCK_ACCESS_FS_IOCTL_DEV    &lt;&lt; 1) - 1,  // v5: add &quot;ioctl_dev&quot;
    (LANDLOCK_ACCESS_FS_IOCTL_DEV    &lt;&lt; 1) - 1,  // v6: same
    (LANDLOCK_ACCESS_FS_IOCTL_DEV    &lt;&lt; 1) - 1,  // v7: same
    (LANDLOCK_ACCESS_FS_IOCTL_DEV    &lt;&lt; 1) - 1,  // v8: same
    (LANDLOCK_ACCESS_FS_RESOLVE_UNIX &lt;&lt; 1) - 1,  // v9: add &quot;resolve_unix&quot;
};
int abi = landlock_create_ruleset(NULL, 0,
                                  LANDLOCK_CREATE_RULESET_VERSION);
if (abi == -1) {
    /*
     * Kernel too old, not compiled with Landlock,
     * or Landlock was not enabled at boot time.
     */
    perror(&quot;Unable to use Landlock&quot;);
    return;  /* Graceful fallback: Do nothing.  */
}
abi = MIN(abi, 9);
/* Only use the available rights in the ruleset.  */
attr.handled_access_fs &amp;= landlock_fs_access_rights[abi - 1];
</pre><p>The available access rights for each ABI version are listed in the <b>VERSIONS</b> section.</p>
<p>If our program needed to create hard links or rename files between different directories (<b>LANDLOCK_ACCESS_FS_REFER</b>), we would require the following change to the backwards compatibility logic: Directory reparenting is not possible in a process restricted with Landlock ABI version 1. Therefore, if the program needed to do file reparenting, and if only Landlock ABI version 1 was available, we could not restrict the process.</p>
<p>Now that the ruleset attributes are determined, we create the Landlock ruleset and acquire a file descriptor as a handle to it, using <b><a href="/docs/linux/man/2-landlock_create_ruleset/">landlock_create_ruleset</a></b>(2):</p>

<pre>ruleset_fd = landlock_create_ruleset(&amp;attr, sizeof(attr), 0);
if (ruleset_fd == -1) {
    perror(&quot;Failed to create a ruleset&quot;);
    exit(EXIT_FAILURE);
}
</pre><p>We can now add a new rule to the ruleset through the ruleset's file descriptor. The requested access rights must be a subset of the access rights which were specified in <i>attr.handled_access_fs</i> at ruleset creation time.</p>
<p>In this example, the rule will only allow reading the file hierarchy <i>/usr</i>. Without another rule, write actions would then be denied by the ruleset. To add <i>/usr</i> to the ruleset, we open it with the <i>O_PATH</i> flag and fill the <i>struct landlock_path_beneath_attr</i> with this file descriptor.</p>

<pre>struct landlock_path_beneath_attr path_beneath = {0};
int err;
path_beneath.allowed_access =
        LANDLOCK_ACCESS_FS_EXECUTE |
        LANDLOCK_ACCESS_FS_READ_FILE |
        LANDLOCK_ACCESS_FS_READ_DIR;
path_beneath.parent_fd = open(&quot;/usr&quot;, O_PATH | O_CLOEXEC);
if (path_beneath.parent_fd == -1) {
    perror(&quot;Failed to open file&quot;);
    close(ruleset_fd);
    exit(EXIT_FAILURE);
}
err = landlock_add_rule(ruleset_fd, LANDLOCK_RULE_PATH_BENEATH,
                        &amp;path_beneath, 0);
close(path_beneath.parent_fd);
if (err) {
    perror(&quot;Failed to update ruleset&quot;);
    close(ruleset_fd);
    exit(EXIT_FAILURE);
}
</pre><p>We now have a ruleset with one rule allowing read access to <i>/usr</i> while denying all other handled accesses for the filesystem. The next step is to restrict the current thread from gaining more privileges (e.g., thanks to a set-user-ID binary).</p>

<pre>if (prctl(PR_SET_NO_NEW_PRIVS, 1, 0, 0, 0)) {
    perror(&quot;Failed to restrict privileges&quot;);
    close(ruleset_fd);
    exit(EXIT_FAILURE);
}
</pre><p>The current thread is now ready to sandbox itself with the ruleset.</p>

<pre>if (landlock_restrict_self(ruleset_fd, 0)) {
    perror(&quot;Failed to enforce ruleset&quot;);
    close(ruleset_fd);
    exit(EXIT_FAILURE);
}
close(ruleset_fd);
</pre><p>If the <b><a href="/docs/linux/man/2-landlock_restrict_self/">landlock_restrict_self</a></b>(2) system call succeeds, the current thread is now restricted and this policy will be enforced on all its subsequently created children as well. Once a thread is landlocked, there is no way to remove its security policy; only adding more restrictions is allowed. These threads are now in a new Landlock domain, merge of their parent one (if any) with the new ruleset.</p>
<p>Full working code can be found in <a href="https://git.kernel.org/pub/scm/linux/kernel/git/stable/linux.git/tree/samples/landlock/sandboxer.c">https://git.kernel.org/pub/scm/linux/kernel/git/stable/linux.git/tree/samples/landlock/sandboxer.c</a></p> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/2-landlock_create_ruleset/">landlock_create_ruleset</a></b>(2), <b><a href="/docs/linux/man/2-landlock_add_rule/">landlock_add_rule</a></b>(2), <b><a href="/docs/linux/man/2-landlock_restrict_self/">landlock_restrict_self</a></b>(2)</p>
<p><a href="https://landlock.io/">https://landlock.io/</a></p>
