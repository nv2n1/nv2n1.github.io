---
title: "user_contexts(5)"
name: "user_contexts"
section: "5"
letter: "u"
url: "/docs/linux/man/5-user_contexts/"
description: "user_contexts – The SELinux user contexts configuration files"
---

<p>user_contexts – The SELinux user contexts configuration files</p> <h2>DESCRIPTION</h2>
<p>These optional user context configuration files contain entries that allow SELinux-aware login applications such as <b><a href="/docs/linux/man/8-pam/">PAM</a></b>(8) (running in their own process context), to determine the context that a users login session should run under.</p>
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
<p>There can be one file for each SELinux user configured on the system. The file path is formed using the path returned by <b><a href="/docs/linux/man/3-selinux_user_contexts_path/">selinux_user_contexts_path</a></b>(3) for the active policy, with the SELinux user name appended, for example:</p>
<p><i>/etc/selinux/{SELINUXTYPE}/contexts/users/unconfined_u</i>
<br/>
<i>/etc/selinux/{SELINUXTYPE}/contexts/users/xguest_u</i></p>
<p>Where <i>{SELINUXTYPE}</i> is the entry from the selinux configuration file <i>config</i> (see <b><a href="/docs/linux/man/5-selinux_config/">selinux_config</a></b>(5)).</p>
<p>These files contain context information as described in the <b>FILE FORMAT</b> section.</p> <h2>FILE FORMAT</h2>
<p>Each line in the user context configuration file consists of the following:</p>
<p><i>login_process user_login_process</i></p>
<p>Where:</p>
<p><i>login_process</i></p><p>This consists of a <i>role</i><b>:</b><i>type</i>[<b>:</b><i>range</i>] entry that represents the login process context.</p><p><i>user_login_process</i></p><p>This consists of a <i>role</i><b>:</b><i>type</i>[<b>:</b><i>range</i>] entry that represents the user login process context.</p> <h2>EXAMPLE</h2>
<p># Example for xguest_u at /etc/selinux/default/contexts/users/xguest_u <br/> system_r:crond_t:s0			xguest_r:xguest_t:s0 <br/> system_r:initrc_t:s0		xguest_r:xguest_t:s0 <br/> system_r:local_login_t:s0	xguest_r:xguest_t:s0 <br/> system_r:remote_login_t:s0	xguest_r:xguest_t:s0 <br/> system_r:sshd_t:s0			xguest_r:xguest_t:s0 <br/> system_r:xdm_t:s0			xguest_r:xguest_t:s0 <br/> xguest_r:xguest_t:s0		xguest_r:xguest_t:s0</p> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/8-selinux/">selinux</a></b>(8), <b><a href="/docs/linux/man/3-selinux_user_contexts_path/">selinux_user_contexts_path</a></b>(3), <b><a href="/docs/linux/man/8-pam/">PAM</a></b>(8), <b><a href="/docs/linux/man/3-get_ordered_context_list/">get_ordered_context_list</a></b>(3), <b><a href="/docs/linux/man/3-get_ordered_context_list_with_level/">get_ordered_context_list_with_level</a></b>(3), <b><a href="/docs/linux/man/3-get_default_context_with_level/">get_default_context_with_level</a></b>(3), <b><a href="/docs/linux/man/3-get_default_context_with_role/">get_default_context_with_role</a></b>(3), <b><a href="/docs/linux/man/3-get_default_context_with_rolelevel/">get_default_context_with_rolelevel</a></b>(3), <b><a href="/docs/linux/man/3-query_user_context/">query_user_context</a></b>(3), <b><a href="/docs/linux/man/3-manual_user_enter_context/">manual_user_enter_context</a></b>(3), <b><a href="/docs/linux/man/5-selinux_config/">selinux_config</a></b>(5) </p>
