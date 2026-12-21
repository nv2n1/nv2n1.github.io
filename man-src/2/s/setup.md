---

title: "setup(2)"
name: "setup"
section: "2"
letter: "s"
url: "/docs/linux/man/2-setup/"
description: "setup – setup devices and filesystems, mount root filesystem"
---

<p>setup – setup devices and filesystems, mount root filesystem</p> <h2>LIBRARY</h2>
<p>Standard C library (<i>libc</i>, <i>-lc</i>)</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;unistd.h&gt;
[[deprecated]] int setup(void);</code></pre><h2>DESCRIPTION</h2>
<p><b>setup</b>() is called once from within <i>linux/init/main.c</i>. It calls initialization functions for devices and filesystems configured into the kernel and then mounts the root filesystem.</p>
<p>No user process may call <b>setup</b>(). Any user process, even a process with superuser permission, will receive <b>EPERM</b>.</p> <h2>RETURN VALUE</h2>
<p><b>setup</b>() always returns -1 for a user process.</p> <h2>ERRORS</h2>
<dl> 
<dt><b>EPERM</b></dt> 
<dd>Always, for a user process.</dd>
</dl> <h2>STANDARDS</h2>
<p>Linux.</p> <h2>VERSIONS</h2>
<p>Removed in Linux 2.1.121.</p>
<p>The calling sequence varied: at some times <b>setup</b>() has had a single argument <i>void *BIOS</i> and at other times a single argument <i>int magic</i>.</p>
