---
title: "sem(4)"
name: "sem"
section: "4"
letter: "s"
url: "/docs/linux/man/4-sem/"
description: "sem – POSIX semaphores"
---

<p><code>sem</code> – POSIX semaphores</p> <h2>SYNOPSIS</h2>
<p>To compile this driver into the kernel, place the following line in your kernel configuration file:</p><p>options P1003_1B_SEMAPHORES</p><p>Alternatively, to load the driver as a module at boot time, place the following line in <a href="/docs/linux/man/5-loader-conf/">loader.conf</a>(5):</p><pre><code>sem_load="YES"</code></pre><p>To load the driver as a module at run-time, run the following command as root:</p><p>kldload sem</p><h2>DESCRIPTION</h2>
<p>The <code>sem</code> facility provides system calls used by the standard C library (libc) to implement POSIX semaphores. This facility offers support for such functions as <code>sem_init</code>() and <code>sem_wait</code>(). It is available both as a kernel option for static inclusion and as a dynamic kernel module.</p> <h2>SEE ALSO</h2>
<p><a href="/docs/linux/man/3-sem_destroy/">sem_destroy</a>(3), <a href="/docs/linux/man/3-sem_getvalue/">sem_getvalue</a>(3), <a href="/docs/linux/man/3-sem_init/">sem_init</a>(3), <a href="/docs/linux/man/3-sem_open/">sem_open</a>(3), <a href="/docs/linux/man/3-sem_post/">sem_post</a>(3), <a href="/docs/linux/man/3-sem_wait/">sem_wait</a>(3), config(8), kldload(8), kldunload(8)</p> <h2>HISTORY</h2>
<p>The <code>sem</code> facility appeared in FreeBSD 5.0.</p>
