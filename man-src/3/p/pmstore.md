---
title: "pmstore(3)"
name: "pmstore"
section: "3"
letter: "p"
url: "/docs/linux/man/3-pmstore/"
description: "pmStore – modify values of performance metrics"
---

<p><b>pmStore</b> - modify values of performance metrics</p> <h2>C SYNOPSIS</h2>
<p><b>#include &lt;pcp/pmapi.h&gt;</b></p>
<p>int pmStore(const pmResult *<i>result</i>);</p>
<p>cc ... -lpcp</p> <h2>DESCRIPTION</h2>
<p>In some special cases it may be helpful to modify the current values of performance metrics, e.g. to reset a counter to zero, or to modify a ``metric'' which is a control variable for some agent collecting performance metrics.</p>
<p><b>pmStore</b> is a lightweight inverses of <b><a href="/docs/linux/man/3-pmfetch/">pmFetch</a></b>(3).</p>
<p>The caller must build the <i>result</i> data structure (of course, this could have been returned from an earlier <b><a href="/docs/linux/man/3-pmfetch/">pmFetch</a></b>(3) call).</p>
<p>It is an error to pass a <i>result</i> to <b>pmStore</b> in which the <i>numval</i> field within any of the <b>pmValueSet</b> structures has a value less than one.</p>
<p>The current Performance Metrics Application Programming Interface (PMAPI) context must be one with a host as the source of metrics, and the current value of the nominated metrics will be changed, i.e. <b>pmStore</b> cannot be used to make retrospective changes to information in either the archives, or in the recent past for real-time sources of metrics.</p>
<p>The return code from <b>pmStore</b> is zero for success.</p> <h2>DIAGNOSTICS</h2>
<dl> 
<dt><b>PM_ERR_GENERIC</b></dt> 
<dd>At least one of the modifications was rejected. No other status is available from below the PMAPI (this is the lightweight part of the functionality!). In cases where the outcome of storing into individual metrics is important, the caller should make one call to either <b>pmStore</b> for each metric. On the other hand, a bulk modification can be performed in a single call for situations in which the outcome is not critical.</dd> 
<dt><b>PM_ERR_NOTHOST</b></dt> 
<dd>The current PMAPI context is an archive rather than a host, or it is a host that is not set to the current time, i.e. has been ``rewound'' to the recent past using <b><a href="/docs/linux/man/3-pmsetmode/">pmSetMode</a></b>(3).</dd> 
<dt><b>PM_ERR_TOOSMALL</b></dt> 
<dd>The number of metrics specified in <i>result</i> is less than one.</dd> 
<dt><b>PM_ERR_VALUE</b></dt> 
<dd>One or more of the <i>pmValueSet</i>s in <i>result</i> has a <i>numval</i> field with a value less than one.</dd>
</dl> <h2>COMPATIBILITY</h2>
<p>Prior to PCP 7.0 the <i>timestamp</i> field in the pmResult struct was a struct timeval. To support PMAPI transition, the old interface and semantics can be used if applications are recompiled with <b>-DPMAPI_VERSION=2</b>.</p>
<p>For a time in PCP 6.x there was a routine with the same semantics as the current <b>pmStore</b> called <b>pmStoreHighRes</b>, and a struct with the same definition as the current pmResult struct called pmResultHighRes, although both are now deprecated and compile-time support for <b>pmStoreHighRes</b> and pmResultHighRes will be removed in a future release.</p> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/3-pmapi/">PMAPI</a></b>(3), <b><a href="/docs/linux/man/3-pmfetch/">pmFetch</a></b>(3), and <b><a href="/docs/linux/man/3-pmsetmode/">pmSetMode</a></b>(3).</p>
