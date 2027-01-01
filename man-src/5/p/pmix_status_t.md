---
title: "pmix_status_t(5)"
name: "pmix_status_t"
section: "5"
letter: "p"
url: "/docs/linux/man/5-pmix_status_t/"
description: "pmix_status_t – An int compatible value for return status codes."
---

<p><i>pmix_status_t</i> – An <i>int</i> compatible value for return status codes.</p> <h2>SYNTAX</h2> <h3>C Syntax</h3> 
<pre>#include &lt;pmix_common.h&gt;
typedef int pmix_status_t;
</pre>
<h3>Python Syntax</h3> 
<pre>from pmix import *
foo = PMIxStatus.status
</pre>
<p>where <b>status</b> is a PMIx-defined status code (e.g., <b>PMIX_SUCCESS</b>)</p> <h2>DESCRIPTION</h2>
<p>PMIx return values other than <b>PMIX_SUCCESS</b> are required to always be negative. The return status value for a successful operation is <b>PMIX_SUCCESS</b>, which must have an integer value of 0.</p> <h2>ERRORS</h2>
<p>PMIx <b>errno</b> values are defined in <b>pmix_common.h</b>.</p>
<p><b>See also:</b></p> <p><a href="/docs/linux/man/3-pmix_initialized/">PMIx_Initialized</a>(3), <a href="/docs/linux/man/3-pmix_abort/">PMIx_Abort</a>(3), <a href="/docs/linux/man/3-pmix_commit/">PMIx_Commit</a>(3), <a href="/docs/linux/man/3-pmix_finalize/">PMIx_Finalize</a>(3), <a href="/docs/linux/man/3-pmix_put/">PMIx_Put</a>(3), <a href="/docs/linux/man/3-pmiaddinstance/">pmiAddInstance</a>(3), <a href="/docs/linux/man/3-pmiaddmetric/">pmiAddMetric</a>(3)</p><h2>Copyright</h2>
<p>2014-2026, OpenPMIx Community</p>
