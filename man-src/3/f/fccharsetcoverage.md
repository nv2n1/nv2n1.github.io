---
title: "fccharsetcoverage(3)"
name: "fccharsetcoverage"
section: "3"
letter: "f"
url: "/docs/linux/man/3-fccharsetcoverage/"
description: "FcCharSetCoverage – DEPRECATED return coverage for a Unicode page"
---

<p>FcCharSetCoverage – DEPRECATED return coverage for a Unicode page</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;fontconfig/fontconfig.h&gt;
FcChar32 FcCharSetCoverage (const FcCharSet *a, FcChar32 page, FcChar32[8] result);</code></pre><h2>DESCRIPTION</h2>
<p>DEPRECATED This function returns a bitmask in <i>result</i> which indicates which code points in <i>page</i> are included in <i>a</i>. <b>FcCharSetCoverage</b> returns the next page in the charset which has any coverage.</p>
