---
title: "pmaRewriteMeta(3)"
name: "pmarewritemeta"
section: "3"
letter: "p"
url: "/docs/linux/man/3-pmarewritemeta/"
description: "pmaRewriteMeta – try to change the version of an archive metadata record"
---

<p><b>pmaRewriteMeta</b> - try to change the version of an archive metadata record</p> <h2>C SYNOPSIS</h2>
<p><b>#include &lt;pcp/pmapi.h&gt;</b> <br/> #include &lt;pcp/libpcp.h&gt; <br/> #include &lt;pcp/archive.h&gt;</p>
<p>int pmaRewriteMeta(__pmLogCtl *<i>inlcp</i>, <br/> __pmLogCtl *<i>outlcp</i>, __int32_t *<i>rbuf</i>); <br/>
</p>
<p>cc ... -lpcp_archive -lpcp</p> <h2>CAVEAT</h2>
<p>This documentation is intended for internal Performance Co-Pilot (PCP) developer use.</p>
<p>These interfaces are not part of the PCP APIs that are guaranteed to remain fixed across releases, and they may not work, or may provide different semantics at some point in the future.</p> <h2>DESCRIPTION</h2>
<p>A physical metadata record from the input archive identified by <i>inlcp</i> is passed in via <i>rbuf</i> and this is reformatted if required to produce the equivalent metadata record for the output archive identified by <i>outlcp</i>.</p>
<p>Combined with the input and output archive versions, the type of the metadata record (as extracted from <i>rbuf</i>) is used to decide if; for some record types and version changes no rewriting is required.</p>
<p><b>pmaRewriteMeta</b> is intended to be used in cases where the archive version of <i>inlcp</i> and <i>outlcp</i> are different. The only sane choice of archive versions today is <b>PM_LOG_VERS02</b> for <i>inlcp</i> and <b>PM_LOG_VERS03</b> for <i>outlcp</i>, which would be requesting a rewrite from archive version 2 format to archive version 3 format (as only versions 2 and 3 are currently supported).</p>
<p>If rewriting takes place the old <i>rbuf</i> will have been free'd and a new <i>rbuf</i> allocated with <b><a href="/docs/linux/man/3-malloc/">malloc</a></b>(3). It is the caller's responsibility to make sure this potential free-and-allocate will be safe, e.g. no dangling references into the contents of <i>rbuf</i>, or pass in a copy of the record if it is precious.</p> <h2>DIAGNOSTICS AND RETURN VALUES</h2>
<p>In several places, fatal errors will trigger an error message and force the application to exit.</p>
<p>If there is no defined translation for the versions of <i>inlcp</i> and <i>outlcp</i> then <b>pmaRewriteMeta</b> returns <b>PM_ERR_APPVERSION</b> (a slight perversion of this error code).</p>
<p>If no rewrite is performed, the return value is 0, otherwise a return value of 1 indicates a rewrite has taken place and <i>rbuf</i> has been reallocated.</p> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/3-free/">free</a></b>(3), <b><a href="/docs/linux/man/3-malloc/">malloc</a></b>(3), <b><a href="/docs/linux/man/3-pmapi/">PMAPI</a></b>(3), and <b>pmaRewriteData</b>(3).</p>
