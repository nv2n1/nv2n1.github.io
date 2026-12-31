---
title: "securetty_types(5)"
name: "securetty_types"
section: "5"
letter: "s"
url: "/docs/linux/man/5-securetty_types/"
description: "securetty_types – The SELinux secure tty type configuration file"
---

<p>securetty_types – The SELinux secure tty type configuration file</p> <h2>DESCRIPTION</h2>
<p>The <i>securetty_types</i> file contains a list of types associated to secure tty type that are defined in the policy for use by SELinux-aware applications.</p>
<p><b><a href="/docs/linux/man/3-selinux_securetty_types_path/">selinux_securetty_types_path</a></b>(3) will return the active policy path to this file. The default securetty types file is:</p>
<p><i>/etc/selinux/{SELINUXTYPE}/contexts/securetty_types</i></p>
<p>Where <i>{SELINUXTYPE}</i> is the entry from the selinux configuration file <i>config</i> (see <b><a href="/docs/linux/man/5-selinux_config/">selinux_config</a></b>(5)).</p>
<p><b><a href="/docs/linux/man/3-selinux_check_securetty_context/">selinux_check_securetty_context</a></b>(3) reads this file to determine if a context is for a secure tty defined in the active policy. </p>
<p>SELinux-aware applications such as <b><a href="/docs/linux/man/1-newrole/">newrole</a></b>(1) use this information to check the status of a tty. </p> <h2>FILE FORMAT</h2>
<p>Each line in the file consists of the following entry:</p>

<p><i>type</i></p><p>One or more type entries that are defined in the policy for secure tty devices.</p> <h2>EXAMPLE</h2>
<p># ./contexts/securetty_types <br/> sysadm_tty_device_t <br/> user_tty_device_t <br/> staff_tty_device_t</p> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/8-selinux/">selinux</a></b>(8), <b><a href="/docs/linux/man/3-selinux_securetty_types_path/">selinux_securetty_types_path</a></b>(3), <b><a href="/docs/linux/man/1-newrole/">newrole</a></b>(1), <b><a href="/docs/linux/man/3-selinux_check_securetty_context/">selinux_check_securetty_context</a></b>(3), <b><a href="/docs/linux/man/5-selinux_config/">selinux_config</a></b>(5) </p>
