---
title: "pmigethandle(3)"
name: "pmigethandle"
section: "3"
letter: "p"
url: "/docs/linux/man/3-pmigethandle/"
description: "pmiGetHandle – define a handle for a metric-instance pair"
---

<p><b>pmiGetHandle</b> - define a handle for a metric-instance pair</p> <h2>C SYNOPSIS</h2>
<p><b>#include &lt;pcp/pmapi.h&gt;</b> <br/> #include &lt;pcp/import.h&gt;</p>
<p>int pmiGetHandle(const char *<i>name</i>, const char *<i>instance</i>);</p>
<p>cc ... -lpcp_import -lpcp</p> <h2>Perl SYNOPSIS</h2>
<p><b>use PCP::LogImport;</b></p>
<p>$<i>handle</i> = pmiGetHandle($<i>name</i>, $<i>instance</i>);</p> <h2>Python SYNOPSIS</h2>
<p><b>from pcp import pmi</b></p>
<p><i>handle</i> = log.pmiGetHandle(<i>name</i>, <i>instance</i>)</p> <h2>DESCRIPTION</h2>
<p>As part of the Performance Co-Pilot Log Import API (see <b><a href="/docs/linux/man/3-logimport/">LOGIMPORT</a></b>(3)), <b>pmiGetHandle</b> creates a handle for a given metric and instance. The handle is returned as the value from the <b>pmiGetHandle</b> call and can be used in subsequent calls to <b><a href="/docs/linux/man/3-pmiputvaluehandle/">pmiPutValueHandle</a></b>(3).</p>
<p>The metric's <i>name</i> should match one defined earlier in a call to <b><a href="/docs/linux/man/3-pmiaddmetric/">pmiAddMetric</a></b>(3).</p>
<p>For singular metrics (those defined with an instance domain of <b>PM_INDOM_NULL</b>), the <i>instance</i> should be NULL or an empty string, otherwise <i>instance</i> should match the name of an instance defined earlier in a call to <b><a href="/docs/linux/man/3-pmiaddinstance/">pmiAddInstance</a></b>(3) for the metric's instance domain.</p>
<p>When combined with <b><a href="/docs/linux/man/3-pmiputvaluehandle/">pmiPutValueHandle</a></b>(3), the use of handles provide a performance improvement over the alternative lookup for a metric name and an instance name for each data value that is required for <b><a href="/docs/linux/man/3-pmiputvalue/">pmiPutValue</a></b>(3).</p> <h2>DIAGNOSTICS</h2>
<p>On failure <b>pmiGetHandle</b> returns a negative value that can be turned into an error message by calling <b><a href="/docs/linux/man/3-pmierrstr/">pmiErrStr</a></b>(3).</p> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/3-logimport/">LOGIMPORT</a></b>(3), <b><a href="/docs/linux/man/3-pmiaddinstance/">pmiAddInstance</a></b>(3), <b><a href="/docs/linux/man/3-pmiaddmetric/">pmiAddMetric</a></b>(3), <b><a href="/docs/linux/man/3-pmierrstr/">pmiErrStr</a></b>(3) and <b><a href="/docs/linux/man/3-pmiputvaluehandle/">pmiPutValueHandle</a></b>(3).</p>
