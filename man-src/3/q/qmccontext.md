---
title: "qmccontext(3)"
name: "qmccontext"
section: "3"
letter: "q"
url: "/docs/linux/man/3-qmccontext/"
description: "QmcContext – container for a PMAPI context and its metrics"
---

<p><b>QmcContext</b> - container for a PMAPI context and its metrics</p> <h2>C++ SYNOPSIS</h2>
<p><b>#include &lt;QmcContext.h&gt;</b></p>
<p>c++ ... -lpcp_qmc -lpcp</p> <h2>DESCRIPTION</h2>
<p>A <b>QmcContext</b> object is a container for a single <b><a href="/docs/linux/man/3-pmapi/">PMAPI</a></b>(3) context. The object maintains a list of all the metric descriptors (<b>QmcDesc</b>), instance domains (<b>QmcIndom</b>) and metrics (<b>QmcMetric</b>) using the context to minimize the duplication of these objects.</p> <h2>CONSTRUCTORS</h2>
<p>A <b>QmcContext</b> object should be constructed through the <b>QmcGroup::use</b> interface.</p> <h2>DESCRIPTOR LOOKUP</h2>
<p>The metric and instance domain descriptors are cached by the <b>QmcContext</b> object to reduce duplicate <b><a href="/docs/linux/man/3-qmcdesc/">QmcDesc</a></b>(3) and <b><a href="/docs/linux/man/3-qmcindom/">QmcIndom</a></b>(3) objects and <b><a href="/docs/linux/man/3-pmapi/">PMAPI</a></b>(3) calls required to create them. Also the mapping from metrics names to <b>pmID</b>s is also maintained to avoid <b><a href="/docs/linux/man/3-pmlookupname/">pmLookupName</a></b>(3) calls.</p>
<dl> 
<dt><b>int lookupDesc(const char *name, pmID&amp; id);</b></dt> 
<dd>Search for the metric <i>name</i> in the name list and set <b>id</b> to the known <b>pmID</b>. If not found, use <b><a href="/docs/linux/man/3-pmlookupname/">pmLookupName</a></b>(3) to get the mapping. If this call fails, the <b><a href="/docs/linux/man/3-pmapi/">PMAPI</a></b>(3) error code will be returned.</dd> 
<dt><b>int lookupDesc(const char *name, uint_t&amp; desc, uint_t&amp; indom);</b></dt> 
<dd>Find the index <i>desc</i> and <i>indom</i> to the <b>QmcDesc</b> object and the <b>QmcIndom</b> object for the metric <i>name</i>. The indexes can then be used with <b>QmcContext::desc</b> and <b>QmcContext::indom</b> to obtain references to the real objects. The methods will return a <b><a href="/docs/linux/man/3-pmapi/">PMAPI</a></b>(3) error code if the metric descriptor or instance domain could not be obtained.</dd> 
<dt><b>int lookupDesc(pmID pmid, uint_t&amp; desc, uint_t&amp; indom);</b></dt> 
<dd>Find the index <i>desc</i> and <i>indom</i> to the <b>QmcDesc</b> object and the <b>QmcIndom</b> object for the metric <i>pmid</i>. The indexes can then be used with <b>QmcContext::desc</b> and <b>QmcContext::indom</b> to obtain references to the real objects. The methods will return a <b><a href="/docs/linux/man/3-pmapi/">PMAPI</a></b>(3) error code if the metric descriptor or instance domain could not be obtained.</dd>
</dl> <h2>DIAGNOSTICS</h2>
<p>Error messages are generated using <b>pmprintf</b>(3) but are not flushed. It is the responsibility of the user to call <b><a href="/docs/linux/man/3-pmflush/">pmflush</a></b>(3) to output any messages.</p>
<p>Additional diagnostics may be activated by adding the options <b>pmc</b> and/or <b>optfetch</b> to the global debugging specification, as described in <b>pmSetDebug</b>(3).</p> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/3-pmapi/">PMAPI</a></b>(3), <b><a href="/docs/linux/man/3-qmc/">QMC</a></b>(3), <b><a href="/docs/linux/man/3-qmcdesc/">QmcDesc</a></b>(3), <b><a href="/docs/linux/man/3-qmcgroup/">QmcGroup</a></b>(3), <b><a href="/docs/linux/man/3-qmcindom/">QmcIndom</a></b>(3), <b><a href="/docs/linux/man/3-qmcmetric/">QmcMetric</a></b>(3), <b><a href="/docs/linux/man/3-pmflush/">pmflush</a></b>(3), <b><a href="/docs/linux/man/3-pmlookupname/">pmLookupName</a></b>(3) and <b>pmprintf</b>(3).</p>
