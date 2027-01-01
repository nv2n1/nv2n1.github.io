---
title: "perfmon(4)"
name: "perfmon"
section: "4"
letter: "p"
url: "/docs/linux/man/4-perfmon/"
description: "perfmon – CPU performance-monitoring interface"
---

<p><code>perfmon</code> – CPU performance-monitoring interface</p> <h2>SYNOPSIS</h2>
<pre><code>cpu I586_CPU
cpu I686_CPU
options PERFMON</code></pre><h2>DESCRIPTION</h2>
<p>The <code>perfmon</code> driver provides access to the internal performance-monitoring capabilities of the Intel Pentium and Pentium Pro CPUs. These processors implement two internal counters which can be configured to measure a variety of events for either count or duration (in CPU cycles), as well as a cycle counter which counts clock cycles. The <code>perfmon</code> driver provides a device-style interface to these capabilities.</p>
<p>All access to the performance-monitoring counters is performed through the special device file “/dev/perfmon”. This device supports a number of <a href="/docs/linux/man/2-ioctl/">ioctl</a>(2) requests, defined in <code>&lt;machine/perfmon.h&gt;</code> along with the definitions of the various counters for both Pentium and Pentium Pro processors.</p>
<p><b>NOTA BENE</b>: The set of available events differs from processor to processor. It is the responsibility of the programmer to ensure that the event numbers used are the correct ones for the CPU type being measured.</p>
<p>The following <a href="/docs/linux/man/2-ioctl/">ioctl</a>(2) requests are defined:</p>
<dl> 
<dt><code>PMIOSETUP</code></dt> 
<dd>(<code>struct pmc</code>) Set up a counter with parameters and flags defined in the structure. The following fields are defined in <code>struct pmc</code>: <dl> 
<dt><code>int pmc_num</code></dt> 
<dd>the number of the counter in question; must be less than <code>NPMC</code> (currently 2).</dd> 
<dt><code>u_char pmc_event</code></dt> 
<dd>the particular event number to be monitored, as defined in <code>&lt;machine/perfmon.h&gt;</code>.</dd> 
<dt><code>u_char pmc_unit</code></dt> 
<dd>the unit mask value, specific to the event type (see the Intel documentation).</dd> 
<dt><code>u_char pmc_flags</code></dt> 
<dd>flags modifying the operation of the counter (see below).</dd> 
<dt><code>u_char pmc_mask</code></dt> 
<dd>the counter mask value; essentially, this is a threshold used to restrict the count to events lasting more (or less) than the specified number of clocks.</dd> </dl> <p>The following <code>pmc_flags</code> values are defined:</p> <dl> 
<dt><code>PMCF_USR</code></dt> 
<dd>count events in user mode</dd> 
<dt><code>PMCF_OS</code></dt> 
<dd>count events in kernel mode</dd> 
<dt><code>PMCF_E</code></dt> 
<dd>count number of events rather than their duration</dd> 
<dt><code>PMCF_INV</code></dt> 
<dd>invert the sense of the counter mask comparison</dd> </dl> </dd> 
<dt><code>PMIOGET</code></dt> 
<dd>(<code>struct pmc</code>) returns the current configuration of the specified counter.</dd> 
<dt><code>PMIOSTART</code></dt> <dd style="width: auto;"> </dd> 
<dt><code>PMIOSTOP</code></dt> 
<dd>(<code>int</code>) starts (stops) the specified counter. Due to hardware deficiencies, counters must be started and stopped in numerical order. (That is to say, counter 0 can never be stopped without first stopping counter 1.) The driver will <i>not</i> enforce this restriction (since it may not be present in future CPUs).</dd> 
<dt><code>PMIORESET</code></dt> 
<dd>(<code>int</code>) reset the specified counter to zero. The counter should be stopped with <code>PMIOSTOP</code> before it is reset. All counters are automatically reset by <code>PMIOSETUP</code>.</dd> 
<dt><code>PMIOREAD</code></dt> 
<dd>(<code>struct pmc_data</code>) get the current value of the counter. The <code>pmc_data</code> structure defines two fields:  <dl> 
<dt><code>int pmcd_num</code></dt> 
<dd>the number of the counter to read</dd> 
<dt><code>quad_t pmcd_value</code></dt> 
<dd>the resulting value as a 64-bit signed integer</dd> </dl> <p>In the future, it may be possible to use the <code>RDPMC</code> instruction on Pentium Pro processors to read the counters directly.</p> </dd> 
<dt><code>PMIOTSTAMP</code></dt> 
<dd>(<code>struct pmc_tstamp</code>) read the time stamp counter. The <code>pmc_tstamp</code> structure defines two fields:  <dl> 
<dt><code>int pmct_rate</code></dt> 
<dd>the approximate rate of the counter, in MHz</dd> 
<dt><code>quad_t pmct_value</code></dt> 
<dd>the current value of the counter as a 64-bit integer</dd> </dl> <p>It is important to note that the counter rate, as provided in the <code>pmct_rate</code> field, is often incorrect because of calibration difficulties and non-integral clock rates. This field should be considered more of a hint or sanity-check than an actual representation of the rate of clock ticks.</p> </dd>
</dl> <h2>FILES</h2>
<dl> 
<dt>/dev/perfmon</dt> 
<dd>character device interface to counters</dd> 
<dt>/usr/include/machine/perfmon.h</dt> 
<dd>include file with definitions of structures and event types</dd> 
<dt>/usr/share/examples/perfmon</dt> 
<dd>sample source code demonstrating use of all the <code>ioctl</code>() commands</dd>
</dl> <h2>SEE ALSO</h2>
<p><a href="/docs/linux/man/2-ioctl/">ioctl</a>(2), hwpmc(4)</p>
<p><cite>Intel Corporation, <i>Pentium Pro Family Developer's Manual</i>, vol. 3, January 1996, Operating System Writer's Manual.</cite></p> <h2>HISTORY</h2>
<p>The <code>perfmon</code> device first appeared in FreeBSD 2.2.</p> <h2>AUTHORS</h2>
<p>The <code>perfmon</code> driver was written by Garrett A. Wollman, MIT Laboratory for Computer Science.</p>
