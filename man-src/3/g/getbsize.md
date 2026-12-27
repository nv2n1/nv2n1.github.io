---
title: "getbsize(3)"
name: "getbsize"
section: "3"
letter: "g"
url: "/docs/linux/man/3-getbsize/"
description: "getbsize – get preferred block size"
---

<p><code>getbsize</code> – get preferred block size</p> <h2>LIBRARY</h2>
<p>library “libbsd”</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;stdlib.h&gt; (See libbsd(7) for include usage.)
char *
getbsize(int *headerlenp, long *blocksizep);</code></pre><h2>DESCRIPTION</h2>
<p>The <code>getbsize</code>() function returns a preferred block size for reporting by system utilities <a href="/docs/linux/man/1-df/">df</a>(1), <a href="/docs/linux/man/1-du/">du</a>(1), <a href="/docs/linux/man/1-ls/">ls</a>(1) and systat(1), based on the value of the <code>BLOCKSIZE</code> environment variable. <code>BLOCKSIZE</code> may be specified directly in bytes, or in multiples of a kilobyte by specifying a number followed by ``K'' or ``k'', in multiples of a megabyte by specifying a number followed by ``M'' or ``m'' or in multiples of a gigabyte by specifying a number followed by ``G'' or ``g''. Multiples must be integers.</p>
<p>Valid values of <code>BLOCKSIZE</code> are 512 bytes to 1 gigabyte. Sizes less than 512 bytes are rounded up to 512 bytes, and sizes greater than 1 GB are rounded down to 1 GB. In each case <code>getbsize</code>() produces a warning message.</p>
<p>The <code>getbsize</code>() function returns a pointer to a null-terminated string describing the block size, something like “1K-blocks”. The memory referenced by <var>headerlenp</var> is filled in with the length of the string (not including the terminating null). The memory referenced by <var>blocksizep</var> is filled in with block size, in bytes.</p> <h2>SEE ALSO</h2>
<p><a href="/docs/linux/man/1-df/">df</a>(1), <a href="/docs/linux/man/1-du/">du</a>(1), <a href="/docs/linux/man/1-ls/">ls</a>(1), systat(1), <a href="/docs/linux/man/7-environ/">environ</a>(7)</p> <h2>HISTORY</h2>
<p>The <code>getbsize</code>() function first appeared in 4.4BSD.</p>
