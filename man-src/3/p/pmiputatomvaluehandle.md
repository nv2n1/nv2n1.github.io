---
title: "pmiPutAtomValueHandle(3)"
name: "pmiputatomvaluehandle"
section: "3"
letter: "p"
url: "/docs/linux/man/3-pmiputatomvaluehandle/"
description: "pmiPutAtomValueHandle, pmiPutValueHandle – add a value for a metric-instance pair via a handle"
---

<p><b>pmiPutAtomValueHandle</b>, <b>pmiPutValueHandle</b> - add a value for a metric-instance pair via a handle</p> <h2>C SYNOPSIS</h2>
<p><b>#include &lt;pcp/pmapi.h&gt;</b> <br/> #include &lt;pcp/import.h&gt;</p>
<p>int pmiPutAtomValueHandle(int <i>handle</i>, pmAtomValue *<i>atom</i>); <br/> int pmiPutValueHandle(int <i>handle</i>, const char *<i>value</i>);</p>
<p>cc ... -lpcp_import -lpcp</p> <h2>Perl SYNOPSIS</h2>
<p><b>use PCP::LogImport;</b></p>
<p>pmiPutValueHandle($<i>handle</i>, $<i>value</i>);</p> <h2>Python SYNOPSIS</h2>
<p><b>from pcp import pmi</b></p>
<p>log.pmiPutValueHandle(<i>handle</i>, <i>value</i>)</p> <h2>DESCRIPTION</h2>
<p>As part of the Performance Co-Pilot Log Import API (see <b><a href="/docs/linux/man/3-logimport/">LOGIMPORT</a></b>(3)), <b>pmiPutAtomValueHandle</b> and <b>pmiPutValueHandle</b> add a single value to the current output record for a given metric and instance, using the <i>handle</i> defined by an earlier call to <b><a href="/docs/linux/man/3-pmigethandle/">pmiGetHandle</a></b>(3).</p>
<p>With <b>pmiPutAtomValueHandle</b> the <i>atom</i> passes the binary value directly using a union of types.</p>
<p>In the case of <b>pmiPutValueHandle</b> the <i>value</i> should be in a format consistent with the metric's type as defined in the call to <b><a href="/docs/linux/man/3-pmiaddmetric/">pmiAddMetric</a></b>(3).</p>
<p>No data will be written until <b><a href="/docs/linux/man/3-pmiwrite/">pmiWrite</a></b>(3) is called, so multiple calls to <b>pmiPutAtomValueHandle</b>, <b>pmiPutValueHandle</b> or <b><a href="/docs/linux/man/3-pmiputvalue/">pmiPutValue</a></b>(3) are typically used to accumulate data values for several metric-instance pairs before calling <b><a href="/docs/linux/man/3-pmiwrite/">pmiWrite</a></b>(3).</p> <h2>DIAGNOSTICS</h2>
<p><b>pmiPutAtomValueHandle</b> and <b>pmiPutValueHandle</b> return zero on success else a negative value that can be turned into an error message by calling <b><a href="/docs/linux/man/3-pmierrstr/">pmiErrStr</a></b>(3).</p> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/3-logimport/">LOGIMPORT</a></b>(3), <b><a href="/docs/linux/man/3-pmierrstr/">pmiErrStr</a></b>(3), <b><a href="/docs/linux/man/3-pmigethandle/">pmiGetHandle</a></b>(3), <b><a href="/docs/linux/man/3-pmiputresult/">pmiPutResult</a></b>(3), <b><a href="/docs/linux/man/3-pmiputvalue/">pmiPutValue</a></b>(3), <b>pmiPutText</b>(3), <b>pmiPutLabel</b>(3) and <b><a href="/docs/linux/man/3-pmiwrite/">pmiWrite</a></b>(3).</p>
