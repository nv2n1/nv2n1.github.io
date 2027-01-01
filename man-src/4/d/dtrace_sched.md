---
title: "dtrace_sched(4)"
name: "dtrace_sched"
section: "4"
letter: "d"
url: "/docs/linux/man/4-dtrace_sched/"
description: "dtrace_sched – a DTrace provider for tracing CPU scheduling events"
---

<p><code>dtrace_sched</code> – a DTrace provider for tracing CPU scheduling events</p> <h2>SYNOPSIS</h2>
<pre><code>sched:::change-pri(struct thread *, struct proc *, uint8_t);
sched:::dequeue(struct thread *, struct proc *, void *);
sched:::enqueue(struct thread *, struct proc *, void *, int);
sched:::lend-pri(struct thread *, struct proc *, uint8_t, struct thread *);
sched:::load-change(int, int);
sched:::off-cpu(struct thread *, struct proc *);
sched:::on-cpu();
sched:::preempt();
sched:::remain-cpu();
sched:::surrender(struct thread *, struct proc *);
sched:::sleep();
sched:::tick(struct thread *, struct proc *);
sched:::wakeup(struct thread *, struct proc *);</code></pre><h2>DESCRIPTION</h2>
<p>The DTrace <code>sched</code> provider allows the tracing of events related to CPU scheduling in the 4BSD and ULE schedulers.</p>
<p>The <code>sched:::change-pri</code>() probe fires when a thread's active scheduling priority is about to be updated. The first two arguments are the thread whose priority is about to be changed, and the corresponding process. The third argument is the new absolute priority for the thread, while the current value is given by <code>args[0]-&gt;td_priority</code>. The <code>sched:::lend-pri</code>() probe fires when the currently-running thread elevates the priority of another thread via priority lending. The first two arguments are the thread whose priority is about to be changed, and the corresponding process. The third argument is the new absolute priority for the thread. The fourth argument is the currently-running thread.</p>
<p>The <code>sched:::dequeue</code>() probe fires immediately before a runnable thread is removed from a scheduler run queue. This may occur when the thread is about to begin execution on a CPU, or because the thread is being migrated to a different run queue. The latter event may occur in several circumstances: the scheduler may be attempting to rebalance load between multiple CPUs, the thread's scheduling priority may have changed, or the thread's CPU affinity settings may have changed. The first two arguments to <code>sched:::dequeue</code>() are the thread and corresponding process. The third argument is currently always <code>NULL</code>. The <code>sched:::enqueue</code>() probe fires when a runnable thread is about to be added to a scheduler run queue. Its first two arguments are the thread and corresponding process. The third argument is currently always <code>NULL</code>. The fourth argument is a boolean value that is non-zero if the thread is enqueued at the beginning of its run queue slot, and zero if the thread is instead enqueued at the end.</p>
<p>The <code>sched:::load-change</code>() probe fires after the load of a thread queue is adjusted. The first argument is the cpuid for the CPU associated with the thread queue, and the second argument is the adjusted load of the thread queue, i.e., the number of elements in the queue.</p>
<p>The <code>sched:::off-cpu</code>() probe is triggered by the scheduler suspending execution of the currently-running thread, and the <code>sched:::on-cpu</code>() probe fires when the current thread has been selected to run on a CPU and is about to begin or resume execution. The arguments to <code>sched:::off-cpu</code>() are the thread and corresponding process selected to run following the currently-running thread. If these two threads are the same, the <code>sched:::remain-cpu</code>() probe will fire instead.</p>
<p>The <code>sched:::surrender</code>() probe fires when the scheduler is called upon to make a scheduling decision by a thread running on a different CPU, via an interprocessor interrupt. The arguments to this probe are the interrupted thread and its corresponding process. This probe currently always fires in the context of the interrupted thread.</p>
<p>The <code>sched:::preempt</code>() probe will fire immediately before the currently-running thread is preempted. When this occurs, the scheduler will select a new thread to run, and one of the <code>sched:::off-cpu</code>() or <code>sched:::remain-cpu</code>() probes will subsequently fire, depending on whether or not the scheduler selects the preempted thread.</p>
<p>The <code>sched:::sleep</code>() probe fires immediately before the currently-running thread is about to suspend execution and begin waiting for a condition to be met. The <code>sched:::wakeup</code>() probe fires when a thread is set up to resume execution after having gone to sleep. Its arguments are the thread being awoken, and the corresponding process.</p>
<p>The <code>sched:::tick</code>() fires before each scheduler clock tick. Its arguments are the currently-running thread and its corresponding process.</p> <h2>ARGUMENTS</h2>
<p>The <code>sched</code> provider probes use the kernel types <var>struct proc</var> and <var>struct thread</var> to represent processes and threads, respectively. These structures have many fields and are defined in sys/proc.h. In a probe body, the currently-running thread can always be obtained with the <var>curthread</var> global variable, which has type <var>struct thread *</var>. For example, when a running thread is about to sleep, the <code>sched:::sleep</code>() probe fires in the context of that thread, which can be accessed using <var>curthread</var>. The <var>curcpu</var> global variable contains the cpuid of the CPU on which the currently-running thread is executing.</p> <h2>EXAMPLES</h2>
<p>The following script gives a breakdown of CPU utilization by process name:</p> <pre>sched:::on-cpu
{
        self-&gt;ts = timestamp;
}

sched:::off-cpu
/self-&gt;ts != 0/
{
        @[execname] = sum((timestamp - self-&gt;ts) / 1000);
        self-&gt;ts = 0;
}</pre> <p>Here, DTrace stores a timestamp each time a thread is scheduled to run, and computes the time elapsed in microseconds when it is descheduled. The results are summed by process name.</p> <h2>COMPATIBILITY</h2>
<p>This provider is not compatible with the <code>sched</code> provider found in Solaris. In particular, the probe argument types are native FreeBSD types, and the <code>sched:::cpucaps-sleep</code>(), <code>sched:::cpucaps-wakeup</code>(), <code>sched:::schedctl-nopreempt</code>(), <code>sched:::schedctl-preempt</code>(), and <code>sched:::schedctl-yield</code>() probes are not available in FreeBSD.</p>
<p>The <code>sched:::lend-pri</code>() and <code>sched:::load-change</code>() probes are specific to FreeBSD.</p> <h2>SEE ALSO</h2>
<p><a href="/docs/linux/man/1-dtrace/">dtrace</a>(1), sched_4bsd(4), sched_ule(4), SDT(9), sleepqueue(9)</p> <h2>HISTORY</h2>
<p>The <code>sched</code> provider first appeared in FreeBSD 8.4 and 9.1.</p> <h2>AUTHORS</h2>
<p>This manual page was written by Mark Johnston &lt;<a href="mailto:markj@FreeBSD.org">markj@FreeBSD.org</a>&gt;.</p>
