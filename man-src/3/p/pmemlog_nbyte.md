---
title: "pmemlog_nbyte(3)"
name: "pmemlog_nbyte"
section: "3"
letter: "p"
url: "/docs/linux/man/3-pmemlog_nbyte/"
description: "pmemlog_nbyte()(DEPRECATED) – checks the amount of usable space in the log pool."
---

<p><b>pmemlog_nbyte</b>()(DEPRECATED) - checks the amount of usable space in the log pool.</p> <h2>SYNOPSIS</h2>
<dl> 
 
<dd> <pre>#include &lt;libpmemlog.h&gt;
size_t pmemlog_nbyte(PMEMlogpool *plp);
    </pre> </dd>
</dl><h2>DESCRIPTION</h2>
<p>The <b>pmemlog_nbyte</b>() function checks the amount of usable space in the log <i>plp</i>. This function may be used on a log to determine how much usable space is available after <b>libpmemlog</b>(7) has added its metadata to the memory pool.</p> <h2>RETURN VALUE</h2>
<p>The <b>pmemlog_nbyte</b>() function returns the amount of usable space in the log <i>plp</i>.</p> <h2>SEE ALSO</h2>
<p><b>libpmemlog</b>(7) and <b>&lt;https://pmem.io&gt;</b></p>
