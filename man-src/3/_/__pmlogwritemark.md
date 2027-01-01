---
title: "__pmLogWriteMark(3)"
name: "__pmlogwritemark"
section: "3"
letter: "_"
url: "/docs/linux/man/3-__pmlogwritemark/"
description: "__pmLogWriteMark – append a <mark> record to a PCP archive"
---

<p><b>__pmLogWriteMark</b> - append a &lt;mark&gt; record to a PCP archive</p> <h2>C SYNOPSIS</h2>
<p><b>#include &lt;pcp/pmapi.h&gt;</b> <br/> #include &lt;pcp/libpcp.h&gt;</p>
<p>int __pmLogWriteMark(__pmArchCtl *<i>acp</i>, <br/> const __pmTimestamp *<i>last_stamp</i>, const __pmTimestamp *<i>inc</i>); <br/>
</p>
<p>cc ... -lpcp</p> <h2>CAVEAT</h2>
<p>This documentation is intended for internal Performance Co-Pilot (PCP) developer use.</p>
<p>These interfaces are not part of the PCP APIs that are guaranteed to remain fixed across releases, and at some point in the future they may not work or may provide different semantics.</p> <h2>DESCRIPTION</h2>
<p><b>__pmLogWriteMark</b> appends a &lt;mark&gt; record to the current data file of a PCP archive. A &lt;mark&gt; record indicates a discontinuity in the time series of logged data in the archive, see <b><a href="/docs/linux/man/1-pcpintro/">PCPIntro</a></b>(1) for more information.</p>
<p>The timestamp of the &lt;mark&gt; record is given by <i>last_stamp</i> optionally incremented by <i>inc</i> unless <i>inc</i> is NULL (in which case no increment is done).</p>
<p>The current data volume's I/O stream and the archive version (determines the format of the &lt;mark&gt; record) are determined from <b>acp</b>.</p> <h2>DIAGNOSTICS AND RETURN VALUES</h2>
<p>The return value is 0 if all is well, else some error code less than zero that can be turned into an error message by calling <b><a href="/docs/linux/man/3-pmerrstr/">pmErrStr</a></b>(3).</p> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/1-pcpintro/">PCPIntro</a></b>(1), <b><a href="/docs/linux/man/3-pmapi/">PMAPI</a></b>(3) and <b>__pmLogWrite</b>(3).</p>
