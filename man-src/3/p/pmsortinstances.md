---
title: "pmsortinstances(3)"
name: "pmsortinstances"
section: "3"
letter: "p"
url: "/docs/linux/man/3-pmsortinstances/"
description: "pmSortInstances – sort performance metric values on instance identifier"
---

<p><b>pmSortInstances</b> - sort performance metric values on instance identifier</p> <h2>C SYNOPSIS</h2>
<p><b>#include &lt;pcp/pmapi.h&gt;</b></p>
<p>void pmSortInstances(pmResult *<i>result</i>);</p>
<p>cc ... -lpcp</p> <h2>DESCRIPTION</h2>
<p>The routine <b>pmSortInstances</b> may be used to guarantee that for each performance metric in the <i>result</i> from <b><a href="/docs/linux/man/3-pmfetch/">pmFetch</a></b>(3) the instances are in ascending instance identifier sequence.</p>
<p>This is useful when computing rates from two consecutive samples.</p> <h2>COMPATIBILITY</h2>
<p>Prior to PCP 7.0 the <i>timestamp</i> field in the pmResult struct was a struct timeval. To support PMAPI transition, the old interface and semantics can be used if applications are recompiled with <b>-DPMAPI_VERSION=2</b>.</p>
<p>For a time in PCP 6.x there was a routine with the same semantics as the current <b>pmSortInstances</b> called <b>pmSortHighResInstances</b>, and a struct with the same definition as the current pmResult struct called pmResultHighRes, although both are now deprecated and compile-time support for <b>pmSortHighResInstances</b> and pmResultHighRes will be removed in a future release.</p> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/3-pmapi/">PMAPI</a></b>(3) and <b><a href="/docs/linux/man/3-pmfetch/">pmFetch</a></b>(3).</p>
