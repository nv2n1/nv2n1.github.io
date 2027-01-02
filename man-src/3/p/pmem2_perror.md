---
title: "pmem2_perror(3)"
name: "pmem2_perror"
section: "3"
letter: "p"
url: "/docs/linux/man/3-pmem2_perror/"
description: "pmem2_perror() – prints a descriptive error message to stderr"
---

<p><b>pmem2_perror</b>() - prints a descriptive error message to stderr</p> <h2>SYNOPSIS</h2>
<dl> 
 
<dd> <pre>#include &lt;libpmem2.h&gt;
void pmem2_perror(const char *format, ...);
    </pre> </dd>
</dl><h2>DESCRIPTION</h2>
<p>The <b>pmem2_perror</b>() function produces a message on standard error stream describing the last error encountered during library call.</p>
<p><b>pmem2_perror</b>() takes a variable number of arguments. First, the argument string <i>format</i> is printed - similarly to the <b><a href="/docs/linux/man/3-printf/">printf</a></b>(3), followed by a colon and a blank. Then an error message retrieved from the <b>pmem2_errormsg</b>(), and a new-line. To see how the error message is generated, please see <b>pmem2_errormsg</b>(3).</p> <h2>SEE ALSO</h2>
<p><b>libpmem2</b>(7), <b><a href="/docs/linux/man/3-perror/">perror</a></b>(3), <b>pmem2_errormsg</b>(3), <b><a href="/docs/linux/man/3-printf/">printf</a></b>(3) and <b>&lt;https://pmem.io&gt;</b></p>
