---
title: "pmfetcharchive(3)"
name: "pmfetcharchive"
section: "3"
letter: "p"
url: "/docs/linux/man/3-pmfetcharchive/"
description: "pmFetchArchive – get performance metric values directly from archives"
---

<p><b>pmFetchArchive</b>, - get performance metric values directly from archives</p> <h2>C SYNOPSIS</h2>
<p><b>#include &lt;pcp/pmapi.h&gt;</b></p>
<p>int pmFetchArchive(pmResult **<i>result</i>);</p>
<p>cc ... -lpcp</p> <h2>DESCRIPTION</h2>
<p>The <b>pmFetchArchive</b> API is a variant of the <b><a href="/docs/linux/man/3-pmfetch/">pmFetch</a></b>(3) interface that may only be used when the current Performance Metrics Application Programming Interface (PMAPI) context is associated with a set of archives.</p>
<p>The <i>result</i> is instantiated with all of the metrics (and instances) from the next archive record, consequently there is no notion of a list of desired metrics, and the instance profile of the PMAPI context is ignored.</p>
<p><b>pmFetchArchive</b> may return a <i>result</i> in which <i>numpmid</i> is zero. This is a <i>&lt;mark&gt;</i> record that indicates a temporal discontinuity in the time series of performance metrics. This can happen at the boundary between archives in a set or if the archive associated with the current PMAPI context was created using <b><a href="/docs/linux/man/1-pmlogextract/">pmlogextract</a></b>(1) to concatenate two or more PCP archives, and the <i>&lt;mark&gt;</i> record marks a point in time between the end of one input archive and the start of the next input archive.</p>
<p>It is expected that <b>pmFetchArchive</b> will be used to create utilities that scan sets of archives, while the more common access to the archives would be via the <b>pmFetch</b> interface.</p>
<p>To skip records within the set of archives, use <b><a href="/docs/linux/man/3-pmsetmode/">pmSetMode</a></b>(3) to change the collection time within the current PMAPI context, then call either <b>pmFetchArchive</b></p>
<p>Note that the <i>result</i> returned by <b>pmFetchArchive</b> is dynamically allocated, and must be released using <b><a href="/docs/linux/man/3-pmfreeresult/">pmFreeResult</a></b>(3), but not <b><a href="/docs/linux/man/3-free/">free</a></b>(3). See <b><a href="/docs/linux/man/3-pmfetch/">pmFetch</a></b>(3), and <b><a href="/docs/linux/man/3-pmfreeresult/">pmFreeResult</a></b>(3) for further details.</p>
<p><b>pmFetchArchive</b> returns zero on success.</p> <h2>DIAGNOSTICS</h2>
<dl> 
<dt><b>PM_ERR_NOTARCHIVE</b></dt> 
<dd>the current PMAPI context is not associated with a set of archives</dd>
</dl> <h2>COMPATIBILITY</h2>
<p>Prior to PCP 7.0 the <i>timestamp</i> field in the pmResult struct was a struct timeval. To support PMAPI transition, the old interface and semantics can be used if applications are recompiled with <b>-DPMAPI_VERSION=2</b>.</p>
<p>For a time in PCP 6.x there was a routine with the same semantics as the current <b>pmFetchArchive</b> called <b>pmFetchHighResArchive</b>, and a struct with the same definition as the current pmResult struct called pmResultHighRes, although both are now deprecated and compile-time support for <b>pmFetchHighResArchive</b> and pmResultHighRes will be removed in a future release.</p> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/3-pmapi/">PMAPI</a></b>(3), <b><a href="/docs/linux/man/3-pmfetch/">pmFetch</a></b>(3), <b><a href="/docs/linux/man/3-pmfreeresult/">pmFreeResult</a></b>(3), <b><a href="/docs/linux/man/3-pmnewcontext/">pmNewContext</a></b>(3), <b><a href="/docs/linux/man/3-pmsetmode/">pmSetMode</a></b>(3) and <b><a href="/docs/linux/man/3-pmtrimnamespace/">pmTrimNameSpace</a></b>(3).</p>
