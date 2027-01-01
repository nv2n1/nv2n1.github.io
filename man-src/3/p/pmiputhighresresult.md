---
title: "pmiPutHighResResult(3)"
name: "pmiputhighresresult"
section: "3"
letter: "p"
url: "/docs/linux/man/3-pmiputhighresresult/"
description: "pmiPutResult, pmiPutHighResResult – add a data record to a LOGIMPORT archive"
---

<p><b>pmiPutResult</b>, <b>pmiPutHighResResult</b> - add a data record to a LOGIMPORT archive</p> <h2>C SYNOPSIS</h2>
<p><b>#include &lt;pcp/pmapi.h&gt;</b> <br/> #include &lt;pcp/import.h&gt;</p>
<p>int pmiPutResult(const pmResult_v2 *<i>result</i>); <br/> int pmiPutHighResResult(const pmResult *<i>result</i>);</p>
<p>cc ... -lpcp_import -lpcp</p> <h2>Python SYNOPSIS</h2>
<p><b>from pcp import pmi</b></p>
<p>log.put_result(<i>result</i>) <br/> log.put_highres_result(<i>result</i>)</p> <h2>DESCRIPTION</h2>
<p>As part of the Performance Co-Pilot Log Import API (see <b><a href="/docs/linux/man/3-logimport/">LOGIMPORT</a></b>(3)), these routines provide an interface for developers familiar with the internal PCP data structures to create output archives directly.</p>
<p>By building a <b>pmResult</b> data structure directly and calling one of these routines, the developer avoids the separate <b><a href="/docs/linux/man/3-pmiputvalue/">pmiPutValue</a></b>(3) and/or <b><a href="/docs/linux/man/3-pmiputvaluehandle/">pmiPutValueHandle</a></b>(3) calls followed by <b>pmiHighResWrite</b>(3) for each record written to the archive.</p>
<p><b>pmiPutHighResResult</b> is the preferred interface. It accepts a <b>pmResult</b> with a <b>struct timespec</b> timestamp, giving nanosecond resolution and Y2038-safe 64-bit seconds.</p>
<p><b>pmiPutResult</b> accepts the older <b>pmResult_v2</b> type with a <b>struct timeval</b> timestamp (microsecond resolution).</p>
<p>Any metrics and instances appearing in <i>result</i> must have been defined by prior calls to <b><a href="/docs/linux/man/3-pmiaddmetric/">pmiAddMetric</a></b>(3) and <b><a href="/docs/linux/man/3-pmiaddinstance/">pmiAddInstance</a></b>(3). Both routines will arrange for any new metadata (metrics and/or instance domain changes) covered by <i>result</i> to be written to the PCP archive.</p>
<p>Because of the complexity of the <b>pmResult</b> data structure, neither routine is available in the Perl interface to the LOGIMPORT services.</p> <h2>DIAGNOSTICS</h2>
<p>Both routines return zero on success else a negative value that can be turned into an error message by calling <b><a href="/docs/linux/man/3-pmierrstr/">pmiErrStr</a></b>(3).</p> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/3-logimport/">LOGIMPORT</a></b>(3), <b><a href="/docs/linux/man/3-pmapi/">PMAPI</a></b>(3), <b><a href="/docs/linux/man/3-pmiaddinstance/">pmiAddInstance</a></b>(3), <b><a href="/docs/linux/man/3-pmiaddmetric/">pmiAddMetric</a></b>(3), <b><a href="/docs/linux/man/3-pmierrstr/">pmiErrStr</a></b>(3), <b><a href="/docs/linux/man/3-pmiputvalue/">pmiPutValue</a></b>(3), <b>pmiPutText</b>(3), <b>pmiPutLabel</b>(3), <b><a href="/docs/linux/man/3-pmiputvaluehandle/">pmiPutValueHandle</a></b>(3), <b><a href="/docs/linux/man/3-pmisettimezone/">pmiSetTimezone</a></b>(3), <b>pmiHighResWrite</b>(3) and <b><a href="/docs/linux/man/3-pmiwrite/">pmiWrite</a></b>(3).</p>
