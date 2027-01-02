---
title: "kvmexit-bpfcc(8)"
name: "kvmexit-bpfcc"
section: "8"
letter: "k"
url: "/docs/linux/man/8-kvmexit-bpfcc/"
description: "kvmexit – Display the exit_reason and its statistics of each vm exit."
---

<p>kvmexit – Display the exit_reason and its statistics of each vm exit.</p> <h2>SYNOPSIS</h2>
<pre><code>kvmexit [-h] [-p PID [-v VCPU | -a] ] [-t TID | -T 'TID1,TID2'] [duration]</code></pre><h2>DESCRIPTION</h2>
<p>Considering virtual machines' frequent exits can cause performance problems, this tool aims to locate the frequent exited reasons and then find solutions to reduce or even avoid the exit, by displaying the detail exit reasons and the counts of each vm exit for all vms running on one physical machine.</p>
<p>This tool uses a PERCPU_ARRAY: pcpuArrayA and a percpu_hash: hashA to collaboratively store each kvm exit reason and its count. The reason is there exists a rule when one vcpu exits and re-enters, it tends to continue to run on the same physical cpu as the last cycle, which is also called 'cache hit'. Thus we turn to use a PERCPU_ARRAY to record the 'cache hit' situation to speed things up; and for other cases, then use a percpu_hash.</p>
<p>As RAW_TRACEPOINT_PROBE(kvm_exit) consumes less cpu cycles, when this tool is used, it firstly tries to employ raw tracepoints in modules, and if failes, then fall back to regular tracepoint.</p>
<p>Limitation: In view of the hardware-assisted virtualization technology of different architectures, currently we only adapt on vmx in intel.</p>
<p>Since this uses BPF, only the root user can use this tool.</p> <h2>REQUIREMENTS</h2>
<p>CONFIG_BPF and bcc.</p>
<p>This also requires Linux 4.7+ (BPF_PROG_TYPE_TRACEPOINT support).</p> <h2>OPTIONS</h2>
<dl> 
<dt>-h</dt> 
<dd>Print usage message.</dd> 
<dt>-p PID</dt> 
<dd>Display process with this PID only, collpase all tids with exit reasons sorted in descending order.</dd> 
<dt>-v VCPU</dt> 
<dd>Display this VCPU only for this PID.</dd> 
<dt>-a ALLTIDS</dt> 
<dd>Display all TIDS for this PID.</dd> 
<dt>-t TID</dt> 
<dd>Display thread with this TID only with exit reasons sorted in descending order.</dd> 
<dt>-T 'TID1,TID2'</dt> 
<dd>Display threads for a union like {395490, 395491}.</dd> 
<dt>duration</dt> 
<dd>Duration of display, after sleeping several seconds.</dd>
</dl> <h2>EXAMPLES</h2>
<dl> 
<dt>Display kvm exit reasons and statistics for all threads... Hit Ctrl-C to end:</dt> 
<dd># <b>kvmexit</b></dd> 
<dt>Display kvm exit reasons and statistics for all threads after sleeping 6 secs:</dt> 
<dd># <b>kvmexit 6</b></dd> 
<dt>Display kvm exit reasons and statistics for PID 1273795 after sleeping 5 secs:</dt> 
<dd># <b>kvmexit -p 1273795 5</b></dd> 
<dt>Display kvm exit reasons and statistics for PID 1273795 and its all threads after sleeping 5 secs:</dt> 
<dd># <b>kvmexit -p 1273795 5 -a</b></dd> 
<dt>Display kvm exit reasons and statistics for PID 1273795 VCPU 0... Hit Ctrl-C to end:</dt> 
<dd># <b>kvmexit -p 1273795 -v 0</b></dd> 
<dt>Display kvm exit reasons and statistics for PID 1273795 VCPU 0 after sleeping 4 secs:</dt> 
<dd># <b>kvmexit -p 1273795 -v 0 4</b></dd> 
<dt>Display kvm exit reasons and statistics for TID 1273819 after sleeping 10 secs:</dt> 
<dd># <b>kvmexit -t 1273819 10</b></dd> 
<dt>Display kvm exit reasons and statistics for TIDS ['1273820', '1273819']... Hit Ctrl-C to end:</dt> 
<dd># <b>kvmexit -T '1273820,1273819'</b></dd>
</dl> <h2>OVERHEAD</h2>
<p>This traces the &quot;kvm_exit&quot; kernel function, records the exit reason and calculates its counts. Contrast with filling more vm-exit reason debug entries, this tool is more easily and flexibly: the bcc python logic could provide nice kernel aggregation and custom output, the bpf in-kernel percpu_array and percpu_cache further improves performance.</p>
<p>The impact of using this tool on the host should be negligible. While this tool is very efficient, it does affect the guest virtual machine itself, the average test results on guest vm are as follows: <br/> | cpu cycles <br/> no TP | 1127 <br/> regular TP | 1277 (13% downgrade) <br/> RAW TP | 1187 (5% downgrade)</p>
<p>Host: echo 1 &gt; /proc/sys/net/core/bpf_jit_enable</p> <h2>SOURCE</h2>
<p>This is from bcc.</p>
<dl> 
 
<dd>https://github.com/iovisor/bcc</dd>
</dl>
<p>Also look in the bcc distribution for a companion _examples.txt file containing example usage, output, and commentary for this tool.</p> <h2>OS</h2>
<p>Linux</p> <h2>STABILITY</h2>
<p>Unstable - in development.</p> <h2>AUTHOR</h2>
<p>Fei Li &lt;lifei.shirley@bytedance.com&gt;</p>
