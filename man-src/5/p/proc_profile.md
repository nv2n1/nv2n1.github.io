---
title: "proc_profile(5)"
name: "proc_profile"
section: "5"
letter: "p"
url: "/docs/linux/man/5-proc_profile/"
description: "/proc/profile – kernel profiling"
---

<p>/proc/profile – kernel profiling</p> <h2>DESCRIPTION</h2>
<dl> 
<dt><i>/proc/profile</i> (since Linux 2.4)</dt> 
<dd>This file is present only if the kernel was booted with the <i>profile=1</i> command-line option. It exposes kernel profiling information in a binary format for use by <b><a href="/docs/linux/man/1-readprofile/">readprofile</a></b>(1). Writing (e.g., an empty string) to this file resets the profiling counters; on some architectures, writing a binary integer &quot;profiling multiplier&quot; of size <i>sizeof(int)</i> sets the profiling interrupt frequency.</dd>
</dl> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/5-proc/">proc</a></b>(5)</p>
