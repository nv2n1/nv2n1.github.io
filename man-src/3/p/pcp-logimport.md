---
title: "PCP::LogImport(3)"
name: "pcp-logimport"
section: "3"
letter: "p"
url: "/docs/linux/man/3-pcp-logimport/"
description: "PCP::LogImport – Perl module for importing performance data to create a Performance Co-Pilot archive"
---

<p>PCP::LogImport – Perl module for importing performance data to create a Performance Co-Pilot archive</p> <h2>SYNOPSIS</h2>
<pre><code>  use PCP::LogImport;</code></pre><h2>DESCRIPTION</h2>
<p>The PCP::LogImport module contains the language bindings for building Perl applications that import performance data from a file or real-time source and create a Performance Co-Pilot (PCP) archive suitable for use with the PCP tools.</p>
<p>The routines in this module provide wrappers around the libpcp_import library and some of the routines from the libpcp library.</p> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/3-pmiaddinstance/">pmiAddInstance</a></b>(3), <b><a href="/docs/linux/man/3-pmiaddmetric/">pmiAddMetric</a></b>(3), <b><a href="/docs/linux/man/3-pmiend/">pmiEnd</a></b>(3), <b><a href="/docs/linux/man/3-pmierrstr/">pmiErrStr</a></b>(3), <b><a href="/docs/linux/man/3-pmigethandle/">pmiGetHandle</a></b>(3), <b><a href="/docs/linux/man/3-pmiid/">pmiID</a></b>(3), <b>pmID_build</b>(3), <b>pmid_build</b>(3), <b>pmiInDom</b>(3), <b>pmInDom_build</b>(3), <b><a href="/docs/linux/man/3-pmiputresult/">pmiPutResult</a></b>(3), <b><a href="/docs/linux/man/3-pmiputvalue/">pmiPutValue</a></b>(3), <b><a href="/docs/linux/man/3-pmiputvaluehandle/">pmiPutValueHandle</a></b>(3), <b><a href="/docs/linux/man/3-pmiputmark/">pmiPutMark</a></b>(3), <b>pmiPutText</b>(3), <b>pmiPutLabel</b>(3), <b><a href="/docs/linux/man/3-pmistart/">pmiStart</a></b>(3), <b><a href="/docs/linux/man/3-pmisethostname/">pmiSetHostname</a></b>(3), <b><a href="/docs/linux/man/3-pmisettimezone/">pmiSetTimezone</a></b>(3), <b>pmiSetVersion</b>(3), <b>pmiUnits</b>(3), <b>pmiExtraUnits</b>(3), <b><a href="/docs/linux/man/3-pmiusecontext/">pmiUseContext</a></b>(3), <b><a href="/docs/linux/man/3-pmiwrite/">pmiWrite</a></b>(3) and <b>pmSetDebug</b>(3).</p>
<p>The PCP mailing list pcp@groups.io can be used for questions about this module.</p>
<p>Further details can be found at https://pcp.io</p> <h2>AUTHOR</h2>
<p>Ken McDonell, &lt;kenj@kenj.id.au&gt;</p>
<p>Copyright (C) 2010 by Ken McDonell. Copyright (C) 2018,2022 Red Hat.</p>
<p>This library is free software; you can redistribute it and/or modify it under the terms of the GNU General Public License, version 2 (see the &quot;COPYING&quot; file in the PCP source tree for further details).</p>
