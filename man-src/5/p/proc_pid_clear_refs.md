---
title: "proc_pid_clear_refs(5)"
name: "proc_pid_clear_refs"
section: "5"
letter: "p"
url: "/docs/linux/man/5-proc_pid_clear_refs/"
description: "/proc/pid/clear_refs – reset the PG_Referenced and ACCESSED/YOUNG bits"
---

<p>/proc/pid/clear_refs – reset the PG_Referenced and ACCESSED/YOUNG bits</p> <h2>DESCRIPTION</h2>
<dl> 
<dt><i>/proc/</i>pid<i>/clear_refs</i> (since Linux 2.6.22)</dt> 

<dd>This is a write-only file, writable only by owner of the process.</dd> 
 
<dd>The following values may be written to the file:</dd></dl> <dl> 
<dt>1 (since Linux 2.6.22)</dt> 
<dd>Reset the PG_Referenced and ACCESSED/YOUNG bits for all the pages associated with the process. (Before Linux 2.6.32, writing any nonzero value to this file had this effect.)</dd> 
<dt>2 (since Linux 2.6.32)</dt> 
<dd>Reset the PG_Referenced and ACCESSED/YOUNG bits for all anonymous pages associated with the process.</dd> 
<dt>3 (since Linux 2.6.32)</dt> 
<dd>Reset the PG_Referenced and ACCESSED/YOUNG bits for all file-mapped pages associated with the process.</dd>
<dd>Clearing the PG_Referenced and ACCESSED/YOUNG bits provides a method to measure approximately how much memory a process is using. One first inspects the values in the &quot;Referenced&quot; fields for the VMAs shown in <i>/proc/</i>pid<i>/smaps</i> to get an idea of the memory footprint of the process. One then clears the PG_Referenced and ACCESSED/YOUNG bits and, after some measured time interval, once again inspects the values in the &quot;Referenced&quot; fields to get an idea of the change in memory footprint of the process during the measured interval. If one is interested only in inspecting the selected mapping types, then the value 2 or 3 can be used instead of 1.</dd> 
 
<dd>Further values can be written to affect different properties:</dd></dl> <dl> 
<dt>4 (since Linux 3.11)</dt> 
<dd>Clear the soft-dirty bit for all the pages associated with the process. This is used (in conjunction with <i>/proc/</i>pid<i>/pagemap</i>) by the check-point restore system to discover which pages of a process have been dirtied since the file <i>/proc/</i>pid<i>/clear_refs</i> was written to.</dd> 
<dt>5 (since Linux 4.0)</dt> 
<dd>Reset the peak resident set size (&quot;high water mark&quot;) to the process's current resident set size value.</dd>
<dd>Writing any value to <i>/proc/</i>pid<i>/clear_refs</i> other than those listed above has no effect.</dd> 
 
<dd>The <i>/proc/</i>pid<i>/clear_refs</i> file is present only if the <b>CONFIG_PROC_PAGE_MONITOR</b> kernel configuration option is enabled.</dd></dl> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/5-proc/">proc</a></b>(5)</p>
