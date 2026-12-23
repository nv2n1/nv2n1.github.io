---
title: "futex_waitv(2)"
name: "futex_waitv"
section: "2"
letter: "f"
url: "/docs/linux/man/2-futex_waitv/"
description: "futex_waitv – wait for FUTEX_WAKE operation on a vector of futexes"
---

<p>futex_waitv – wait for FUTEX_WAKE operation on a vector of futexes</p> <h2>LIBRARY</h2>
<p>Standard C library (<i>libc</i>, <i>-lc</i>)</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;linux/futex.h&gt;  /* Definition of FUTEX* constants */
#include &lt;sys/syscall.h&gt;  /* Definition of SYS_* constants */
#include &lt;unistd.h&gt;
#include &lt;time.h&gt;
long syscall(unsigned int n;
             SYS_futex_waitv, struct futex_waitv waiters[n],
             unsigned int n, unsigned int flags,
             const struct timespec *_Nullable timeout, clockid_t clockid);
#include &lt;linux/futex.h&gt;
struct futex_waitv {
	u64  val;         /* Expected value at uaddr */
	u64  uaddr;       /* User address to wait on */
	u32  flags;       /* Flags for this waiter */
	u32  __reserved;  /* Align to u64 */
};</code></pre><h2>DESCRIPTION</h2>
<p>Implements the FUTEX_WAIT_MULTIPLE operation, analogous to a synchronous atomic parallel <b><a href="/docs/linux/man/2-futex_wait/">FUTEX_WAIT</a></b>(2const) or <b>FUTEX_WAIT_PRIVATE</b> on up to <b>FUTEX_WAITV_MAX</b> futex words. For an overview of futexes, see <b><a href="/docs/linux/man/7-futex/">futex</a></b>(7); for a description of the general interface, see <b><a href="/docs/linux/man/2-futex/">futex</a></b>(2); for general minutiae of futex waiting, see the page above.</p>
<p>This operation tests that the values at the futex words <i>waiters</i>[].<i>uaddr[0]</i> still contain respective expected values <i>waiters</i>[].<i>val</i>, and if so, sleeps waiting for a <b><a href="/docs/linux/man/2-futex_wake/">FUTEX_WAKE</a></b>(2const) operation on any of the futex words, and returns the index of <i>a</i> waiter whose futex was woken.</p>
<p>If the thread starts to sleep, it is considered a waiter on all given futex words. If any of the futex values do not match their respective <i>waiters</i>[].<i>val</i>, the call fails immediately with the error <b>EAGAIN</b>.</p>
<p>If <i>timeout</i> is NULL, the call blocks indefinitely. Otherwise, <i>*timeout</i> specifies a deadline measured against clock <i>clockid</i>. This interval will be rounded up to the system clock granularity, and is guaranteed not to expire early.</p>
<p>The following clocks are supported:</p>
<dl> 
<dt><b>CLOCK_MONOTONIC</b></dt> 
 
<dt><b>CLOCK_REALTIME</b></dt> 

</dl>
<p>Futex words to monitor are given by <i>struct futex_waitv</i>, whose fields are analogous to <b><a href="/docs/linux/man/2-futex_wait/">FUTEX_WAIT</a></b>(2const) parameters, except <i>.__reserved</i> must be 0 and <i>.flags</i> must contain exactly one size flag, ORed with some other flags.</p>
<dl> 
<dt><b>FUTEX2_SIZE_U32</b></dt> 
<dd><i>.val</i> and <i>.uaddr[]</i> are 32-bit unsigned integers.</dd> 
<dt><b>FUTEX2_SIZE_U8</b></dt> 
 
<dt><b>FUTEX2_SIZE_U16</b></dt> 
 
<dt><b>FUTEX2_SIZE_U64</b></dt> 
<dd>These are defined, but not supported (<b>EINVAL</b>).</dd> 
<dt><b>FUTEX2_NUMA</b></dt> 
<dd>The futex word is followed by another word of the same size (<i>.uaddr</i> points to <i>uint</i>N<i>_t[2]</i> rather than <i>uint</i>N<i>_t</i>. The word is given by <i>.uaddr[1]</i>), which can be either <b>FUTEX_NO_NODE</b> (all bits set) or a NUMA node number.</dd>
<dd>If the NUMA word is <b>FUTEX_NO_NODE</b>, the node number of the processor the syscall executes on is written to it. (Except that in an <b>EINVAL</b> or <b>EFAULT</b> condition, this happens to all waiters whose <i>.flags</i> have <b>FUTEX2_NUMA</b> set.)</dd> 
 
<dd>Futexes are placed on the NUMA node given by the NUMA word. Futexes without this flag are placed on a random node.</dd></dl>
<dl> 
<dt><b>FUTEX2_PRIVATE</b></dt> 
<dd>By default, the futex is shared (like <b><a href="/docs/linux/man/2-futex_wait/">FUTEX_WAIT</a></b>(2const)), and can be accessed by multiple processes; this flag waits on a private futex word, where all users must use the same virtual memory map (like <b>FUTEX_WAIT_PRIVATE</b>; this most often means they are part of the same process). Private futexes are faster than shared ones.</dd>
</dl>
<p>Programs should assign to <i>.uaddr</i> by casting a pointer to <i>uintptr_t</i>.</p> <h2>RETURN VALUE</h2>
<p>Returns an index to an arbitrary entry in <i>waiters</i> corresponding to some woken-up futex. This implies no information about other waiters.</p>
<p>On error, -1 is returned, and <i>errno</i> is set to indicate the error.</p> <h2>ERRORS</h2>
<dl> 
<dt><b>EFAULT</b></dt> 
<dd><i>waiters</i> points outside the accessible address space.</dd> 
<dt><b>EFAULT</b></dt> 
<dd><i>timeout</i> is not NULL and points outside the accessible address space.</dd> 
<dt><b>EFAULT</b></dt> 
<dd>Any <i>waiters</i>[].<i>uaddr</i> field points outside the accessible address space.</dd> 
<dt><b>EINVAL</b></dt> 
<dd>Any <i>waiters</i>[].<i>uaddr</i> field does not point to a valid object—that is, the address is not aligned appropriately for the specified <b>FUTEX2_SIZE_</b><i>*</i><b>.</b></dd> 
<dt><b>EINVAL</b></dt> 
<dd><i>flags</i> was not 0.</dd> 
<dt><b>EINVAL</b></dt> 
<dd><i>n</i> was not in the range [<b>1</b>, <b>FUTEX_WAITV_MAX</b>].</dd> 
<dt><b>EINVAL</b></dt> 
<dd><i>timeout</i> was not NULL and <i>clockid</i> was not a valid clock.</dd> 
<dt><b>EINVAL</b></dt> 
<dd><i>*timeout</i> is denormal (before epoch or <i>tv_nsec</i> not in the range [<b>0</b>, <b>999'999'999</b>]).</dd> 
<dt><b>EINVAL</b></dt> 
<dd>Any <i>waiters</i>[].<i>flags</i> field contains an unknown flag.</dd> 
<dt><b>EINVAL</b></dt> 
<dd>Any <i>waiters</i>[].<i>flags</i> field does not contain exactly one size flag, or it contains an unsupported one.</dd> 
<dt><b>EINVAL</b></dt> 
<dd>Any <i>waiters</i>[].<i>__reserved</i> field is not 0.</dd> 
<dt><b>EINVAL</b></dt> 
<dd>Any <i>waiters</i>[].<i>value</i> field has more bits set than permitted than the size flags.</dd> 
<dt><b>EINVAL</b></dt> 
<dd><b>FUTEX2_NUMA</b> was set in <i>waiters</i>[].<i>flags</i>, and the NUMA word (which is the same size as the futex word) is too small to contain the highest possible index of a NUMA domain (for example, <b>FUTEX2_SIZE_U8</b> and there are at least 255 possible NUMA domains).</dd> 
<dt><b>EINVAL</b></dt> 
<dd><b>FUTEX2_NUMA</b> was set in <i>waiters</i>[].<i>flags</i>, and the NUMA word is larger than the maximum possible NUMA node and not <b>FUTEX_NO_NODE</b>.</dd> 
<dt><b>ETIMEDOUT</b></dt> 
<dd>The timeout elapsed before any futex was woken.</dd> 
<dt><b>EAGAIN</b> or <b>EWOULDBLOCK</b></dt> 
<dd>The value in <i>.uaddr[0]</i> was not equal to the expected value <i>.val</i> at the time of the call.</dd> 
<dt><b>EINTR</b></dt> 
<dd>The operation was interrupted by a signal (see <b><a href="/docs/linux/man/7-signal/">signal</a></b>(7)).</dd>
</dl> <h2>STANDARDS</h2>
<p>Linux.</p> <h2>HISTORY</h2>
<p>Linux 5.16.</p> <h2>EXAMPLES</h2>
<p>The program below executes a linear-time operation on 10 threads, displaying the results in real time, waiting at most 1 second for each new result. The first 3 threads operate on the same data (complete in the same time). <b>!</b> indicates the futex that woke up each <b>futex_waitv</b>().</p>

<pre>$ <b>./futex_waitv</b>
153	153	153	237	100	245	177	127	215	61
									122!
				200!
							254!
306	306!
		306!
						354!
								430!
			474!
					490!
futex_waitv: my_futex_waitv: Connection timed out
</pre>

<pre>#include &lt;err.h&gt;
#include &lt;errno.h&gt;
#include &lt;linux/futex.h&gt;
#include &lt;pthread.h&gt;
#include &lt;stdatomic.h&gt;
#include &lt;stdcountof.h&gt;
#include &lt;stdint.h&gt;
#include &lt;stdio.h&gt;
#include &lt;stdlib.h&gt;
#include &lt;string.h&gt;
#include &lt;sys/syscall.h&gt;
#include &lt;time.h&gt;
#include &lt;unistd.h&gt;
static inline long
my_futex_wake_private(_Atomic uint32_t *uaddr, uint32_t val)
{
	return syscall(SYS_futex, uaddr, FUTEX_WAKE_PRIVATE, val);
}
static inline long
my_futex_waitv(unsigned int n;
               struct futex_waitv waiters[n], unsigned int n,
               unsigned int flags, const struct timespec *timeout,
               clockid_t clockid)
{
	return syscall(SYS_futex_waitv, waiters, n, flags, timeout, clockid);
}
void *
worker(void *arg)
{
	_Atomic uint32_t  *futex = arg;
	usleep(*futex * 10000);
	*futex *= 2;
	my_futex_wake_private(futex, 1);
	return NULL;
}
int
main(void)
{
	_Atomic uint32_t    futexes[10];
	uint8_t             init[countof(futexes)];
	struct futex_waitv  waiters[countof(futexes)] = {};
	if (getentropy(init, sizeof(init)))
		err(EXIT_FAILURE, &quot;getentropy&quot;);
	init[0] = init[1] = init[2];
	for (int i = 0; i &lt; countof(futexes); ++i) {
		printf(&quot;%w8u\t&quot;, init[i]);
		atomic_init(&amp;futexes[i], init[i]);
		pthread_create(&amp;(pthread_t){}, NULL, worker, &amp;futexes[i]);
	}
	putchar('\n');
	for (int i = 0; i &lt; countof(futexes); ++i) {
		waiters[i].val   = futexes[i];
		waiters[i].uaddr = (uintptr_t) &amp;futexes[i];
		waiters[i].flags = FUTEX2_SIZE_U32 | FUTEX2_PRIVATE;
	}
	for (;;) {
		int              woke;
		struct timespec  timeout;
		clock_gettime(CLOCK_MONOTONIC, &amp;timeout);
		timeout.tv_sec += 1;
		woke = my_futex_waitv(waiters, countof(futexes), 0, &amp;timeout, CLOCK_MONOTONIC);
		if (woke == -1 &amp;&amp; (errno != EAGAIN &amp;&amp; errno != EWOULDBLOCK))
			err(EXIT_FAILURE, &quot;my_futex_waitv&quot;);
		for (int i = 0; i &lt; countof(futexes); ++i) {
			if (futexes[i] != waiters[i].val)
				printf(&quot;%w32u%s&quot;, futexes[i], i == woke ? &quot;!&quot; : &quot;&quot;);
			putchar('\t');
		}
		putchar('\n');
		for (int i = 0; i &lt; countof(futexes); ++i)
			waiters[i].val = futexes[i];
	}
}
</pre> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/2-futex/">futex</a></b>(2), <b><a href="/docs/linux/man/2-futex_wait/">FUTEX_WAIT</a></b>(2const), <b><a href="/docs/linux/man/2-futex_wake/">FUTEX_WAKE</a></b>(2const), <b><a href="/docs/linux/man/7-futex/">futex</a></b>(7)</p>
<p>Kernel source file <i>Documentation/userspace-api/futex2.rst</i></p>
