---
title: "pmemlog_rewind(3)"
name: "pmemlog_rewind"
section: "3"
letter: "p"
url: "/docs/linux/man/3-pmemlog_rewind/"
description: "pmemlog_tell()(DEPRECATED), pmemlog_rewind()(DEPRECATED), pmemlog_walk()(DEPRECATED) – checks current write point for the log or walks through the log"
---

<p><b>pmemlog_tell</b>()(DEPRECATED), <b>pmemlog_rewind</b>()(DEPRECATED), <b>pmemlog_walk</b>()(DEPRECATED) - checks current write point for the log or walks through the log</p> <h2>SYNOPSIS</h2>
<dl> 
 
<dd> <pre>#include &lt;libpmemlog.h&gt;
long long pmemlog_tell(PMEMlogpool *plp);
void pmemlog_rewind(PMEMlogpool *plp);
void pmemlog_walk(PMEMlogpool *plp, size_t chunksize,
    int (*process_chunk)(const void *buf, size_t len, void *arg),
    void *arg);
    </pre> </dd>
</dl><h2>DESCRIPTION</h2>
<p>The <b>pmemlog_tell</b>() function returns the current write point for the log, expressed as a byte offset into the usable log space in the memory pool. This offset starts off as zero on a newly-created log, and is incremented by each successful append operation. This function can be used to determine how much data is currently in the log.</p>
<p>The <b>pmemlog_rewind</b>() function resets the current write point for the log to zero. After this call, the next append adds to the beginning of the log.</p>
<p>The <b>pmemlog_walk</b>() function walks through the log <i>plp</i>, from beginning to end, calling the callback function <i>process_chunk</i> for each <i>chunksize</i> block of data found. The argument <i>arg</i> is also passed to the callback to help avoid the need for global state. The <i>chunksize</i> argument is useful for logs with fixed-length records and may be specified as 0 to cause a single call to the callback with the entire log contents passed as the <i>buf</i> argument. The <i>len</i> argument tells the <i>process_chunk</i> function how much data <i>buf</i> is holding. The callback function should return 1 if <b>pmemlog_walk</b>() should continue walking through the log, or 0 to terminate the walk. The callback function is called while holding <b>libpmemlog</b>(7) internal locks that make calls atomic, so the callback function must not try to append to the log itself or deadlock will occur.</p> <h2>RETURN VALUE</h2>
<p>On success, <b>pmemlog_tell</b>() returns the current write point for the log. On error, it returns -1 and sets <i>errno</i> appropriately.</p>
<p>The <b>pmemlog_rewind</b>() and <b>pmemlog_walk</b>() functions return no value.</p> <h2>SEE ALSO</h2>
<p><b>libpmemlog</b>(7) and <b>&lt;https://pmem.io&gt;</b></p>
