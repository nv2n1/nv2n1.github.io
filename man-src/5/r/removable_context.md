---
title: "removable_context(5)"
name: "removable_context"
section: "5"
letter: "r"
url: "/docs/linux/man/5-removable_context/"
description: "removable_context – The SELinux removable devices context configuration file"
---

<p>removable_context – The SELinux removable devices context configuration file</p> <h2>DESCRIPTION</h2>
<p>This file contains the default label that should be used for removable devices.</p>
<p><b><a href="/docs/linux/man/3-selinux_removable_context_path/">selinux_removable_context_path</a></b>(3) will return the active policy path to this file. The default removable context file is:</p>
<p><i>/etc/selinux/{SELINUXTYPE}/contexts/removable_context</i></p>
<p>Where <i>{SELINUXTYPE}</i> is the entry from the selinux configuration file <i>config</i> (see <b><a href="/docs/linux/man/5-selinux_config/">selinux_config</a></b>(5)).</p> <h2>FILE FORMAT</h2>
<p>The file consists of a single line entry as follows:</p>
<p><i>user</i><b>:</b><i>role</i><b>:</b><i>type</i><b>[<b>:</b><i>range</i>]</b></p>
<p>Where:</p>
<p><i>user role type range</i></p><p>A user, role, type and optional range (for MCS/MLS) separated by colons (:) that will be applied to removable devices.</p> <h2>EXAMPLE</h2>
<p># ./contexts/removable_contexts <br/> system_u:object_r:removable_t:s0</p> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/8-selinux/">selinux</a></b>(8), <b><a href="/docs/linux/man/3-selinux_removable_context_path/">selinux_removable_context_path</a></b>(3), <b><a href="/docs/linux/man/5-selinux_config/">selinux_config</a></b>(5) </p>
