---
title: "pmaPutLog(3)"
name: "pmaputlog"
section: "3"
letter: "p"
url: "/docs/linux/man/3-pmaputlog/"
description: "pmaPutLog – direct write of the next record from an archive file"
---

<p><b>pmaPutLog</b> - direct write of the next record from an archive file</p> <h2>C SYNOPSIS</h2>
<p><b>#include &lt;pcp/pmapi.h&gt;</b> <br/> #include &lt;pcp/libpcp.h&gt; <br/> #include &lt;pcp/archive.h&gt;</p>
<p>void pmaPutLog(FILE *<i>f</i>, __int32_t *<i>rbuf</i>);</p>
<p>cc ... -lpcp_archive -lpcp</p> <h2>CAVEAT</h2>
<p>This documentation is intended for internal Performance Co-Pilot (PCP) developer use.</p>
<p>These interfaces are not part of the PCP APIs that are guaranteed to remain fixed across releases, and they may not work, or may provide different semantics at some point in the future.</p> <h2>DESCRIPTION</h2>
<p>This is a cut-down version of the archive record reading routines from libpcp, that writes the next physical record on the stream identified by <i>f</i>.</p>
<p>The record is already formatted in <i>rbuf</i>, including the setup of the record header length and trailer length, and <i>rbuf</i> must be in network byte-order.</p>
<p>There is no checking, so the record format must be correct and match the semantics of which ever physical file (metadata or data volume) that is associated with <i>f</i>.</p> <h2>DIAGNOSTICS AND RETURN VALUES</h2>
<p>The return value is 0 if all is well, else some error code less than zero.</p> <h2>SEE ALSO</h2>
<p><b>pmaGetLog</b>(3) and <b><a href="/docs/linux/man/3-pmapi/">PMAPI</a></b>(3).</p>
