---

title: "fini_selinuxmnt(3)"
name: "fini_selinuxmnt"
section: "3"
letter: "f"
url: "/docs/linux/man/3-fini_selinuxmnt/"
description: "init_selinuxmnt – initialize the global variable selinux_mnt"
---

<p>init_selinuxmnt – initialize the global variable selinux_mnt</p> <h2>SYNOPSIS</h2>
<pre><code>static void init_selinuxmnt(void);
static void fini_selinuxmnt(void);
void set_selinuxmnt(const char *mnt);</code></pre><h2>DESCRIPTION</h2>
<p><b>init_selinuxmnt</b>() initializes the global variable <i>selinux_mnt</i> to the selinuxfs mountpoint.</p>
<p><b>fini_selinuxmnt</b>() deinitializes the global variable <i>selinux_mnt</i> that stores the selinuxfs mountpoint.</p>
<p><b>set_selinuxmnt</b>() changes the selinuxfs mountpoint to <i>mnt</i>.</p> <h2>AUTHOR</h2>
<p>This manual page has been written by Guido Trentalancia &lt;guido@trentalancia.com&gt;</p> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/8-selinux/">selinux</a></b>(8),</p>
