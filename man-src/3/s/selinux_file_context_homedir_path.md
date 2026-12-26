---
title: "selinux_file_context_homedir_path(3)"
name: "selinux_file_context_homedir_path"
section: "3"
letter: "s"
url: "/docs/linux/man/3-selinux_file_context_homedir_path/"
description: "selinux_path, selinux_policy_root, selinux_binary_policy_path, selinux_current_policy_path, selinux_failsafe_context_path, selinux_removable_context_path, selinux_default_context_path, selinux_user_contexts_path, selinux_file_context_path, selinux_media_context_path, selinux_contexts_path – These functions return the paths to the active SELinux policy configuration directories and files"
---

<p>selinux_path, selinux_policy_root, selinux_binary_policy_path, selinux_current_policy_path, selinux_failsafe_context_path, selinux_removable_context_path, selinux_default_context_path, selinux_user_contexts_path, selinux_file_context_path, selinux_media_context_path, selinux_contexts_path - These functions return the paths to the active SELinux policy configuration directories and files</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;selinux/selinux.h&gt;
const char *selinux_path(void);
const char *selinux_policy_root(void);
const char *selinux_binary_policy_path(void);
const char *selinux_current_policy_path(void);
const char *selinux_failsafe_context_path(void);
const char *selinux_removable_context_path(void);
const char *selinux_default_context_path(void);
const char *selinux_user_contexts_path(void);
const char *selinux_usersconf_path(void);
const char *selinux_x_context_path(void);
const char *selinux_sepgsql_context_path(void);
const char *selinux_file_context_path(void);
const char *selinux_media_context_path(void);
const char *selinux_securetty_types_path(void);
const char *selinux_contexts_path(void);</code></pre><h2>DESCRIPTION</h2>
<p>These functions return the paths to the active policy configuration directories and files based on the settings in <i>/etc/selinux/config</i>.</p>
<p><b>selinux_path</b>() returns the top-level SELinux configuration directory.</p>
<p><b>selinux_policy_root</b>() returns the top-level policy directory.</p>
<p><b>selinux_binary_policy_path</b>() returns the binary policy file loaded into kernel.</p>
<p><b>selinux_current_policy_path</b>() returns the currently loaded policy file from the kernel.</p>
<p><b>selinux_default_type_path</b>() returns the context file mapping roles to default types.</p>
<p><b>selinux_failsafe_context_path</b>() returns the failsafe context for emergency logins.</p>
<p><b>selinux_removable_context_path</b>() returns the filesystem context for removable media.</p>
<p><b>selinux_default_context_path</b>() returns the system-wide default contexts for user sessions.</p>
<p><b>selinux_user_contexts_path</b>() returns the directory containing per-user default contexts.</p>
<p><b>selinux_usersconf_path</b>() returns the file containing mapping between Linux Users and SELinux users.</p>
<p><b>selinux_x_context_path</b>() returns the file containing configuration for XSELinux extension.</p>
<p><b>selinux_sepgsql_context_path</b>() returns the file containing configuration for SE-PostgreSQL.</p>
<p><b>selinux_netfilter_context_path</b>() returns the default netfilter context.</p>
<p><b>selinux_file_context_path</b>() returns the default system file contexts configuration.</p>
<p><b>selinux_file_context_local_path</b>() returns the local customization file contexts configuration.</p>
<p><b>selinux_file_context_homedir_path</b>() returns the home directory file contexts configuration.</p>
<p><b>selinux_media_context_path</b>() returns the file contexts for media device nodes.</p>
<p><b>selinux_contexts_path</b>() returns the directory containing all of the context configuration files.</p>
<p><b>selinux_securetty_types_path</b>() returns the defines tty types for newrole securettys.</p> <h2>AUTHOR</h2>
<p>This manual page was written by Dan Walsh &lt;dwalsh@redhat.com&gt;.</p> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/8-selinux/">selinux</a></b>(8)</p>
