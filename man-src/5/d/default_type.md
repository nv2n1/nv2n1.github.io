---
title: "default_type(5)"
name: "default_type"
section: "5"
letter: "d"
url: "/docs/linux/man/5-default_type/"
description: "default_type – The SELinux default type configuration file"
---

<p>default_type – The SELinux default type configuration file</p> <h2>DESCRIPTION</h2>
<p>The <i>default_type</i> file contains entries that allow SELinux-aware applications such as <b><a href="/docs/linux/man/1-newrole/">newrole</a></b>(1) to select a default type for a role if one is not supplied.</p>
<p><b><a href="/docs/linux/man/3-selinux_default_type_path/">selinux_default_type_path</a></b>(3) will return the active policy path to this file. The default, default type file is:</p>
<p><i>/etc/selinux/{SELINUXTYPE}/contexts/default_type</i></p>
<p>Where <i>{SELINUXTYPE}</i> is the entry from the selinux configuration file <i>config</i> (see <b><a href="/docs/linux/man/5-selinux_config/">selinux_config</a></b>(5)).</p>
<p><b><a href="/docs/linux/man/3-get_default_type/">get_default_type</a></b>(3) reads this file to determine a type for the active policy.</p> <h2>FILE FORMAT</h2>
<p>Each line within the <i>default_type</i> file is formatted with <i>role</i><b>:</b><i>type</i> entries where:</p>
<p><i>role</i></p><p>The SELinux role.</p><p><i>type</i></p><p>The domain type that is returned for this role.</p> <h2>EXAMPLE</h2>
<p># ./contexts/default_type <br/> auditadm_r:auditadm_t <br/> user_r:user_t</p> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/8-selinux/">selinux</a></b>(8), <b><a href="/docs/linux/man/3-get_default_type/">get_default_type</a></b>(3), <b><a href="/docs/linux/man/1-newrole/">newrole</a></b>(1), <b><a href="/docs/linux/man/3-selinux_default_type_path/">selinux_default_type_path</a></b>(3), <b><a href="/docs/linux/man/5-selinux_config/">selinux_config</a></b>(5) </p>
