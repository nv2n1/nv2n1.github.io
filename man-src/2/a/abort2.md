---
title: "abort2(2)"
name: "abort2"
section: "2"
letter: "a"
url: "/docs/linux/man/2-abort2/"
description: "abort2 – abort process with diagnostics"
---

<p><code>abort2</code> – abort process with diagnostics</p> <h2>LIBRARY</h2>
<p>Standard C Library (libc, -lc)</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;stdlib.h&gt;
void
abort2(const char *why, int nargs, void **args);</code></pre><h2>DESCRIPTION</h2>
<p>The <code>abort2</code>() system call causes the process to be killed and the specified diagnostic message (with arguments) to be delivered by the kernel to the syslogd(8) daemon.</p>
<p>The <var>why</var> argument points to a <code>NUL-</code>terminated string specifying a reason of the program's termination (maximum 128 characters long). The <var>args</var> array contains pointers which will be logged numerically (with the kernel's ‘<code>%p</code>’ printf(9) format). The <var>nargs</var> argument specifies the number of pointers in <var>args</var> (maximum 16).</p>
<p>The <code>abort2</code>() system call is intended for use in situations where continuation of a process is impossible or for other definitive reasons is unwanted, and normal diagnostic channels cannot be trusted to deliver the message.</p> <h2>RETURN VALUES</h2>
<p>The <code>abort2</code>() function never returns.</p>
<p>The process is killed with <code>SIGABRT</code> unless the arguments to <code>abort2</code>() are invalid, in which case <code>SIGKILL</code> is used.</p> <h2>EXAMPLES</h2> <pre>#include &lt;stdlib.h&gt;

if (weight_kg &gt; max_load) {
	void *ptrs[3];

	ptrs[0] = (void *)(intptr_t)weight_kg;
	ptrs[1] = (void *)(intptr_t)max_load;
	ptrs[2] = haystack;
	abort2(&quot;Camel overloaded&quot;, 3, ptrs);
}</pre> <h2>SEE ALSO</h2>
<p><a href="/docs/linux/man/3-abort/">abort</a>(3), <a href="/docs/linux/man/3-exit/">exit</a>(3)</p> <h2>HISTORY</h2>
<p>The <code>abort2</code>() system call first appeared in FreeBSD 7.0.</p> <h2>AUTHORS</h2>
<p>The <code>abort2</code>() system call was designed by Poul-Henning Kamp &lt;<a href="mailto:phk@FreeBSD.org">phk@FreeBSD.org</a>&gt;. It was implemented by Wojciech A. Koszek &lt;<a href="mailto:dunstan@freebsd.czest.pl">dunstan@freebsd.czest.pl</a>&gt;.</p>
