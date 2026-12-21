---

title: "idle(2)"
name: "idle"
section: "2"
letter: "i"
url: "/docs/linux/man/2-idle/"
description: "idle – make process 0 idle"
---

<p>idle – make process 0 idle</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;unistd.h&gt;
[[deprecated]] int idle(void);</code></pre><h2>DESCRIPTION</h2>
<p><b>idle</b>() is an internal system call used during bootstrap. It marks the process's pages as swappable, lowers its priority, and enters the main scheduling loop. <b>idle</b>() never returns.</p>
<p>Only process 0 may call <b>idle</b>(). Any user process, even a process with superuser permission, will receive <b>EPERM</b>.</p> <h2>RETURN VALUE</h2>
<p><b>idle</b>() never returns for process 0, and always returns -1 for a user process.</p> <h2>ERRORS</h2>
<dl> 
<dt><b>EPERM</b></dt> 
<dd>Always, for a user process.</dd>
</dl> <h2>STANDARDS</h2>
<p>Linux.</p> <h2>HISTORY</h2>
<p>Removed in Linux 2.3.13.</p>
