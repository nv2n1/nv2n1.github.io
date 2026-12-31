---
title: "pmunloadnamespace(3)"
name: "pmunloadnamespace"
section: "3"
letter: "p"
url: "/docs/linux/man/3-pmunloadnamespace/"
description: "pmUnloadNameSpace – unload a local performance metrics name space for an application"
---

<p><b>pmUnloadNameSpace</b> - unload a local performance metrics name space for an application</p> <h2>C SYNOPSIS</h2>
<p><b>#include &lt;pcp/pmapi.h&gt;</b></p>
<p>void pmUnloadNameSpace(void);</p>
<p>cc ... -lpcp</p> <h2>DESCRIPTION</h2>
<p>If one has previously loaded a local Name Space using <b><a href="/docs/linux/man/3-pmloadnamespace/">pmLoadNameSpace</a></b>(3) or <b><a href="/docs/linux/man/3-pmloadasciinamespace/">pmLoadASCIINameSpace</a></b>(3), then calling <b><a href="/docs/linux/man/3-pmunloadnamespace/">pmUnloadNameSpace</a></b>(3) will free up the memory associated with the Name Space and force all subsequent PMNS routine calls to use the distributed PMNS. If <b><a href="/docs/linux/man/3-pmunloadnamespace/">pmUnloadNameSpace</a></b>(3) is called before calling <b><a href="/docs/linux/man/3-pmloadnamespace/">pmLoadNameSpace</a></b>(3) or <b><a href="/docs/linux/man/3-pmloadasciinamespace/">pmLoadASCIINameSpace</a></b>(3), then it will effectively do nothing.</p> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/3-pmapi/">PMAPI</a></b>(3), <b><a href="/docs/linux/man/3-pmloadasciinamespace/">pmLoadASCIINameSpace</a></b>(3), <b><a href="/docs/linux/man/3-pmloadnamespace/">pmLoadNameSpace</a></b>(3) and <b><a href="/docs/linux/man/5-pmns/">PMNS</a></b>(5).</p>
