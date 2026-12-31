---
title: "pmiusecontext(3)"
name: "pmiusecontext"
section: "3"
letter: "p"
url: "/docs/linux/man/3-pmiusecontext/"
description: "pmiUseContext – change LOGIMPORT context"
---

<p><b>pmiUseContext</b> - change LOGIMPORT context</p> <h2>C SYNOPSIS</h2>
<p><b>#include &lt;pcp/pmapi.h&gt;</b> <br/> #include &lt;pcp/import.h&gt;</p>
<p>int pmiUseContext(int <i>context</i>);</p>
<p>cc ... -lpcp_import -lpcp</p> <h2>Perl SYNOPSIS</h2>
<p><b>use PCP::LogImport;</b></p>
<p>pmiUseContext($<i>context</i>);</p> <h2>DESCRIPTION</h2>
<p>As part of the Performance Co-Pilot Log Import API (see <b><a href="/docs/linux/man/3-logimport/">LOGIMPORT</a></b>(3)), <b>pmiUseContext</b> may be used by applications wishing to generate more than one PCP archive concurrently.</p>
<p>The <i>context</i> argument is a value returned from a previous call to <b><a href="/docs/linux/man/3-pmistart/">pmiStart</a></b>(3) and on successful return from <b>pmiUseContext</b>, the current context will have been changed to the one identified by <i>context</i>.</p> <h2>DIAGNOSTICS</h2>
<p><b>pmiUseContext</b> returns zero on success else a negative value that can be turned into an error message by calling <b><a href="/docs/linux/man/3-pmierrstr/">pmiErrStr</a></b>(3).</p> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/3-logimport/">LOGIMPORT</a></b>(3), <b><a href="/docs/linux/man/3-pmierrstr/">pmiErrStr</a></b>(3) and <b><a href="/docs/linux/man/3-pmistart/">pmiStart</a></b>(3).</p>
