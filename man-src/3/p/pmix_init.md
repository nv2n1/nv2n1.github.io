---
title: "pmix_init(3)"
name: "pmix_init"
section: "3"
letter: "p"
url: "/docs/linux/man/3-pmix_init/"
description: "PMIx_Init – Initialize the PMIx Client"
---

<p>PMIx_Init - Initialize the PMIx Client</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;pmix.h&gt;
pmix_status_t PMIx_Init(pmix_proc_t *proc);</code></pre><h2>ARGUMENTS</h2> <dl> 
<dt>•</dt> 
<dd><b>proc</b>: Pointer to a <b>pmix_proc_t</b> object in which the client’s namespace and rank are to be returned.</dd>
</dl><h2>DESCRIPTION</h2>
<p>Initialize the PMIx client, returning the process identifier assigned to this client’s application in the provided <b>pmix_proc_t</b> struct. Passing a parameter of NULL for this parameter is allowed if the user wishes solely to initialize the PMIx system and does not require return of the identifier at that time.</p>
<p>When called, the PMIx client will check for the required connection information of the local PMIx server and will establish the connection. If the information is not found, or the server connection fails, then an appropriate error constant will be returned.</p>
<p>If successful, the function will return <b>PMIX_SUCCESS</b> and will fill the provided structure with the server-assigned namespace and rank of the process within the application.</p>
<p>Note that the PMIx client library is referenced counted, and so multiple calls to <b>PMIx_Init</b> are allowed. Thus, one way to obtain the namespace and rank of the process is to simply call <b>PMIx_Init</b> with a non-NULL parameter.</p> <h2>RETURN VALUE</h2>
<p>Returns <b>PMIX_SUCCESS</b> on success. On error, a negative value corresponding to a PMIx <b>errno</b> is returned.</p> <h2>ERRORS</h2>
<p>PMIx <b>errno</b> values are defined in <b>pmix_common.h</b>.</p>
<p><b>See also:</b></p> <p><a href="/docs/linux/man/3-pmix_initialized/">PMIx_Initialized</a>(3), <a href="/docs/linux/man/3-pmix_abort/">PMIx_Abort</a>(3), <a href="/docs/linux/man/3-pmix_commit/">PMIx_Commit</a>(3), <a href="/docs/linux/man/3-pmix_finalize/">PMIx_Finalize</a>(3), <a href="/docs/linux/man/3-pmix_put/">PMIx_Put</a>(3), <a href="/docs/linux/man/3-pmiaddinstance/">pmiAddInstance</a>(3), <a href="/docs/linux/man/3-pmiaddmetric/">pmiAddMetric</a>(3)</p><h2>Copyright</h2>
<p>2014-2026, OpenPMIx Community</p>
