---
title: "ffclock_getestimate(2)"
name: "ffclock_getestimate"
section: "2"
letter: "f"
url: "/docs/linux/man/2-ffclock_getestimate/"
description: "ffclock_getcounter, ffclock_getestimate, ffclock_setestimate – Retrieve feed-forward counter, get and set feed-forward clock estimates"
---

<p><code>ffclock_getcounter</code>, <code>ffclock_getestimate</code>, <code>ffclock_setestimate</code> – Retrieve feed-forward counter, get and set feed-forward clock estimates</p> <h2>LIBRARY</h2>
<p>Standard C Library (libc, -lc)</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;sys/timeffc.h&gt;
int
ffclock_getcounter(ffcounter *ffcount);
int
ffclock_getestimate(struct ffclock_estimate *cest);
int
ffclock_setestimate(struct ffclock_estimate *cest);</code></pre><h2>DESCRIPTION</h2>
<p>The ffclock is an alternative method to synchronise the system clock. The ffclock implements a feed-forward paradigm and decouples the timestamping and timekeeping kernel functions. This ensures that past clock errors do not affect current timekeeping, an approach radically different from the feedback alternative implemented by the ntpd daemon when adjusting the system clock. The feed-forward approach has demonstrated better performance and higher robustness than a feedback approach when synchronising over the network.</p>
<p>In the feed-forward context, a <i>timestamp</i> is a cumulative value of the ticks of the timecounter, which can be converted into seconds by using the feed-forward <i>clock estimates</i>.</p>
<p>The <code>ffclock_getcounter</code>() system call allows the calling process to retrieve the current value of the feed-forward counter maintained by the kernel.</p>
<p>The <code>ffclock_getestimate</code>() and <code>ffclock_setestimate</code>() system calls allow the caller to get and set the kernel's feed-forward clock parameter estimates respectively. The <code>ffclock_setestimate</code>() system call should be invoked by a single instance of a feed-forward synchronisation daemon. The <code>ffclock_getestimate</code>() system call can be called by any process to retrieve the feed-forward clock estimates.</p>
<p>The feed-forward approach does not require that the clock estimates be retrieved every time a timestamp is to be converted into seconds. The number of system calls can therefore be greatly reduced if the calling process retrieves the clock estimates from the clock synchronisation daemon instead. The <code>ffclock_getestimate</code>() must be used when the feed-forward synchronisation daemon is not running (see USAGE below).</p>
<p>The clock parameter estimates structure pointed to by <var>cest</var> is defined in <code>&lt;sys/timeffc.h&gt;</code> as:</p> <pre>struct ffclock_estimate {
	struct bintime update_time;    /* Time of last estimates update. */
	ffcounter      update_ffcount; /* Counter value at last update. */
	ffcounter      leapsec_next;   /* Counter value of next leap second. */
	uint64_t       period;         /* Estimate of counter period. */
	uint32_t       errb_abs;       /* Bound on absolute clock error [ns]. */
	uint32_t       errb_rate;      /* Bound on counter rate error [ps/s]. */
	uint32_t       status;         /* Clock status. */
	int16_t        leapsec_total;  /* All leap seconds seen so far. */
	int8_t         leapsec;        /* Next leap second (in {-1,0,1}). */
};</pre> <p>Only the super-user may set the feed-forward clock estimates.</p> <h2>RETURN VALUES</h2>
<p>Upon successful completion, the value 0 is returned; otherwise the value -1 is returned and the global variable <var>errno</var> is set to indicate the error.</p> <h2>ERRORS</h2>
<p>The following error codes may be set in <var>errno</var>:</p>
<dl> 
<dt>[<code>EFAULT</code>]</dt> 
<dd>The <var>ffcount</var> or <var>cest</var> pointer referenced invalid memory.</dd> 
<dt>[<code>EPERM</code>]</dt> 
<dd>A user other than the super-user attempted to set the feed-forward clock parameter estimates.</dd>
</dl> <h2>USAGE</h2>
<p>The feed-forward paradigm enables the definition of specialised clock functions.</p>
<p>In its simplest form, <code>ffclock_getcounter</code>() can be used to establish strict order between events or to measure small time intervals very accurately with a minimum performance cost.</p>
<p>Different methods exist to access absolute time (or &quot;wall-clock time&quot;) tracked by the ffclock. The simplest method uses the ffclock sysctl interface <var>kern.ffclock</var> to make the system clock return the ffclock time. The <a href="/docs/linux/man/2-clock_gettime/">clock_gettime</a>(2) system call can then be used to retrieve the current time seen by the feed-forward clock. Note that this setting affects the entire system and that a feed-forward synchronisation daemon should be running.</p>
<p>A less automated method consists of retrieving the feed-forward counter timestamp from the kernel and using the feed-forward clock parameter estimates to convert the timestamp into seconds. The feed-forward clock parameter estimates can be retrieved from the kernel or from the synchronisation daemon directly (preferred). This method allows converting timestamps using different clock models as needed by the application, while collecting meaningful upper bounds on current clock error.</p> <h2>SEE ALSO</h2>
<p><a href="/docs/linux/man/1-date/">date</a>(1), adjtime(2), <a href="/docs/linux/man/2-clock_gettime/">clock_gettime</a>(2), <a href="/docs/linux/man/3-ctime/">ctime</a>(3)</p> <h2>HISTORY</h2>
<p>Feed-forward clock support first appeared in FreeBSD 10.0.</p> <h2>AUTHORS</h2>
<p>The feed-forward clock support was written by Julien Ridoux &lt;<a href="mailto:jridoux@unimelb.edu.au">jridoux@unimelb.edu.au</a>&gt; in collaboration with Darryl Veitch &lt;<a href="mailto:dveitch@unimelb.edu.au">dveitch@unimelb.edu.au</a>&gt; at the University of Melbourne under sponsorship from the FreeBSD Foundation.</p>
