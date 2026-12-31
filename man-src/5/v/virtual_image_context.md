---
title: "virtual_image_context(5)"
name: "virtual_image_context"
section: "5"
letter: "v"
url: "/docs/linux/man/5-virtual_image_context/"
description: "virtual_image_context – The SELinux virtual machine image context configuration file"
---

<p>virtual_image_context – The SELinux virtual machine image context configuration file</p> <h2>DESCRIPTION</h2>
<p>The <i>virtual_image_context</i> file contains a list of image contexts for use by the SELinux-aware virtualization API libvirt (see <b><a href="/docs/linux/man/8-libvirtd/">libvirtd</a></b>(8)).</p>
<p><b>selinux_virtual_image_context_path</b>(3) will return the active policy path to this file. The default virtual image context file is:</p>
<p><i>/etc/selinux/{SELINUXTYPE}/contexts/virtual_image_context</i></p>
<p>Where <i>{SELINUXTYPE}</i> is the entry from the selinux configuration file <i>config</i> (see <b><a href="/docs/linux/man/5-selinux_config/">selinux_config</a></b>(5)).</p> <h2>FILE FORMAT</h2>
<p>Each line in the file consists of an entry as follows:</p>
<p><i>user</i><b>:</b><i>role</i><b>:</b><i>type</i><b>[<b>:</b><i>range</i>]</b></p>
<p>Where:</p>
<p><i>user role type range</i></p><p>A user, role, type and optional range (for MCS/MLS) separated by colons (:) that can be used as a virtual image context.</p> <h2>EXAMPLE</h2>
<p># ./contexts/virtual_image_context <br/> system_u:object_r:svirt_image_t:s0 <br/> system_u:object_r:svirt_content_t:s0</p> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/8-selinux/">selinux</a></b>(8), <b><a href="/docs/linux/man/8-libvirtd/">libvirtd</a></b>(8), <b>selinux_virtual_image_context_path</b>(3), <b><a href="/docs/linux/man/5-selinux_config/">selinux_config</a></b>(5) </p>
