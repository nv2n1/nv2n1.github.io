---
title: "pmix_abort(3)"
name: "pmix_abort"
section: "3"
letter: "p"
url: "/docs/linux/man/3-pmix_abort/"
description: "PMIx_Abort – Abort the specified processes"
---

<p>PMIx_Abort - Abort the specified processes</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;pmix.h&gt;
pmix_status_t PMIx_Abort(int status, const char msg[],
                         pmix_proc_t procs[], size_t nprocs);</code></pre><h2>ARGUMENTS</h2> <ul> <li><b>status</b>: Status value to be returned. A value of zero is permitted by PMIx, but may not be returned by some resource managers.</li> <li><b>msg</b>: A string message to be displayed.</li> <li><b>procs</b>: An array of <b>pmix_proc_t</b> structures defining the processes to be aborted. A NULL for the proc array indicates that all processes in the caller’s namespace are to be aborted. A wildcard value for the rank in any structure indicates that all processes in that namespace are to be aborted.</li> <li><b>nprocs</b>: Number of <b>pmix_proc_t</b> structures in the <b>procs</b> array.</li>
</ul><h2>DESCRIPTION</h2>
<p>Request that the provided array of procs be aborted, returning the provided status and printing the provided message. A NULL for the <b>procs</b> array indicates that all processes in the caller’s namespace are to be aborted.</p>
<p>The response to this request is somewhat dependent on the specific resource manager and its configuration (e.g., some resource managers will not abort the application if the provided status is zero unless specifically configured to do so), and thus lies outside the control of PMIx itself. However, the client will inform the RM of the request that the application be aborted, regardless of the value of the provided status.</p>
<p>Passing a NULL <b>msg</b> parameter is allowed. Note that race conditions caused by multiple processes calling <b>PMIx_Abort</b> are left to the server implementation to resolve with regard to which status is returned and what messages (if any) are printed.</p> <h2>RETURN VALUE</h2>
<p>Returns <b>PMIX_SUCCESS</b> on success. On error, a negative value corresponding to a PMIx <b>errno</b> is returned.</p> <h2>ERRORS</h2>
<p>PMIx errno values are defined in <b>pmix_common.h</b>.</p>
<p><b>See also:</b></p> <p><a href="/docs/linux/man/3-pmix_commit/">PMIx_Commit</a>(3), <a href="/docs/linux/man/3-pmix_finalize/">PMIx_Finalize</a>(3), <a href="/docs/linux/man/3-pmix_init/">PMIx_Init</a>(3), <a href="/docs/linux/man/3-pmix_initialized/">PMIx_Initialized</a>(3), <a href="/docs/linux/man/3-pmix_put/">PMIx_Put</a>(3), <a href="/docs/linux/man/3-pmiaddinstance/">pmiAddInstance</a>(3), <a href="/docs/linux/man/3-pmiaddmetric/">pmiAddMetric</a>(3)</p><h2>Copyright</h2>
<p>2014-2026, OpenPMIx Community</p>
