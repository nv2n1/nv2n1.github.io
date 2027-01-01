---
title: "pmPathSeparator(3)"
name: "pmpathseparator"
section: "3"
letter: "p"
url: "/docs/linux/man/3-pmpathseparator/"
description: "pmPathSeparator – return the filesystem path separator character"
---

<p><b>pmPathSeparator</b> - return the filesystem path separator character</p> <h2>C SYNOPSIS</h2>
<p><b>#include &lt;pcp/pmapi.h&gt;</b></p>
<p>int pmPathSeparator(void);</p>
<p>cc ... -lpcp</p> <h2>DESCRIPTION</h2>
<p><b>pmPathSeparator</b> is a convenience method that returns ``/'' in the civilized world. For Windows platforms you may get ``/'' or ``\'' depending on the run-time environment.</p>
<p>The most common use scenario is to use <b>pmPathSeparator</b> to construct the full pathname for a file from a known directory name and a relative file name.</p>
