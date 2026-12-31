---
title: "default_contexts(5)"
name: "default_contexts"
section: "5"
letter: "d"
url: "/docs/linux/man/5-default_contexts/"
description: "default_contexts – The SELinux default contexts configuration file"
---

<p>default_contexts – The SELinux default contexts configuration file</p> <h2>DESCRIPTION</h2>
<p>The default contexts configuration file <i>default_contexts</i> contains entries that allow SELinux-aware login applications such as <b><a href="/docs/linux/man/8-pam/">PAM</a></b>(8) </p>
<p>SELinux-aware login applications generally use one or more of the following libselinux functions that read these files from the active policy path:</p>
<p><b><a href="/docs/linux/man/3-get_default_context/">get_default_context</a></b>(3)
<br/>
<b><a href="/docs/linux/man/3-get_ordered_context_list/">get_ordered_context_list</a></b>(3)
<br/>
<b><a href="/docs/linux/man/3-get_ordered_context_list_with_level/">get_ordered_context_list_with_level</a></b>(3)
<br/>
<b><a href="/docs/linux/man/3-get_default_context_with_level/">get_default_context_with_level</a></b>(3)
<br/>
<b><a href="/docs/linux/man/3-get_default_context_with_role/">get_default_context_with_role</a></b>(3)
<br/>
<b><a href="/docs/linux/man/3-get_default_context_with_rolelevel/">get_default_context_with_rolelevel</a></b>(3)
<br/>
<b><a href="/docs/linux/man/3-query_user_context/">query_user_context</a></b>(3)
<br/>
<b><a href="/docs/linux/man/3-manual_user_enter_context/">manual_user_enter_context</a></b>(3)</p>
<p>The default context configuration file path for the active policy is returned by <b>selinux_default_contexts_path</b>(3). The default, default contexts file is:</p>
<p><i>/etc/selinux/{SELINUXTYPE}/contexts/default_contexts</i></p>
<p>Where <i>{SELINUXTYPE}</i> is the entry from the selinux configuration file <i>config</i> (see <b><a href="/docs/linux/man/5-selinux_config/">selinux_config</a></b>(5)).</p> <h2>FILE FORMAT</h2>
<p>Each line in the default configuration file consists of the following:</p>
<p><i>login_process user_login_process [user_login_process] ...</i></p>
<p>Where:</p>
<p><i>login_process</i></p><p>This consists of a <i>role</i><b>:</b><i>type</i>[<b>:</b><i>range</i>] entry that represents the login process context that are defined in the policy.</p><p><i>user_login_process</i></p><p>This consists of one or more <i>role</i><b>:</b><i>type</i>[<b>:</b><i>range</i>] entries that represent the user login process context defined in the policy.</p> <h2>EXAMPLE</h2>
<p># ./contexts/default_contexts <br/> system_r:crond_t:s0			 system_r:system_crond_t:s0 <br/> system_r:local_login_t:s0	 user_r:user_t:s0 staff_r:staff_t:s0 <br/> system_r:remote_login_t:s0	 user_r:user_t:s0 <br/> system_r:sshd_t:s0			 user_r:user_t:s0 <br/> system_r:sulogin_t:s0		 sysadm_r:sysadm_t:s0 <br/> system_r:xdm_t:s0			 user_r:user_t:s0</p> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/8-selinux/">selinux</a></b>(8), <b>selinux_default_contexts_path</b>(3), <b><a href="/docs/linux/man/8-pam/">PAM</a></b>(8), <b><a href="/docs/linux/man/3-selinux_default_type_path/">selinux_default_type_path</a></b>(3), <b><a href="/docs/linux/man/3-get_default_context/">get_default_context</a></b>(3), <b><a href="/docs/linux/man/3-get_ordered_context_list/">get_ordered_context_list</a></b>(3), <b><a href="/docs/linux/man/3-get_ordered_context_list_with_level/">get_ordered_context_list_with_level</a></b>(3), <b><a href="/docs/linux/man/3-get_default_context_with_level/">get_default_context_with_level</a></b>(3), <b><a href="/docs/linux/man/3-get_default_context_with_role/">get_default_context_with_role</a></b>(3), <b><a href="/docs/linux/man/3-get_default_context_with_rolelevel/">get_default_context_with_rolelevel</a></b>(3), <b><a href="/docs/linux/man/3-query_user_context/">query_user_context</a></b>(3), <b><a href="/docs/linux/man/3-manual_user_enter_context/">manual_user_enter_context</a></b>(3), <b><a href="/docs/linux/man/5-selinux_config/">selinux_config</a></b>(5) </p>
