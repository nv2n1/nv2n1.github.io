---
title: "mount_attr(2)"
name: "mount_attr"
section: "2"
letter: "m"
url: "/docs/linux/man/2-mount_attr/"
description: "mount_attr – what mount properties to set and clear"
---

<p>mount_attr – what mount properties to set and clear</p> <h2>LIBRARY</h2>
<p>Linux kernel headers</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;sys/mount.h&gt;
struct mount_attr {
    u64 attr_set;     /* Mount properties to set */
    u64 attr_clr;     /* Mount properties to clear */
    u64 propagation;  /* Mount propagation type */
    u64 userns_fd;    /* User namespace file descriptor */
    /* ... */
};</code></pre><h2>DESCRIPTION</h2>
<p>Specifies which mount properties should be changed with <b><a href="/docs/linux/man/2-mount_setattr/">mount_setattr</a></b>(2).</p>
<p>The fields are as follows:</p>
<dl> 
<dt><i>.attr_set</i></dt> 
<dd>This field specifies which <b>MOUNT_ATTR_</b><i>*</i> attribute flags to set.</dd> 
<dt><i>.attr_clr</i></dt> 
<dd>This field specifies which <b>MOUNT_ATTR_</b><i>*</i> attribute flags to clear.</dd> 
<dt><i>.propagation</i></dt> 
<dd>This field specifies what mount propagation will be applied. The valid values of this field are the same propagation types described in <b><a href="/docs/linux/man/7-mount_namespaces/">mount_namespaces</a></b>(7).</dd> 
<dt><i>.userns_fd</i></dt> 
<dd>This field specifies a file descriptor that indicates which user namespace to use as a reference for ID-mapped mounts with <b>MOUNT_ATTR_IDMAP</b>.</dd>
</dl> <h2>STANDARDS</h2>
<p>Linux.</p> <h2>HISTORY</h2>
<p>Linux 5.12. glibc 2.36.</p>
<p>Extra fields may be appended to the structure, with a zero value in a new field resulting in the kernel behaving as though that extension field was not present. Therefore, a user <i>must</i> zero-fill this structure on initialization.</p> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/2-mount_setattr/">mount_setattr</a></b>(2)</p>
