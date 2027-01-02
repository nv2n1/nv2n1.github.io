---
title: "pfm_strerror(3)"
name: "pfm_strerror"
section: "3"
letter: "p"
url: "/docs/linux/man/3-pfm_strerror/"
description: "pfm_strerror – return constant string describing error code"
---

<p>pfm_strerror – return constant string describing error code</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;perfmon/pfmlib.h&gt;
const char *pfm_strerror(int code);</code></pre><h2>DESCRIPTION</h2>
<p>This function returns a string which describes the libpfm error value in <b>code</b>. The string returned by the call is <b>read-only</b>.</p>
<p>The function must <b>only</b> be used with libpfm calls documented to return specific error codes. The value -1 is not considered a specific error code. Strings and <b>pfm_pmu_t</b> return values cannot be used with this function. Typically <b>NULL</b> is returned in case of error for string values, and <b>PFM_PMU_NONE</b> is returned for <b>pfm_pmu_t</b> values.</p>
<p>The function is also not designed to handle OS system call errors, i.e., errno values.</p>
 <h2>RETURN</h2>
<p>The function returns a pointer to the constant string describing the error code. The string is in English. If code is invalid then a default error message is returned.</p> <h2>ERRORS</h2>
<p>If the error code is invalid, then the function returns a pointer to a string which says &quot;unknown error code&quot;.</p> <h2>AUTHOR</h2>
<p>Stephane Eranian &lt;eranian@gmail.com&gt;</p>
