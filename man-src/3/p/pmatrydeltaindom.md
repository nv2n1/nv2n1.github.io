---
title: "pmaTryDeltaInDom(3)"
name: "pmatrydeltaindom"
section: "3"
letter: "p"
url: "/docs/linux/man/3-pmatrydeltaindom/"
description: "pmaTryDeltaInDom – try to translate a physical indom record from a ``full indom'' to a ``delta indom''"
---

<p><b>pmaTryDeltaInDom</b> - try to translate a physical indom record from a ``full indom'' to a ``delta indom''</p> <h2>C SYNOPSIS</h2>
<p><b>#include &lt;pcp/pmapi.h&gt;</b> <br/> #include &lt;pcp/libpcp.h&gt; <br/> #include &lt;pcp/archive.h&gt;</p>
<p>int pmaTryDeltaInDom(__pmLogCtl *<i>lcp</i>, <br/> __int32_t **<i>rbuf</i>, __pmLogInDom *<i>lidp</i>); <br/>
</p>
<p>cc ... -lpcp_archive -lpcp</p> <h2>CAVEAT</h2>
<p>This documentation is intended for internal Performance Co-Pilot (PCP) developer use.</p>
<p>These interfaces are not part of the PCP APIs that are guaranteed to remain fixed across releases, and they may not work, or may provide different semantics at some point in the future.</p> <h2>DESCRIPTION</h2>
<p>The input instance domain is passed in as either a physical metadata record via <i>rbuf</i> or in the ``loaded'' format identified by <i>lidp</i>. As these are alternate formats for the input instance domain, <b>pmaTryDeltaInDom</b> demands that <b>exactly</b> one of <i>rbuf</i> and <i>lidp</i> must be <b>NULL</b>, else the return value is -2.</p>
<p>The input instance domain is on the path to being written to the archive identified by <i>lcp</i>.</p>
<p>If possible, the instance domain will be converted to the ``delta indom'' format, and the converted instance domain returned via <i>rbuf</i> or <i>lidp</i> (whichever is not <b>NULL</b>). If conversion takes place, any storage associated with the input instance domain will have been free'd.</p>
<p>The ``delta indom'' format is only supported for Version 3 archives and it is the caller's responsibility to determine if calling <b>pmaTryDeltaInDom</b> is appropriate.</p>
<p>To determine if the ``delta indom'' format is the most efficient encoding, <b>pmaTryDeltaInDom</b> maintains a per-instance domain cache of the last seen ``full'' instance domain. To avoid data corruption, this means <b>pmaTryDeltaInDom</b> first copies the input instance domain. The copy and the cache are all managed privately by <b>pmaTryDeltaInDom</b> so the caller is unaware of this activity.</p>
<p>The caching scheme requires that the caller must call <b>pmaTryDeltaInDom</b> for <b>every</b> instance domain record, independent of whether the ``delta indom'' format is likely to be appropriate.</p> <h2>DIAGNOSTICS AND RETURN VALUES</h2>
<p>In several places, fatal errors will trigger an error message and force the application to exit.</p>
<p>A return value of -1 indicates that <i>rbuf</i> was not <b>NULL</b> and the physical record therein was not a <b>TYPE_INDOM</b> (Version 3 ``full'' instance domain) record as expected. A return value of 1 means <i>rbuf</i> or <i>lidp</i> has been rewritten, and is now a <b>TYPE_INDOM_DELTA</b> record. Otherwise the return value is 0.</p> <h2>SEE ALSO</h2>
<p><b>pmaDeltaInDom</b>(3), <b><a href="/docs/linux/man/3-pmapi/">PMAPI</a></b>(3) and <b>pmaUndeltaInDom</b>(3).</p>
