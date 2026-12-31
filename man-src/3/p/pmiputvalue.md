---
title: "pmiputvalue(3)"
name: "pmiputvalue"
section: "3"
letter: "p"
url: "/docs/linux/man/3-pmiputvalue/"
description: "pmiPutValue – add a value for a metric-instance pair"
---

<p><b>pmiPutValue</b> - add a value for a metric-instance pair</p> <h2>C SYNOPSIS</h2>
<p><b>#include &lt;pcp/pmapi.h&gt;</b> <br/> #include &lt;pcp/import.h&gt;</p>
<p>int pmiPutValue(const char *<i>name</i>, <br/> const char *<i>instance</i>, const char *<i>value</i>); <br/>
</p>
<p>cc ... -lpcp_import -lpcp</p> <h2>Perl SYNOPSIS</h2>
<p><b>use PCP::LogImport;</b></p>
<p>pmiPutValue($<i>name</i>, $<i>instance</i>, $<i>value</i>);</p> <h2>Python SYNOPSIS</h2>
<p><b>from pcp import pmi</b></p>
<p>log.pmiPutValue(<i>name</i>, <i>instance</i>, <i>value</i>)</p> <h2>DESCRIPTION</h2>
<p>As part of the Performance Co-Pilot Log Import API (see <b><a href="/docs/linux/man/3-logimport/">LOGIMPORT</a></b>(3)), <b>pmiPutValue</b> adds a single value to the current output record for a given metric and instance.</p>
<p>The metric's <i>name</i> should match one defined earlier in a call to <b><a href="/docs/linux/man/3-pmiaddmetric/">pmiAddMetric</a></b>(3).</p>
<p>For singular metrics (those defined with an instance domain of <b>PM_INDOM_NULL</b>), the <i>instance</i> should be NULL or an empty string, otherwise <i>instance</i> should match the name of an instance defined earlier in a call to <b><a href="/docs/linux/man/3-pmiaddinstance/">pmiAddInstance</a></b>(3) for the metric's instance domain.</p>
<p>The <i>value</i> should be in a format consistent with the metric's type as defined in the call to <b><a href="/docs/linux/man/3-pmiaddmetric/">pmiAddMetric</a></b>(3).</p>
<p>No data will be written until <b><a href="/docs/linux/man/3-pmiwrite/">pmiWrite</a></b>(3) is called, so multiple calls to <b>pmiPutValue</b> or <b><a href="/docs/linux/man/3-pmiputvaluehandle/">pmiPutValueHandle</a></b>(3) are typically used to accumulate data values for several metric-instance pairs before calling <b><a href="/docs/linux/man/3-pmiwrite/">pmiWrite</a></b>(3).</p> <h2>DIAGNOSTICS</h2>
<p><b>pmiPutValue</b> returns zero on success else a negative value that can be turned into an error message by calling <b><a href="/docs/linux/man/3-pmierrstr/">pmiErrStr</a></b>(3).</p> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/3-logimport/">LOGIMPORT</a></b>(3), <b><a href="/docs/linux/man/3-pmiaddinstance/">pmiAddInstance</a></b>(3), <b><a href="/docs/linux/man/3-pmiaddmetric/">pmiAddMetric</a></b>(3), <b><a href="/docs/linux/man/3-pmierrstr/">pmiErrStr</a></b>(3), <b><a href="/docs/linux/man/3-pmiputresult/">pmiPutResult</a></b>(3), <b><a href="/docs/linux/man/3-pmiputvaluehandle/">pmiPutValueHandle</a></b>(3), <b>pmiPutText</b>(3), <b>pmiPutLabel</b>(3) and <b><a href="/docs/linux/man/3-pmiwrite/">pmiWrite</a></b>(3).</p>
