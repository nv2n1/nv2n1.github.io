---
title: "pmiWriteNow(3)"
name: "pmiwritenow"
section: "3"
letter: "p"
url: "/docs/linux/man/3-pmiwritenow/"
description: "pmiWrite, pmiWriteNow – flush data to a LOGIMPORT archive"
---

<p><b>pmiWrite</b>, <b>pmiWriteNow</b> - flush data to a LOGIMPORT archive</p> <h2>C SYNOPSIS</h2>
<p><b>#include &lt;pcp/pmapi.h&gt;</b> <br/> #include &lt;pcp/import.h&gt;</p>
<p>int pmiWrite(unsigned long long <i>sec</i>, unsigned int <i>nsec</i>); <br/> int pmiWriteNow(void);</p>
<p>cc ... -lpcp_import -lpcp</p> <h2>Perl SYNOPSIS</h2>
<p><b>use PCP::LogImport;</b></p>
<p>pmiWrite($<i>sec</i>, $<i>nsec</i>); <br/> pmiWriteNow();</p> <h2>Python SYNOPSIS</h2>
<p><b>from pcp import pmi</b></p>
<p>log.pmiWrite(<i>sec</i>, <i>nsec</i>)</p> <h2>DESCRIPTION</h2>
<p>As part of the Performance Co-Pilot Log Import API (see <b><a href="/docs/linux/man/3-logimport/">LOGIMPORT</a></b>(3)), these routines flush accumulated data values out to the PCP archive.</p>
<p>The data values and associated metadata have previously been built up using calls to <b><a href="/docs/linux/man/3-pmiaddmetric/">pmiAddMetric</a></b>(3), <b><a href="/docs/linux/man/3-pmiaddinstance/">pmiAddInstance</a></b>(3), <b><a href="/docs/linux/man/3-pmiputvalue/">pmiPutValue</a></b>(3) and <b><a href="/docs/linux/man/3-pmiputvaluehandle/">pmiPutValueHandle</a></b>(3).</p>
<p>The current set of data values and any new metadata is written to the archive with the specified timestamp in the source timezone of the archive (see <b><a href="/docs/linux/man/3-pmisettimezone/">pmiSetTimezone</a></b>(3)).</p>
<p><b>pmiWrite</b> accepts a nanosecond-resolution timestamp: seconds since the Unix epoch as a 64-bit unsigned integer (<i>sec</i>) and nanoseconds within that second (<i>nsec</i>). A <i>sec</i> value of zero writes a record with a Unix epoch timestamp (1970-01-01 00:00:00 UTC).</p>
<p><b>pmiWriteNow</b> writes a record timestamped with the current wall-clock time. In Python, <b>log.pmiWrite(0)</b> (integer zero with no <i>nsec</i> argument) is equivalent to calling <b>pmiWriteNow</b>.</p> <h2>DIAGNOSTICS</h2>
<p>Returns zero on success, else a negative value that can be turned into an error message by calling <b><a href="/docs/linux/man/3-pmierrstr/">pmiErrStr</a></b>(3).</p> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/3-logimport/">LOGIMPORT</a></b>(3), <b><a href="/docs/linux/man/3-pmiaddinstance/">pmiAddInstance</a></b>(3), <b><a href="/docs/linux/man/3-pmiaddmetric/">pmiAddMetric</a></b>(3), <b><a href="/docs/linux/man/3-pmierrstr/">pmiErrStr</a></b>(3), <b><a href="/docs/linux/man/3-pmiputvalue/">pmiPutValue</a></b>(3), <b><a href="/docs/linux/man/3-pmiputvaluehandle/">pmiPutValueHandle</a></b>(3), <b>pmiPutText</b>(3), <b>pmiPutLabel</b>(3) and <b><a href="/docs/linux/man/3-pmisettimezone/">pmiSetTimezone</a></b>(3).</p>
