---
title: "pmiPutLabel(3)"
name: "pmiputlabel"
section: "3"
letter: "p"
url: "/docs/linux/man/3-pmiputlabel/"
description: "pmiPutLabel – add labels to the output archive"
---

<p><b>pmiPutLabel</b> - add labels to the output archive</p> <h2>C SYNOPSIS</h2>
<p><b>#include &lt;pcp/pmapi.h&gt;</b> <br/> #include &lt;pcp/import.h&gt;</p>
<p>int pmiPutLabel(unsigned int <i>type</i>, <br/> unsigned int <i>id</i>, unsigned int <i>instance</i>, const char *<i>name</i>, const char *<i>value</i>); <br/>
</p>
<p>cc ... -lpcp_import -lpcp</p> <h2>Perl SYNOPSIS</h2>
<p><b>use PCP::LogImport;</b></p>
<p>pmiPutLabel($<i>type</i>, <br/> $<i>id</i>, $<i>instance</i>, $<i>name</i>, $<i>value</i>); <br/>
</p> <h2>Python SYNOPSIS</h2>
<p><b>from pcp import pmi</b></p>
<p>log.pmiPutLabel(<i>type</i>, <br/> <i>id</i>, <i>instance</i>, <i>name</i>, <i>value</i>) <br/>
</p> <h2>DESCRIPTION</h2>
<p>As part of the Performance Co-Pilot Log Import API (see <b><a href="/docs/linux/man/3-logimport/">LOGIMPORT</a></b>(3)), <b>pmiPutLabel</b> adds a label for the global context or for a given domain, cluster, item, instance domain or instance.</p>
<p>The <i>type</i> must be one of <b>PM_LABEL_CONTEXT,</b> <b>PM_LABEL_DOMAIN,</b> <b>PM_LABEL_CLUSTER,</b> <b>PM_LABEL_ITEM,</b> <b>PM_LABEL_INDOM,</b> or <b>PM_LABEL_INSTANCES</b>.</p>
<p>If <i>type</i> is <b>PM_LABEL_CONTEXT</b>, then <i>id</i> and <i>instance</i> are ignored. Otherwise, <i>id</i> should match a domain, cluster, metric or instance domain defined earlier in a call to <b><a href="/docs/linux/man/3-pmiaddmetric/">pmiAddMetric</a></b>(3).</p>
<p>If <i>type</i> is <b>PM_LABEL_INSTANCES</b>, then <i>instance</i> should match an instance number of the selected domain. Otherwise <i>instance</i> is ignored.</p>
<p><i>name</i> is a string containing the name of the label to be added.</p>
<p><i>value</i> is a string containing the value of the label to be added.</p>
<p>No data will be written until <b><a href="/docs/linux/man/3-pmiwrite/">pmiWrite</a></b>(3) is called, so multiple calls to <b>pmiPutLabel</b> are typically used to accumulate several labels before calling <b><a href="/docs/linux/man/3-pmiwrite/">pmiWrite</a></b>(3).</p> <h2>DIAGNOSTICS</h2>
<p><b>pmiPutLabel</b> returns zero on success else a negative value that can be turned into an error message by calling <b><a href="/docs/linux/man/3-pmierrstr/">pmiErrStr</a></b>(3).</p> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/3-logimport/">LOGIMPORT</a></b>(3), <b><a href="/docs/linux/man/3-pmiaddinstance/">pmiAddInstance</a></b>(3), <b><a href="/docs/linux/man/3-pmiaddmetric/">pmiAddMetric</a></b>(3), <b><a href="/docs/linux/man/3-pmierrstr/">pmiErrStr</a></b>(3), <b><a href="/docs/linux/man/3-pmiputresult/">pmiPutResult</a></b>(3), <b><a href="/docs/linux/man/3-pmiputvalue/">pmiPutValue</a></b>(3), <b><a href="/docs/linux/man/3-pmiputvaluehandle/">pmiPutValueHandle</a></b>(3), <b>pmiPutText</b>(3) and <b><a href="/docs/linux/man/3-pmiwrite/">pmiWrite</a></b>(3).</p>
