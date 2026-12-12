---
title: "xentrace(8)"
name: "xentrace"
section: "8"
letter: "x"
url: "/docs/linux/man/8-xentrace/"
description: "xentrace – capture Xen trace buffer data"
---

<p>xentrace &#8211; capture Xen trace buffer data</p>
<h2>Synopsis</h2>
<p><code>xentrace</code> [ <i>OPTIONS</i> ] [ <i>FILE</i> ]</p>
<h2>Description</h2>
<p><code>xentrace</code> is used to capture trace buffer data from Xen. The data is output in the following binary format (host endian):<br/>
&nbsp;CPU(uint)&nbsp;TSC(u64)&nbsp;EVENT(u32)&nbsp;D1 D2 D3 D4 D5&nbsp;(all u32) Where CPU is the processor number, TSC is the record&#8217;s timestamp (the value of the CPU cycle counter), EVENT is the event ID and D1&#8230;D5 are the trace data. Data is dumped onto the standard output (which must not be a TTY) or a <i>FILE</i> specified on the command line. The output should be parsed using the tool xentrace_format, which can produce human-readable output in ASCII format.</p>
<h3>Options</h3>
<dl>
<dt><code>-t, --log-thresh=l</code></dt>
<dd>set the threshold number, l, of new records required to trigger a write of all new records to the output</dd>
<dt><code>-s, --poll-sleep=p</code></dt>
<dd>set the time, p, (in milliseconds) to sleep between polling the buffers for new data.</dd>
<dt><code>-c, --cpu-mask=c</code></dt>
<dd>set cpu-mask</dd>
<dt><code>-e, --evt-mask=e</code></dt>
<dd>set evt-mask</dd>
<dt><code>-?, --help</code></dt>
<dd>Give this help list</dd>
<dt><code>--usage</code></dt>
<dd>Give a short usage message</dd>
<dt><code>-V, --version</code></dt>
<dd>Print program version</dd></dl>
<h3>Event Classes (Masks)</h3>
<p>The following event classes (masks) can be used to filter the events being gathered by xentrace:<br/>
&nbsp;&nbsp;<i>ID</i>&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;<i>Description</i><br/>
&nbsp;&nbsp;0x0001f000&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;TRC_GEN<br/>
&nbsp;&nbsp;0x0002f000&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;TRC_SCHED<br/>
&nbsp;&nbsp;0x0004f000&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;TRC_DOM0OP<br/>
&nbsp;&nbsp;0x0008f000&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;TRC_HVM<br/>
&nbsp;&nbsp;0x0010f000&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;TRC_MEM<br/>
&nbsp;&nbsp;0xfffff000&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;TRC_ALL</p>
<h3>Event Subclasses (More Masks)</h3>
<p>The following event subclasses (masks) can also be used to filter the events being gathered by xentrace:<br/>
&nbsp;&nbsp;<i>ID</i>&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;<i>Description</i><br/>
&nbsp;&nbsp;0x00081000&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;TRC_HVM_ENTRYEXIT<br/>
&nbsp;&nbsp;0x00082000&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;TRC_HVM_HANDLER</p>
<h3>Events</h3>
<p><code>xentrace</code> collects the following events from the trace buffer:<br/>
&nbsp;&nbsp;<i>ID</i>&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;<i>Description</i><br/>
&nbsp;&nbsp;0x0001f001&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;TRC_LOST_RECORDS<br/>
&nbsp;&nbsp;0x0002f001&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;TRC_SCHED_DOM_ADD<br/>
&nbsp;&nbsp;0x0002f002&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;TRC_SCHED_DOM_REM<br/>
&nbsp;&nbsp;0x0002f003&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;TRC_SCHED_SLEEP<br/>
&nbsp;&nbsp;0x0002f004&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;TRC_SCHED_WAKE<br/>
&nbsp;&nbsp;0x0002f005&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;TRC_SCHED_YIELD<br/>
&nbsp;&nbsp;0x0002f006&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;TRC_SCHED_BLOCK<br/>
&nbsp;&nbsp;0x0002f007&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;TRC_SCHED_SHUTDOWN<br/>
&nbsp;&nbsp;0x0002f008&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;TRC_SCHED_CTL<br/>
&nbsp;&nbsp;0x0002f009&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;TRC_SCHED_ADJDOM<br/>
&nbsp;&nbsp;0x0002f010&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;TRC_SCHED_SWITCH<br/>
&nbsp;&nbsp;0x0002f011&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;TRC_SCHED_S_TIMER_FN<br/>
&nbsp;&nbsp;0x0002f012&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;TRC_SCHED_T_TIMER_FN<br/>
&nbsp;&nbsp;0x0002f013&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;TRC_SCHED_DOM_TIMER_FN<br/>
&nbsp;&nbsp;0x0002f014&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;TRC_SCHED_SWITCH_INFPREV<br/>
&nbsp;&nbsp;0x0002f015&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;TRC_SCHED_SWITCH_INFNEXT<br/>
&nbsp;&nbsp;0x00081001&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;TRC_HVM_VMENTRY<br/>
&nbsp;&nbsp;0x00081002&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;TRC_HVM_VMEXIT<br/>
&nbsp;&nbsp;0x00082001&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;TRC_HVM_PF_XEN<br/>
&nbsp;&nbsp;0x00082002&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;TRC_HVM_PF_INJECT<br/>
&nbsp;&nbsp;0x00082003&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;TRC_HVM_INJ_EXC<br/>
&nbsp;&nbsp;0x00082004&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;TRC_HVM_INJ_VIRQ<br/>
&nbsp;&nbsp;0x00082005&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;TRC_HVM_REINJ_VIRQ<br/>
&nbsp;&nbsp;0x00082006&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;TRC_HVM_IO_READ<br/>
&nbsp;&nbsp;0x00082007&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;TRC_HVM_IO_WRITE<br/>
&nbsp;&nbsp;0x00082008&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;TRC_HVM_CR_READ<br/>
&nbsp;&nbsp;0x00082009&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;TRC_HVM_CR_WRITE<br/>
&nbsp;&nbsp;0x0008200A&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;TRC_HVM_DR_READ<br/>
&nbsp;&nbsp;0x0008200B&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;TRC_HVM_DR_WRITE<br/>
&nbsp;&nbsp;0x0008200C&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;TRC_HVM_MSR_READ<br/>
&nbsp;&nbsp;0x0008200D&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;TRC_HVM_MSR_WRITE<br/>
&nbsp;&nbsp;0x0008200E&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;TRC_HVM_CPUID<br/>
&nbsp;&nbsp;0x0008200F&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;TRC_HVM_INTR<br/>
&nbsp;&nbsp;0x00082010&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;TRC_HVM_NMI&nbsp;<br/>
&nbsp;&nbsp;0x00082011&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;TRC_HVM_SMI&nbsp;<br/>
&nbsp;&nbsp;0x00082012&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;TRC_HVM_VMMCALL<br/>
&nbsp;&nbsp;0x00082013&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;TRC_HVM_HLT<br/>
&nbsp;&nbsp;0x00082014&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;TRC_HVM_INVLPG<br/>
&nbsp;&nbsp;0x0010f001&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;TRC_MEM_PAGE_GRANT_MAP<br/>
&nbsp;&nbsp;0x0010f002&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;TRC_MEM_PAGE_GRANT_UNMAP<br/>
&nbsp;&nbsp;0x0010f003&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;TRC_MEM_PAGE_GRANT_TRANSFER </p>
<h2>Author</h2>
<p>Mark A. Williamson &lt;mark.a.williamson [at] intel.com&gt;</p>
<h2>See Also</h2>
<p><a href="/docs/linux/man/1-xentrace_format/">xentrace_format</a>(1) </p>
