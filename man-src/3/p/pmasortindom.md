---
title: "pmaSortInDom(3)"
name: "pmasortindom"
section: "3"
letter: "p"
url: "/docs/linux/man/3-pmasortindom/"
description: "pmaSortInDom – sort an instance domain"
---

<p><b>pmaSortInDom</b> - sort an instance domain</p> <h2>C SYNOPSIS</h2>
<p><b>#include &lt;pcp/pmapi.h&gt;</b> <br/> #include &lt;pcp/libpcp.h&gt; <br/> #include &lt;pcp/archive.h&gt;</p>
<p>void pmaSortInDom(__pmLogInDom *<i>lidp</i>);</p>
<p>cc ... -lpcp_archive -lpcp</p> <h2>CAVEAT</h2>
<p>This documentation is intended for internal Performance Co-Pilot (PCP) developer use.</p>
<p>These interfaces are not part of the PCP APIs that are guaranteed to remain fixed across releases, and they may not work, or may provide different semantics at some point in the future.</p> <h2>DESCRIPTION</h2>
<p>The instance domain identified by <i>lidp</i> is sorted in ascending internal instance identifier value. Both the <i>lidp</i>-&gt;<i>instlist</i>[] array and the corresponding <i>lidp</i>-&gt;<i>namelist</i>[] array are sorted.</p>
<p>Since instance domains are usually sorted (at their source by a PMDA), a bubble sort is used. This means that if the caller is unsure if the instance domain is sorted (but it actually is already sorted), then calling <b>pmaSortInDom</b> is as fast as checking if the instance domain is sorted, so when in doubt, simply call <b>pmaSortInDom</b>.</p> <h2>DIAGNOSTICS AND RETURN VALUES</h2>
<p>None.</p> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/3-pmapi/">PMAPI</a></b>(3) and <b><a href="/docs/linux/man/3-pmgetindom/">pmGetInDom</a></b>(3).</p>
