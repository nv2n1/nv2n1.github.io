---
title: "pmiaddmetric(3)"
name: "pmiaddmetric"
section: "3"
letter: "p"
url: "/docs/linux/man/3-pmiaddmetric/"
description: "pmiAddMetric – add a new metric definition to a LOGIMPORT context"
---

<p><b>pmiAddMetric</b> - add a new metric definition to a LOGIMPORT context</p> <h2>C SYNOPSIS</h2>
<p><b>#include &lt;pcp/pmapi.h&gt;</b> <br/> #include &lt;pcp/import.h&gt;</p>
<p>int pmiAddMetric(const char *<i>name</i>, <br/> pmID <i>pmid</i>, int <i>type</i>, pmInDom <i>indom</i>, int <i>sem</i>, pmUnits <i>units</i>); <br/>
</p>
<p>cc ... -lpcp_import -lpcp</p> <h2>Perl SYNOPSIS</h2>
<p><b>use PCP::LogImport;</b></p>
<p>pmiAddMetric($<i>name</i>, <br/> $<i>pmid</i>, $<i>type</i>, $<i>indom</i>, $<i>sem</i>, $<i>units</i>); <br/>
</p> <h2>Python SYNOPSIS</h2>
<p><b>from pcp import pmi</b></p>
<p>log.pmiAddMetric(<i>name</i>, <br/> <i>pmid</i>, <i>type</i>, <i>indom</i>, <i>sem</i>, <i>units</i>) <br/>
</p> <h2>DESCRIPTION</h2>
<p>As part of the Performance Co-Pilot Log Import API (see <b><a href="/docs/linux/man/3-logimport/">LOGIMPORT</a></b>(3)), <b>pmiAddMetric</b> is used to define a new metric. The metric's <i>name</i> must follow the naming conventions described in <b><a href="/docs/linux/man/1-pcpintro/">PCPIntro</a></b>(1) and should be unique for each LOGIMPORT context.</p>
<p>The other arguments are in effect the fields of a <b>pmDesc</b> structure. Refer to <b><a href="/docs/linux/man/3-pmlookupdesc/">pmLookupDesc</a></b>(3) for a complete description of the values and semantics of the components of this structure, and hence the valid argument values for <b>pmiAddMetric</b>.</p>
<p>The internal identifier for the metric may be given using the <i>pmid</i> argument and must be unique for each LOGIMPORT context. The value for <i>pmid</i> which would typically be constructed using the <b>pmID_build</b> macro, e.g. pmID_build(PMI_DOMAIN, 0, 3) for the fourth metric in first ``cluster'' of metrics in the Performance Metrics Domain PMI_DOMAIN (which is the default for all meta data created by the LOGIMPORT library). Alternatively, <i>pmid</i> may be <b>PM_IN_NULL</b> and <b>pmiAddMetric</b> will assign a unique <i>pmid</i> (although this means the <i>pmid</i> remains opaque and the application must use <b><a href="/docs/linux/man/3-pmiputvalue/">pmiPutValue</a></b>(3) or <b><a href="/docs/linux/man/3-pmiputvaluehandle/">pmiPutValueHandle</a></b>(3) and cannot use <b><a href="/docs/linux/man/3-pmiputresult/">pmiPutResult</a></b>(3) to add data values to the PCP archive).</p>
<p><i>type</i> defines the data type of the metric and must be one of the <b>PM_TYPE_...</b> values defined in <b>&lt;pcp/import.h&gt;</b>.</p>
<p>The instance domain for the metric is defined by <i>indom</i> and may be <b>PM_INDOM_NULL</b> for a metric with a singular value, else the value for <i>indom</i> would normally be constructed using the <b>pmInDom_build</b> macro, e.g. pmInDom_build(LOGIMPORT,0) for the first instance domain in the Performance Metrics Domain LOGIMPORT (which is the default for all meta data created by the LOGIMPORT library). Multiple metrics can share the same instance domain if they have values for a similar (or more usually, identical) set of instances.</p>
<p>The semantics of the metric (counter, instantaneous value, etc.) is specified by the <i>sem</i> argument which would normally be the result of a call to the convenience constructor methods <b>pmiUnits</b>(3) or <b>pmiExtraUnits</b>(3)</p> <h2>DIAGNOSTICS</h2>
<p><b>pmiAddMetric</b> returns zero on success else a negative value that can be turned into an error message by calling <b><a href="/docs/linux/man/3-pmierrstr/">pmiErrStr</a></b>(3).</p> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/1-pcpintro/">PCPIntro</a></b>(1), <b><a href="/docs/linux/man/3-logimport/">LOGIMPORT</a></b>(3), <b><a href="/docs/linux/man/3-pmapi/">PMAPI</a></b>(3), <b><a href="/docs/linux/man/3-pmlookupdesc/">pmLookupDesc</a></b>(3), <b><a href="/docs/linux/man/3-pmierrstr/">pmiErrStr</a></b>(3), <b>pmiExtraUnits</b>(3), <b>pmiPutLabel</b>(3), <b><a href="/docs/linux/man/3-pmiputresult/">pmiPutResult</a></b>(3), <b>pmiPutText</b>(3), <b><a href="/docs/linux/man/3-pmiputvalue/">pmiPutValue</a></b>(3), <b><a href="/docs/linux/man/3-pmiputvaluehandle/">pmiPutValueHandle</a></b>(3) and <b>pmiUnits</b>(3).</p>
