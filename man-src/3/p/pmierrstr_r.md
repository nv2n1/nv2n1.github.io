---
title: "pmiErrStr_r(3)"
name: "pmierrstr_r"
section: "3"
letter: "p"
url: "/docs/linux/man/3-pmierrstr_r/"
description: "pmiErrStr, pmiErrStr_r – convert a LOGIMPORT error code into a string"
---

<p><b>pmiErrStr</b>, <b>pmiErrStr_r</b> - convert a LOGIMPORT error code into a string</p> <h2>C SYNOPSIS</h2>
<p><b>#include &lt;pcp/pmapi.h&gt;</b> <br/> #include &lt;pcp/import.h&gt;</p>
<p>const char *pmiErrStr(int <i>code</i>); <br/> char *pmiErrStr_r(int <i>code</i>, char <i>buf</i>, int <i>buflen</i>);</p>
<p>cc ... -lpcp_import -lpcp</p> <h2>Perl SYNOPSIS</h2>
<p><b>use PCP::LogImport;</b></p>
<p>pmiErrStr($<i>code</i>);</p> <h2>DESCRIPTION</h2>
<p>As part of the Performance Co-Pilot Log Import API (see <b><a href="/docs/linux/man/3-logimport/">LOGIMPORT</a></b>(3)), <b>pmiErrStr</b> translates error codes returned from the other routines in the Log Import library into printable error messages.</p>
<p><i>code</i> would normally have a negative value. As a special case, if <i>code</i> is -1 then the error code returned from the last routine called in the LOGIMPORT library for this context will be used.</p>
<p>The <b>pmiErrStr_r</b> function does the same, but stores the result in a user-supplied buffer <i>buf</i> of length <i>buflen</i>, which should have room for at least <b>PMI_MAXERRMSGLEN</b> bytes.</p>
<p>The set of possible error codes and messages is all those defined by <b><a href="/docs/linux/man/3-pmerrstr/">pmErrStr</a></b>(3) and <b><a href="/docs/linux/man/3-pcpintro/">PCPIntro</a></b>(3), plus the additional ones defined in <b>&lt;pcp/import.h&gt;</b> with error code names of the form <b>PMI_ERR_....</b></p> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/3-logimport/">LOGIMPORT</a></b>(3), <b><a href="/docs/linux/man/3-pcpintro/">PCPIntro</a></b>(3) and <b><a href="/docs/linux/man/3-pmerrstr/">pmErrStr</a></b>(3).</p>
