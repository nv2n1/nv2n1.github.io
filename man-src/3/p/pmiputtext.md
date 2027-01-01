---
title: "pmiPutText(3)"
name: "pmiputtext"
section: "3"
letter: "p"
url: "/docs/linux/man/3-pmiputtext/"
description: "pmiPutText – add help text for an metric or instance domain"
---

<p><b>pmiPutText</b> - add help text for an metric or instance domain</p> <h2>C SYNOPSIS</h2>
<p><b>#include &lt;pcp/pmapi.h&gt;</b> <br/> #include &lt;pcp/import.h&gt;</p>
<p>int pmiPutText(unsigned int <i>type</i>, <br/> unsigned int <i>class</i>, unsigned int <i>id</i>, const char *<i>content</i>); <br/>
</p>
<p>cc ... -lpcp_import -lpcp</p> <h2>Perl SYNOPSIS</h2>
<p><b>use PCP::LogImport;</b></p>
<p>pmiPutText($<i>type</i>, $<i>class</i>, $<i>id</i>, $<i>content</i>);</p> <h2>Python SYNOPSIS</h2>
<p><b>from pcp import pmi</b></p>
<p>log.pmiPutText(<i>type</i>, <i>cls</i>, <i>id</i>, <i>content</i>)</p> <h2>DESCRIPTION</h2>
<p>As part of the Performance Co-Pilot Log Import API (see <b><a href="/docs/linux/man/3-logimport/">LOGIMPORT</a></b>(3)), <b>pmiPutText</b> adds help text for a given metric or instance domain.</p>
<p>The <i>type</i> must be one of <b>PM_TEXT_PMID</b> or <b>PM_TEXT_INDOM</b>.</p>
<p>The <i>class</i> must be one of <b>PM_TEXT_ONELINE</b> or <b>PM_TEXT_HELP</b>.</p>
<p>If <i>type</i> is <b>PM_TEXT_PMID</b>, then <i>id</i> should match a pmid defined earlier in a call to <b><a href="/docs/linux/man/3-pmiaddmetric/">pmiAddMetric</a></b>(3). If <i>type</i> is <b>PM_TEXT_INDOM</b>, then <i>id</i> should match an instance domain defined earlier in a call to <b><a href="/docs/linux/man/3-pmiaddmetric/">pmiAddMetric</a></b>(3).</p>
<p><i>content</i> is a string containing the content of the help text.</p>
<p>No data will be written until <b><a href="/docs/linux/man/3-pmiwrite/">pmiWrite</a></b>(3) is called, so multiple calls to <b>pmiPutText</b> are typically used to accumulate help text for several metrics or instance domains before calling <b><a href="/docs/linux/man/3-pmiwrite/">pmiWrite</a></b>(3).</p> <h2>DIAGNOSTICS</h2>
<p><b>pmiPutText</b> returns zero on success else a negative value that can be turned into an error message by calling <b><a href="/docs/linux/man/3-pmierrstr/">pmiErrStr</a></b>(3).</p> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/3-logimport/">LOGIMPORT</a></b>(3), <b><a href="/docs/linux/man/3-pmiaddinstance/">pmiAddInstance</a></b>(3), <b><a href="/docs/linux/man/3-pmiaddmetric/">pmiAddMetric</a></b>(3), <b><a href="/docs/linux/man/3-pmierrstr/">pmiErrStr</a></b>(3), <b><a href="/docs/linux/man/3-pmiputresult/">pmiPutResult</a></b>(3), <b><a href="/docs/linux/man/3-pmiputvalue/">pmiPutValue</a></b>(3), <b><a href="/docs/linux/man/3-pmiputvaluehandle/">pmiPutValueHandle</a></b>(3), <b>pmiPutLabel</b>(3) and <b><a href="/docs/linux/man/3-pmiwrite/">pmiWrite</a></b>(3).</p>
