---
title: "proc_kpagecount(5)"
name: "proc_kpagecount"
section: "5"
letter: "p"
url: "/docs/linux/man/5-proc_kpagecount/"
description: "/proc/kpagecount – count of mappings of physical pages"
---

<p>/proc/kpagecount – count of mappings of physical pages</p> <h2>DESCRIPTION</h2>
<dl> 
<dt><i>/proc/kpagecount</i> (since Linux 2.6.25)</dt> 
<dd>This file contains a 64-bit count of the number of times each physical page frame is mapped, indexed by page frame number (see the discussion of <i>/proc/</i>pid<i>/pagemap</i>).</dd>
<dd>The <i>/proc/kpagecount</i> file is present only if the <b>CONFIG_PROC_PAGE_MONITOR</b> kernel configuration option is enabled.</dd></dl> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/5-proc/">proc</a></b>(5)</p>
