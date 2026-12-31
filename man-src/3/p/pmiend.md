---
title: "pmiend(3)"
name: "pmiend"
section: "3"
letter: "p"
url: "/docs/linux/man/3-pmiend/"
description: "pmiEnd – finish up a LOGIMPORT archive"
---

<p><b>pmiEnd</b> - finish up a LOGIMPORT archive</p> <h2>C SYNOPSIS</h2>
<p><b>#include &lt;pcp/pmapi.h&gt;</b> <br/> #include &lt;pcp/import.h&gt;</p>
<p>int pmiEnd(void);</p>
<p>cc ... -lpcp_import -lpcp</p> <h2>Perl SYNOPSIS</h2>
<p><b>use PCP::LogImport;</b></p>
<p>pmiEnd();</p> <h2>Python SYNOPSIS</h2>
<p><b>from pcp import pmi</b></p>
<p>log.pmiEnd()</p> <h2>DESCRIPTION</h2>
<p>As part of the Performance Co-Pilot Log Import API (see <b><a href="/docs/linux/man/3-logimport/">LOGIMPORT</a></b>(3)), <b>pmiEnd</b> closes the current context, forcing the trailer records to be written to the PCP archive files, and then these files are closed.</p>
<p>In normal operations, an application would include a call to <b>pmiEnd</b> at the end of processing for each context created with a call to <b><a href="/docs/linux/man/3-pmistart/">pmiStart</a></b>(3).</p> <h2>DIAGNOSTICS</h2>
<p><b>pmiEnd</b> returns zero on success else a negative value that can be turned into an error message by calling <b><a href="/docs/linux/man/3-pmierrstr/">pmiErrStr</a></b>(3).</p> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/3-logimport/">LOGIMPORT</a></b>(3) and <b><a href="/docs/linux/man/3-pmistart/">pmiStart</a></b>(3).</p>
