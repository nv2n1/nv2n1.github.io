---
title: "pmAddDerivedText(3)"
name: "pmaddderivedtext"
section: "3"
letter: "p"
url: "/docs/linux/man/3-pmaddderivedtext/"
description: "pmAddDerivedText – add help text for a derived metric"
---

<p><b>pmAddDerivedText</b> - add help text for a derived metric</p> <h2>C SYNOPSIS</h2>
<p><b>#include &lt;pcp/pmapi.h&gt;</b></p>
<p>int pmAddDerivedText(const char *<i>name</i>, <br/> int <i>type</i>, const char *<i>text</i>); <br/>
</p>
<p>cc ... -lpcp</p> <h2>DESCRIPTION</h2>
<p>Derived metrics provide a way of extending the Performance Metrics Name Space (PMNS) with new metrics defined at the PCP client-side using expressions over the existing performance metrics. Global derived metrics are defined using <b><a href="/docs/linux/man/3-pmregisterderived/">pmRegisterDerived</a></b>(3) or <b>pmRegisterDerivedMetric</b>(3) or <b><a href="/docs/linux/man/3-pmloadderivedconfig/">pmLoadDerivedConfig</a></b>(3), and per-context derived metrics are defined using <b>pmAddDerived</b>(3) or <b>pmAddDerivedMetric</b>(3).</p>
<p>Once a derived metric has been defined, <b>pmAddDerivedText</b> may be used to associate the help <i>text</i> with the derived metric identified by <i>name</i>.</p>
<p>Help text may be a ``one line'' summary or a more verbose ``multi-line'' block of text, and <i>type</i> should be <b>PM_TEXT_ONELINE</b> or <b>PM_TEXT_HELP</b> respectively. To associate both styles of help text with a derived metric, <b>pmAddDerivedText</b> would need to be called twice with different values for <i>type</i>.</p>
<p>Once a particular <i>type</i> of help text has been associated with a derived metric it cannot be deleted or redefined.</p>
<p>Applications using the Performance Metrics Application Programming Interface (PMAPI) are able to retrieve help text for specific metrics using <b><a href="/docs/linux/man/3-pmlookuptext/">pmLookupText</a></b>(3).</p> <h2>DIAGNOSTICS</h2>
<p><b>pmAddDerivedText</b> returns zero on success, else an error code.</p>
<p>The return value <b>PM_ERR_NAME</b> indicates <i>name</i> does not correspond to a previously defined derived metric.</p>
<p>Repeated calls for the same <i>name</i> and <i>type</i> will result a return value of <b>PM_ERR_TEXT</b>.</p>
<p>A return value of <b>PM_ERR_ARG</b> indicates that <i>type</i> is not one of the expected values.</p> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/1-pcpintro/">PCPIntro</a></b>(1), <b>pmAddDerived</b>(3), <b>pmAddDerivedMetric</b>(3), <b><a href="/docs/linux/man/3-pmapi/">PMAPI</a></b>(3), <b><a href="/docs/linux/man/3-pmloadderivedconfig/">pmLoadDerivedConfig</a></b>(3), <b><a href="/docs/linux/man/3-pmlookuptext/">pmLookupText</a></b>(3), <b><a href="/docs/linux/man/3-pmregisterderived/">pmRegisterDerived</a></b>(3), <b>pmRegisterDerivedMetric</b>(3) and <b><a href="/docs/linux/man/5-pmns/">PMNS</a></b>(5).</p>
