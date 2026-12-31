---
title: "xentrace(8)"
name: "xentrace"
section: "8"
letter: "x"
url: "/docs/linux/man/8-xentrace/"
description: "xentrace – capture Xen trace buffer data"
---

<p>xentrace – capture Xen trace buffer data</p> <h2>SYNOPSIS</h2>
<pre><code>xentrace [ OPTIONS ] [ FILE ]</code></pre><h2>DESCRIPTION</h2>
<p><b>xentrace</b> is used to capture trace buffer data from Xen. The data is output in the following binary format (host endian):</p>

<pre>    CPU(uint) TSC(u64) EVENT(u32) D1 D2 D3 D4 D5 (all u32)
</pre>
<p>Where CPU is the processor number, TSC is the record's timestamp (the value of the CPU cycle counter), EVENT is the event ID and D1...D5 are the trace data.</p>
<p>Data is dumped onto the standard output (which must not be a TTY) or a <i>FILE</i> specified on the command line.</p>
<p>The output should be parsed using the tool xenalyze, which can produce human-readable output in ASCII format.</p> <h2>OPTIONS</h2>
<dl> 
<dt><b>-t</b> <i>l</i>, <b>--log-thresh</b>=<i>l</i></dt> 
<dd>set the threshold number, <i>l</i>, of new records required to trigger a write of all new records to the output</dd> 
<dt><b>-s</b> <i>p</i>, <b>--poll-sleep</b>=<i>p</i></dt> 
<dd>set the time, <i>p</i>, (in milliseconds) to sleep between polling the buffers for new data.</dd> 
<dt><b>-c</b> [<i>c</i>|<i>CPU-LIST</i>|<i>all</i>], <b>--cpu-mask</b>=[<i>c</i>|<i>CPU-LIST</i>|<i>all</i>]</dt> 
<dd>This can be: a hex value (of the form 0xNNNN...), or a set of cpu ranges as described below, or the string <i>all</i>. Hex values are limited to 32 bits. If not specified, the cpu-mask as set during bootup will be constructed. If using the <i>CPU-LIST</i> it expects decimal numbers, which may be specified as follows:  <pre>  &quot;0-3&quot;
      Trace only on CPUs 0 through 3
  &quot;0,2,5-7&quot;
      Trace only on CPUs 0, 2, and 5 through 7
  &quot;-3&quot;
      Trace only on CPUs 0 through 3
  &quot;-3,7&quot;
      Trace only on CPUs 0 through 3 and 7
  &quot;3-&quot;
      Trace only on CPUs 3 up to maximum numbers of CPUs the host has
    </pre> <p>If using <i>all</i> it will use all of the CPUs the host has.</p> </dd> 
<dt><b>-e</b> <i>mask</i>, <b>--evt-mask</b>=<i>mask</i></dt> 
<dd>set event capture mask. If not specified the TRC_ALL will be used.</dd> 
<dt><b>-?</b>, <b>--help</b></dt> 
<dd>Give a short usage message</dd> 
<dt><b>-V</b>, <b>--version</b></dt> 
<dd>Print program version</dd>
</dl> <h3>Event Classes (Masks)</h3>
<p>The following event classes (masks) can be used to filter the events being gathered by xentrace:</p>

<pre>        ID                  Description
        0x0001f000          TRC_GEN
        0x0002f000          TRC_SCHED
        0x0004f000          TRC_DOM0OP
        0x0008f000          TRC_HVM
        0x0010f000          TRC_MEM
        0xfffff000          TRC_ALL
</pre> <h3>Event Subclasses (More Masks)</h3>
<p>The following event subclasses (masks) can also be used to filter the events being gathered by xentrace:</p>

<pre>        ID                  Description
        0x00081000          TRC_HVM_ENTRYEXIT
        0x00082000          TRC_HVM_HANDLER
</pre> <h3>Events</h3>
<p><b>xentrace</b> collects the following events from the trace buffer:</p>

<pre>        ID                 Description
        0x0001f001         TRC_LOST_RECORDS
        0x0002f001         TRC_SCHED_DOM_ADD
        0x0002f002         TRC_SCHED_DOM_REM
        0x0002f003         TRC_SCHED_SLEEP
        0x0002f004         TRC_SCHED_WAKE
        0x0002f005         TRC_SCHED_YIELD
        0x0002f006         TRC_SCHED_BLOCK
        0x0002f007         TRC_SCHED_SHUTDOWN
        0x0002f008         TRC_SCHED_CTL
        0x0002f009         TRC_SCHED_ADJDOM
        0x0002f010         TRC_SCHED_SWITCH
        0x0002f011         TRC_SCHED_S_TIMER_FN
        0x0002f012         TRC_SCHED_T_TIMER_FN
        0x0002f013         TRC_SCHED_DOM_TIMER_FN
        0x0002f014         TRC_SCHED_SWITCH_INFPREV
        0x0002f015         TRC_SCHED_SWITCH_INFNEXT
        0x00081001         TRC_HVM_VMENTRY
        0x00081002         TRC_HVM_VMEXIT
        0x00082001         TRC_HVM_PF_XEN
        0x00082002         TRC_HVM_PF_INJECT
        0x00082003         TRC_HVM_INJ_EXC
        0x00082004         TRC_HVM_INJ_VIRQ
        0x00082005         TRC_HVM_REINJ_VIRQ
        0x00082006         TRC_HVM_IO_READ
        0x00082007         TRC_HVM_IO_WRITE
        0x00082008         TRC_HVM_CR_READ
        0x00082009         TRC_HVM_CR_WRITE
        0x0008200A         TRC_HVM_DR_READ
        0x0008200B         TRC_HVM_DR_WRITE
        0x0008200C         TRC_HVM_MSR_READ
        0x0008200D         TRC_HVM_MSR_WRITE
        0x0008200E         TRC_HVM_CPUID
        0x0008200F         TRC_HVM_INTR
        0x00082010         TRC_HVM_NMI
        0x00082011         TRC_HVM_SMI
        0x00082012         TRC_HVM_VMMCALL
        0x00082013         TRC_HVM_HLT
        0x00082014         TRC_HVM_INVLPG
        0x0010f001         TRC_MEM_PAGE_GRANT_MAP
        0x0010f002         TRC_MEM_PAGE_GRANT_UNMAP
        0x0010f003         TRC_MEM_PAGE_GRANT_TRANSFER
</pre> <h2>AUTHOR</h2>
<p>Mark A. Williamson &lt;mark.a.williamson@intel.com&gt;</p>
