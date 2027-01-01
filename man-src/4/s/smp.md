---
title: "SMP(4)"
name: "smp"
section: "4"
letter: "s"
url: "/docs/linux/man/4-smp/"
description: "SMP – description of the FreeBSD Symmetric Multi-Processor kernel"
---

<p><code>SMP</code> – description of the FreeBSD Symmetric Multi-Processor kernel</p> <h2>SYNOPSIS</h2>
<pre><code>options SMP</code></pre><h2>DESCRIPTION</h2>
<p>The <code>SMP</code> kernel implements symmetric multi-processor support.</p>
<p><code>SMP</code> support can be disabled by setting the loader tunable <var>kern.smp.disabled</var> to 1.</p>
<p>The number of CPUs detected by the system is available in the read-only sysctl variable <var>hw.ncpu</var>.</p>
<p>The number of online threads per CPU core is available in the read-only sysctl variable <var>kern.smp.threads_per_core</var>. The number of physical CPU cores detected by the system is available in the read-only sysctl variable <var>kern.smp.cores</var>.</p>
<p>FreeBSD allows specific CPUs on a multi-processor system to be disabled. This can be done using the <var>hint.lapic.X.disabled</var> tunable, where X is the APIC ID of a CPU. Setting this tunable to 1 will result in the corresponding CPU being disabled.</p>
<p>FreeBSD supports simultaneous multithreading on x86 and powerpc platforms. On x86, the logical CPUs can be disabled by setting the <var>machdep.hyperthreading_allowed</var> tunable to zero.</p>
<p>The sched_ule(4) scheduler implements CPU topology detection and adjusts the scheduling algorithms to make better use of modern multi-core CPUs. The sysctl variable <var>kern.sched.topology_spec</var> reflects the detected CPU hardware in a parsable XML format. The top level XML tag is &lt;groups&gt;, which encloses one or more &lt;group&gt; tags containing data about individual CPU groups. A CPU group contains CPUs that are detected to be &quot;close&quot; together, usually by being cores in a single multi-core processor. Attributes available in a &lt;group&gt; tag are &quot;level&quot;, corresponding to the nesting level of the CPU group and &quot;cache-level&quot;, corresponding to the level of CPU caches shared by the CPUs in the group. The &lt;group&gt; tag contains the &lt;cpu&gt; and &lt;flags&gt; tags. The &lt;cpu&gt; tag describes CPUs in the group. Its attributes are &quot;count&quot;, corresponding to the number of CPUs in the group and &quot;mask&quot;, corresponding to the integer binary mask in which each bit position set to 1 signifies a CPU belonging to the group. The contents (CDATA) of the &lt;cpu&gt; tag is the comma-delimited list of CPU indexes (derived from the &quot;mask&quot; attribute). The &lt;flags&gt; tag contains special tags (if any) describing the relation of the CPUs in the group. The possible flags are currently &quot;HTT&quot; and &quot;SMT&quot;, corresponding to the various implementations of hardware multithreading. An example topology_spec output for a system consisting of two quad-core processors is:</p> <pre>&lt;groups&gt;
  &lt;group level=&quot;1&quot; cache-level=&quot;0&quot;&gt;
    &lt;cpu count=&quot;8&quot; mask=&quot;0xff&quot;&gt;0, 1, 2, 3, 4, 5, 6, 7&lt;/cpu&gt;
    &lt;flags&gt;&lt;/flags&gt;
    &lt;children&gt;
      &lt;group level=&quot;2&quot; cache-level=&quot;0&quot;&gt;
        &lt;cpu count=&quot;4&quot; mask=&quot;0xf&quot;&gt;0, 1, 2, 3&lt;/cpu&gt;
        &lt;flags&gt;&lt;/flags&gt;
      &lt;/group&gt;
      &lt;group level=&quot;2&quot; cache-level=&quot;0&quot;&gt;
        &lt;cpu count=&quot;4&quot; mask=&quot;0xf0&quot;&gt;4, 5, 6, 7&lt;/cpu&gt;
        &lt;flags&gt;&lt;/flags&gt;
      &lt;/group&gt;
    &lt;/children&gt;
  &lt;/group&gt;
&lt;/groups&gt;</pre> <p>This information is used internally by the kernel to schedule related tasks on CPUs that are closely grouped together.</p> <h2>COMPATIBILITY</h2>
<p>Support for multi-processor systems is present for all Tier-1 and Tier-2 architectures on FreeBSD. Currently, this includes x86, powerpc, arm, and sparc64. Support is enabled using <code>options SMP</code>. It is permissible to use the SMP kernel configuration on non-SMP hardware.</p> <h2>I386 NOTES</h2>
<p>For i386 systems, the <code>SMP</code> kernel supports motherboards that follow the Intel MP specification, version 1.4. In addition to <code>options SMP</code>, i386 also requires <code>device apic</code>. The mptable(1) command may be used to view the status of multi-processor support.</p> <h2>SEE ALSO</h2>
<p>cpuset(1), mptable(1), sched_4bsd(4), sched_ule(4), loader(8), <a href="/docs/linux/man/8-sysctl/">sysctl</a>(8), condvar(9), msleep(9), mtx_pool(9), mutex(9), rwlock(9), sema(9), sx(9)</p> <h2>HISTORY</h2>
<p>The <code>SMP</code> kernel's early history is not (properly) recorded. It was developed in a separate CVS branch until April 26, 1997, at which point it was merged into 3.0-current. By this date 3.0-current had already been merged with Lite2 kernel code.</p>
<p>FreeBSD 5.0 introduced support for a host of new synchronization primitives, and a move towards fine-grained kernel locking rather than reliance on a Giant kernel lock. The SMPng Project relied heavily on the support of BSDi, who provided reference source code from the fine-grained SMP implementation found in BSD/OS.</p>
<p>FreeBSD 5.0 also introduced support for SMP on the sparc64 architecture.</p> <h2>AUTHORS</h2>
<p>Steve Passe &lt;<a href="mailto:fsmp@FreeBSD.org">fsmp@FreeBSD.org</a>&gt;</p> <h2>CAVEATS</h2>
<p>The <var>kern.smp.threads_per_core</var> and <var>kern.smp.cores</var> sysctl variables are provided as a best-effort guess. If an architecture or platform adds SMT and FreeBSD has not yet implemented detection, the reported values may be inaccurate. In this case, <var>kern.smp.threads_per_core</var> will report <code>1</code> and <var>kern.smp.cores</var> will report the same value as <var>hw.ncpu</var>.</p>
