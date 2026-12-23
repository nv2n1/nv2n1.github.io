---
title: "proc_pid_statm(5)"
name: "proc_pid_statm"
section: "5"
letter: "p"
url: "/docs/linux/man/5-proc_pid_statm/"
description: "/proc/pid/statm – memory usage information"
---

<p>/proc/pid/statm – memory usage information</p> <h2>DESCRIPTION</h2>
<dl> 
<dt><i>/proc/</i>pid<i>/statm</i></dt> 
<dd>Provides information about memory usage, measured in pages. The columns are:</dd>
<dd><pre>size       (1) total program size
           (same as VmSize in <i>/proc/</i>pid<i>/status</i>)
resident   (2) resident set size
           (inaccurate; same as VmRSS in <i>/proc/</i>pid<i>/status</i>)
shared     (3) number of resident shared pages
           (i.e., backed by a file)
           (inaccurate; same as RssFile+RssShmem in
           <i>/proc/</i>pid<i>/status</i>)
text       (4) text (code)
lib        (5) library (unused since Linux 2.6; always 0)
data       (6) data + stack
dt         (7) dirty pages (unused since Linux 2.6; always 0)
    </pre> </dd> 
 
<dd>Some of these values are inaccurate because of a kernel-internal scalability optimization. If accurate values are required, use <i>/proc/</i>pid<i>/smaps</i> or <i>/proc/</i>pid<i>/smaps_rollup</i> instead, which are much slower but provide accurate, detailed information.</dd></dl> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/5-proc/">proc</a></b>(5), <b>proc_pid_status</b>(5)</p>
