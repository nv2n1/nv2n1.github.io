---
title: "proc_pid_smaps(5)"
name: "proc_pid_smaps"
section: "5"
letter: "p"
url: "/docs/linux/man/5-proc_pid_smaps/"
description: "/proc/pid/smaps – XXX: What does 's' in \"smaps\" stand for?"
---

<p>/proc/pid/smaps – XXX: What does 's' in &quot;smaps&quot; stand for?</p> <h2>DESCRIPTION</h2>
<dl> 
<dt><i>/proc/</i>pid<i>/smaps</i> (since Linux 2.6.14)</dt> 
<dd>This file shows memory consumption for each of the process's mappings. (The <b><a href="/docs/linux/man/1-pmap/">pmap</a></b>(1) command displays similar information, in a form that may be easier for parsing.) For each mapping there is a series of lines such as the following:</dd>
<dd><pre>00400000-0048a000 r-xp 00000000 fd:03 960637       /bin/bash
Size:                552 kB
Rss:                 460 kB
Pss:                 100 kB
Shared_Clean:        452 kB
Shared_Dirty:          0 kB
Private_Clean:         8 kB
Private_Dirty:         0 kB
Referenced:          460 kB
Anonymous:             0 kB
AnonHugePages:         0 kB
ShmemHugePages:        0 kB
ShmemPmdMapped:        0 kB
Swap:                  0 kB
KernelPageSize:        4 kB
MMUPageSize:           4 kB
Locked:                0 kB
ProtectionKey:         0
VmFlags: rd ex mr mw me dw
    </pre> </dd> 
 
<dd>The first of these lines shows the same information as is displayed for the mapping in <i>/proc/</i>pid<i>/maps</i>. The following lines show the size of the mapping, the amount of the mapping that is currently resident in RAM (&quot;Rss&quot;), the process's proportional share of this mapping (&quot;Pss&quot;), the number of clean and dirty shared pages in the mapping, and the number of clean and dirty private pages in the mapping. &quot;Referenced&quot; indicates the amount of memory currently marked as referenced or accessed. &quot;Anonymous&quot; shows the amount of memory that does not belong to any file. &quot;Swap&quot; shows how much would-be-anonymous memory is also used, but out on swap.</dd> 
 
<dd>The &quot;KernelPageSize&quot; line (available since Linux 2.6.29) is the page size used by the kernel to back the virtual memory area. This matches the size used by the MMU in the majority of cases. However, one counter-example occurs on PPC64 kernels whereby a kernel using 64 kB as a base page size may still use 4 kB pages for the MMU on older processors. To distinguish the two attributes, the &quot;MMUPageSize&quot; line (also available since Linux 2.6.29) reports the page size used by the MMU.</dd> 
 
<dd>The &quot;Locked&quot; indicates whether the mapping is locked in memory or not.</dd> 
 
<dd>The &quot;ProtectionKey&quot; line (available since Linux 4.9, on x86 only) contains the memory protection key (see <b><a href="/docs/linux/man/7-pkeys/">pkeys</a></b>(7)) associated with the virtual memory area. This entry is present only if the kernel was built with the <b>CONFIG_X86_INTEL_MEMORY_PROTECTION_KEYS</b> configuration option (since Linux 4.6).</dd> 
 
<dd>The &quot;VmFlags&quot; line (available since Linux 3.8) represents the kernel flags associated with the virtual memory area, encoded using the following two-letter codes:</dd><dd> <table> <tr> <td>rd</td> <td>readable</td> </tr> <tr> <td>wr</td> <td>writable</td> </tr> <tr> <td>ex</td> <td>executable</td> </tr> <tr> <td>sh</td> <td>shared</td> </tr> <tr> <td>mr</td> <td>may read</td> </tr> <tr> <td>mw</td> <td>may write</td> </tr> <tr> <td>me</td> <td>may execute</td> </tr> <tr> <td>ms</td> <td>may share</td> </tr> <tr> <td>gd</td> <td>stack segment grows down</td> </tr> <tr> <td>pf</td> <td>pure PFN range</td> </tr> <tr> <td>dw</td> <td>disabled write to the mapped file</td> </tr> <tr> <td>lo</td> <td>pages are locked in memory</td> </tr> <tr> <td>io</td> <td>memory mapped I/O area</td> </tr> <tr> <td>sr</td> <td>sequential read advise provided</td> </tr> <tr> <td>rr</td> <td>random read advise provided</td> </tr> <tr> <td>dc</td> <td>do not copy area on fork</td> </tr> <tr> <td>de</td> <td>do not expand area on remapping</td> </tr> <tr> <td>ac</td> <td>area is accountable</td> </tr> <tr> <td>nr</td> <td>swap space is not reserved for the area</td> </tr> <tr> <td>ht</td> <td>area uses huge tlb pages</td> </tr> <tr> <td>sf</td> <td>perform synchronous page faults (since Linux 4.15)</td> </tr> <tr> <td>nl</td> <td>non-linear mapping (removed in Linux 4.0)</td> </tr> <tr> <td>ar</td> <td>architecture specific flag</td> </tr> <tr> <td>wf</td> <td>wipe on fork (since Linux 4.14)</td> </tr> <tr> <td>dd</td> <td>do not include area into core dump</td> </tr> <tr> <td>sd</td> <td>soft-dirty flag (since Linux 3.13)</td> </tr> <tr> <td>mm</td> <td>mixed map area</td> </tr> <tr> <td>hg</td> <td>huge page advise flag</td> </tr> <tr> <td>nh</td> <td>no-huge page advise flag</td> </tr> <tr> <td>mg</td> <td>mergeable advise flag</td> </tr> <tr> <td>um</td> <td>userfaultfd missing pages tracking (since Linux 4.3)</td> </tr> <tr> <td>uw</td> <td>userfaultfd wprotect pages tracking (since Linux 4.3)</td> </tr> </table> </dd>
<dd>The <i>/proc/</i>pid<i>/smaps</i> file is present only if the <b>CONFIG_PROC_PAGE_MONITOR</b> kernel configuration option is enabled.</dd></dl> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/5-proc/">proc</a></b>(5)</p>
