---
title: "pmix_finalize(3)"
name: "pmix_finalize"
section: "3"
letter: "p"
url: "/docs/linux/man/3-pmix_finalize/"
description: "PMIx_Finalize – Finalize the PMIx Client"
---

<p>PMIx_Finalize - Finalize the PMIx Client</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;pmix.h&gt;
pmix_status_t PMIx_Finalize(void);</code></pre><h2>DESCRIPTION</h2>
<p>Finalize the PMIx client, closing the connection with the local PMIx server.</p> <h2>RETURN VALUE</h2>
<p>Returns <b>PMIX_SUCCESS</b> on success. On error, a negative value corresponding to a PMIx <b>errno</b> is returned.</p> <h2>ERRORS</h2>
<p>PMIx <b>errno</b> values are defined in <b>pmix_common.h</b>.</p>
<p><b>See also:</b></p> <p><a href="/docs/linux/man/3-pmix_abort/">PMIx_Abort</a>(3), <a href="/docs/linux/man/3-pmix_commit/">PMIx_Commit</a>(3), <a href="/docs/linux/man/3-pmix_init/">PMIx_Init</a>(3), <a href="/docs/linux/man/3-pmix_initialized/">PMIx_Initialized</a>(3), <a href="/docs/linux/man/3-pmix_put/">PMIx_Put</a>(3), <a href="/docs/linux/man/3-pmiaddinstance/">pmiAddInstance</a>(3), <a href="/docs/linux/man/3-pmiaddmetric/">pmiAddMetric</a>(3)</p><h2>Copyright</h2>
<p>2014-2026, OpenPMIx Community</p>
