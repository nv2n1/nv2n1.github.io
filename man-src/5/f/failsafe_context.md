---
title: "failsafe_context(5)"
name: "failsafe_context"
section: "5"
letter: "f"
url: "/docs/linux/man/5-failsafe_context/"
description: "failsafe_context – The SELinux fail safe context configuration file"
---

<p>failsafe_context – The SELinux fail safe context configuration file</p> <h2>DESCRIPTION</h2>
<p>The <i>failsafe_context</i> file allows SELinux-aware applications such as <b><a href="/docs/linux/man/8-pam/">PAM</a></b>(8) to obtain a known valid login context for an administrator if no valid default entries can be found elsewhere.</p>
<p><b><a href="/docs/linux/man/3-selinux_failsafe_context_path/">selinux_failsafe_context_path</a></b>(3) will return the active policy path to this file. The default failsafe context file is:</p>
<p><i>/etc/selinux/{SELINUXTYPE}/contexts/failsafe_context</i></p>
<p>Where <i>{SELINUXTYPE}</i> is the entry from the selinux configuration file <i>config</i> (see <b><a href="/docs/linux/man/5-selinux_config/">selinux_config</a></b>(5)).</p>
<p>The following functions read this file from the active policy path if they cannot obtain a default context: <br/>
</p>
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
<b><a href="/docs/linux/man/3-manual_user_enter_context/">manual_user_enter_context</a></b>(3)</p> <h2>FILE FORMAT</h2>
<p>The file consists of a single line entry as follows:</p>
<p><i>role</i><b>:</b><i>type</i>[<b>:</b><i>range</i>]</p>
<p>Where:</p>
<p><i>role</i> <i>type</i> <i>range</i></p><p>A role, type and optional range (for MCS/MLS), separated by colons (:) to form a valid login process context for an administrator to access the system.</p> <h2>EXAMPLE</h2>
<p># ./contexts/failsafe_context <br/> unconfined_r:unconfined_t:s0</p> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/8-selinux/">selinux</a></b>(8), <b><a href="/docs/linux/man/3-selinux_failsafe_context_path/">selinux_failsafe_context_path</a></b>(3), <b><a href="/docs/linux/man/8-pam/">PAM</a></b>(8), <b><a href="/docs/linux/man/3-selinux_default_type_path/">selinux_default_type_path</a></b>(3), <b><a href="/docs/linux/man/3-get_default_context/">get_default_context</a></b>(3), <b><a href="/docs/linux/man/3-get_ordered_context_list/">get_ordered_context_list</a></b>(3), <b><a href="/docs/linux/man/3-get_ordered_context_list_with_level/">get_ordered_context_list_with_level</a></b>(3), <b><a href="/docs/linux/man/3-get_default_context_with_level/">get_default_context_with_level</a></b>(3), <b><a href="/docs/linux/man/3-get_default_context_with_role/">get_default_context_with_role</a></b>(3), <b><a href="/docs/linux/man/3-get_default_context_with_rolelevel/">get_default_context_with_rolelevel</a></b>(3), <b><a href="/docs/linux/man/3-query_user_context/">query_user_context</a></b>(3), <b><a href="/docs/linux/man/3-manual_user_enter_context/">manual_user_enter_context</a></b>(3), <b><a href="/docs/linux/man/5-selinux_config/">selinux_config</a></b>(5) </p>
