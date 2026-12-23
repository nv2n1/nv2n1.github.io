---
title: "proc_kpagecgroup(5)"
name: "proc_kpagecgroup"
section: "5"
letter: "p"
url: "/docs/linux/man/5-proc_kpagecgroup/"
description: "/proc/kpagecgroup – memory cgroups"
---

<p>/proc/kpagecgroup – memory cgroups</p> <h2>DESCRIPTION</h2>
<dl> 
<dt><i>/proc/kpagecgroup</i> (since Linux 4.3)</dt> 
<dd>This file contains a 64-bit inode number of the memory cgroup each page is charged to, indexed by page frame number (see the discussion of <i>/proc/</i>pid<i>/pagemap</i>).</dd>
<dd>The <i>/proc/kpagecgroup</i> file is present only if the <b>CONFIG_MEMCG</b> kernel configuration option is enabled.</dd></dl> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/5-proc/">proc</a></b>(5)</p>
