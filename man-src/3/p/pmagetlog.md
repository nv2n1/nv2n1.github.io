---
title: "pmaGetLog(3)"
name: "pmagetlog"
section: "3"
letter: "p"
url: "/docs/linux/man/3-pmagetlog/"
description: "pmaGetLog – direct read of the next record from an archive file"
---

<p><b>pmaGetLog</b> - direct read of the next record from an archive file</p> <h2>C SYNOPSIS</h2>
<p><b>#include &lt;pcp/pmapi.h&gt;</b> <br/> #include &lt;pcp/libpcp.h&gt; <br/> #include &lt;pcp/archive.h&gt;</p>
<p>int pmaGetLog(__pmArchCtl *<i>acp</i>, <br/> int <i>vol</i>, __int32_t **<i>rbuf</i>); <br/>
</p>
<p>cc ... -lpcp_archive -lpcp</p> <h2>CAVEAT</h2>
<p>This documentation is intended for internal Performance Co-Pilot (PCP) developer use.</p>
<p>These interfaces are not part of the PCP APIs that are guaranteed to remain fixed across releases, and they may not work, or may provide different semantics at some point in the future.</p> <h2>DESCRIPTION</h2>
<p>This is a cut-down version of <b>__pmLogRead</b>(3) from libpcp, that reads the next physical record from the volume <i>vol</i> of the archive identified by <i>acp</i>.</p>
<p>If <i>vol</i> is <b>PM_LOG_VOL_META</b> then the next metadata record is read, otherwise the next record from the data volume <i>vol</i> is read.</p>
<p>The record is returned in <i>rbuf</i> which is allocated here; so the caller will have to call <b><a href="/docs/linux/man/3-free/">free</a></b>(3) when it is no longer needed.</p>
<p>The record header length and trailer length is checked, but otherwise <i>rbuf</i> is not processed, and in particular the record remains in network byte-order.</p> <h2>DIAGNOSTICS AND RETURN VALUES</h2>
<p>The return value is 0 if all is well, else PM_ERR_EOL for end of file, else some other error code less than zero.</p> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/3-free/">free</a></b>(3), <b>pmaPutLog</b>(3), <b><a href="/docs/linux/man/3-pmapi/">PMAPI</a></b>(3) and <b>__pmLogRead</b>(3).</p>
