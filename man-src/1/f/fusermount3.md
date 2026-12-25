---

title: "fusermount3(1)"
name: "fusermount3"
section: "1"
letter: "f"
url: "/docs/linux/man/1-fusermount3/"
description: "fusermount3 – mount and unmount FUSE filesystems"
---

<p><b>fusermount3</b> - mount and unmount FUSE filesystems</p>
 <h2>SYNOPSIS</h2>
<pre><code>fusermount3 [OPTIONS] MOUNTPOINT</code></pre><h2>DESCRIPTION</h2>
<p>Filesystem in Userspace (FUSE) is a simple interface for userspace programs to export a virtual filesystem to the Linux kernel. It provides a secure method for non privileged users to create and mount their own filesystem implementations.</p>
<p><b>fusermount3</b> is a program to mount and unmount FUSE filesystems. It should be called directly only for unmounting FUSE file systems. To allow mounting and unmounting by unprivileged users, <b>fusermount3</b> needs to be installed set-uid root.</p> <h2>OPTIONS</h2>
<dl> 
<dt>-h</dt> 
<dd>print help.</dd> 
<dt>-V</dt> 
<dd>print version.</dd> 
<dt>-o <i>OPTION</i>[,<i>OPTION</i>...]</dt> 
<dd>mount options.</dd> 
<dt>-u</dt> 
<dd>unmount.</dd> 
<dt>-q</dt> 
<dd>quiet.</dd> 
<dt>-z</dt> 
<dd>lazy unmount.  </dd>
</dl> <h2>SEE ALSO</h2>
<p><i><a href="/docs/linux/man/8-mount/">mount</a></i>(8), <i><a href="/docs/linux/man/8-mount-fuse3/">mount.fuse3</a></i>(8), <i><a href="/docs/linux/man/4-fuse/">fuse</a></i>(4),</p>
 <h2>HOMEPAGE</h2>
<p>More information about fusermount3 and the FUSE project can be found at &lt;<i>https://github.com/libfuse/</i>&gt;.</p>
 <h2>AUTHORS</h2>
<p>FUSE is currently maintained by Nikolaus Rath &lt;Nikolaus@rath.org&gt;</p>
<p>The original author of FUSE is Miklos Szeredi &lt;<i>miklos@szeredi.hu</i>&gt;.</p>
<p>This manual page was originally written by Daniel Baumann &lt;<i>daniel.baumann@progress-technologies.net</i>&gt;.</p>
