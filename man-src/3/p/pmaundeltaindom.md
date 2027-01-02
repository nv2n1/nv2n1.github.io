---
title: "pmaUndeltaInDom(3)"
name: "pmaundeltaindom"
section: "3"
letter: "p"
url: "/docs/linux/man/3-pmaundeltaindom/"
description: "pmaUndeltaInDom – find ``full'' instance domain matching a ``delta'' instance domain"
---

<p><b>pmaUndeltaInDom</b> - find ``full'' instance domain matching a ``delta'' instance domain</p> <h2>C SYNOPSIS</h2>
<p><b>#include &lt;pcp/pmapi.h&gt;</b> <br/> #include &lt;pcp/libpcp.h&gt; <br/> #include &lt;pcp/archive.h&gt;</p>
<p>__pmLogInDom *pmaUndeltaInDom(__pmLogCtl *<i>lcp</i>, <br/> __int32_t *<i>buf</i>); <br/>
</p>
<p>cc ... -lpcp_archive -lpcp</p> <h2>CAVEAT</h2>
<p>This documentation is intended for internal Performance Co-Pilot (PCP) developer use.</p>
<p>These interfaces are not part of the PCP APIs that are guaranteed to remain fixed across releases, and they may not work, or may provide different semantics at some point in the future.</p> <h2>DESCRIPTION</h2>
<p>Find the loaded ``full'' instance domain that matches a ``delta'' instance domain.</p>
<p>The caller ensures the physical metadata record for the ``delta'' instance domain has been read into <i>buf</i>. The associated archive control structure is identified by <i>lcp</i>, which implies the input archive has also been opened with <b><a href="/docs/linux/man/3-pmnewcontext/">pmNewContext</a></b>(3).</p>
<p><b>pmaUndeltaInDom</b> starts by extracting the timestamp and the instance domain number for the ``delta'' instance domain from <i>buf</i>. With this information, <b>__pmLogSearchInDom</b>(3) is called to find the matching loaded instance domain, which will have been converted from a ``delta'' instance domain to a ``full'' instance domain in the process.</p>
<p><b>pmaUndeltaInDom</b> is most useful for applications that read physical metadata records and need to operate on ``full'' instance domains, rather than the ``delta'' instance domains that occur in Version 3 archives.</p> <h2>DIAGNOSTICS AND RETURN VALUES</h2>
<p>Lots of warning babble if the matching loaded instance domain cannot be found, and the return value is NULL in this case.</p> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/3-pmapi/">PMAPI</a></b>(3),</p>
