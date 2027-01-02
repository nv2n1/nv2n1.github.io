---
title: "pmem2_errormsg(3)"
name: "pmem2_errormsg"
section: "3"
letter: "p"
url: "/docs/linux/man/3-pmem2_errormsg/"
description: "pmem2_errormsg() – returns last error message"
---

<p><b>pmem2_errormsg</b>() - returns last error message</p> <h2>SYNOPSIS</h2>
<dl> 
 
<dd> <pre>#include &lt;libpmem2.h&gt;
const char *pmem2_errormsg(void);
    </pre> </dd>
</dl><h2>DESCRIPTION</h2>
<p>If an error is detected during the call to a <b>libpmem2</b>(7) function, the application may retrieve an error message describing the reason of the failure from <b>pmem2_errormsg</b>(). The error message buffer is thread-local; errors encountered in one thread do not affect its value in other threads. The buffer is never cleared by any library function; its content is significant only when the return value of the immediately preceding call to a <b>libpmem2</b>(7) function indicated an error. The application must not modify or free the error message string. Subsequent calls to other library functions may modify the previous message.</p> <h2>RETURN VALUE</h2>
<p>The <b>pmem2_errormsg</b>() function returns a pointer to a static buffer containing the last error message logged for the current thread. If <i>errno</i> was set, the error message may include a description of the corresponding error code as returned by <b><a href="/docs/linux/man/3-strerror/">strerror</a></b>(3).</p> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/3-strerror/">strerror</a></b>(3), <b>libpmem2</b>(7) and <b>&lt;https://pmem.io&gt;</b></p>
