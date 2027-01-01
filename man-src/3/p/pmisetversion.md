---
title: "pmiSetVersion(3)"
name: "pmisetversion"
section: "3"
letter: "p"
url: "/docs/linux/man/3-pmisetversion/"
description: "pmiSetVersion – set the archive version for a LOGIMPORT archive"
---

<p><b>pmiSetVersion</b> - set the archive version for a LOGIMPORT archive</p> <h2>C SYNOPSIS</h2>
<p><b>#include &lt;pcp/pmapi.h&gt;</b> <br/> #include &lt;pcp/import.h&gt;</p>
<p>int pmiSetVersion(int <i>value</i>);</p>
<p>cc ... -lpcp_import -lpcp</p> <h2>Perl SYNOPSIS</h2>
<p><b>use PCP::LogImport;</b></p>
<p>pmiSetVersion($<i>value</i>);</p> <h2>Python SYNOPSIS</h2>
<p><b>from pcp import pmi</b></p>
<p>log.pmiSetVersion(<i>value</i>)</p> <h2>DESCRIPTION</h2>
<p>As part of the Performance Co-Pilot Log Import API (see <b><a href="/docs/linux/man/3-logimport/">LOGIMPORT</a></b>(3)), <b>pmiSetVersion</b> sets the output archive version in the current context to be <i>value</i>.</p>
<p>In the absence of a call to <b>pmiSetVersion</b> the version currently defaults to the traditional v2 format. In a future major version of PCP it will default to v3 format.</p> <h2>DIAGNOSTICS</h2>
<p><b>pmiSetVersion</b> returns zero on success else a negative value that can be turned into an error message by calling <b><a href="/docs/linux/man/3-pmierrstr/">pmiErrStr</a></b>(3).</p> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/3-logimport/">LOGIMPORT</a></b>(3), <b><a href="/docs/linux/man/3-pmierrstr/">pmiErrStr</a></b>(3), <b><a href="/docs/linux/man/3-pmisethostname/">pmiSetHostname</a></b>(3), <b><a href="/docs/linux/man/3-pmisettimezone/">pmiSetTimezone</a></b>(3) and <b><a href="/docs/linux/man/3-pmistart/">pmiStart</a></b>(3).</p>
