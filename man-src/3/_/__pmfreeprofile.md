---
title: "__pmFreeProfile(3)"
name: "__pmfreeprofile"
section: "3"
letter: "_"
url: "/docs/linux/man/3-__pmfreeprofile/"
description: "__pmFreeProfile – free a PMAPI instance profile"
---

<p><b>__pmFreeProfile</b> - free a PMAPI instance profile</p> <h2>C SYNOPSIS</h2>
<p><b>#include &quot;pmapi.h&quot;</b> <br/> #include &quot;libpcp.h&quot;</p>
<p>void __pmFreeProfile(pmProfile *<i>prof</i>);</p>
<p>cc ... -lpcp</p> <h2>CAVEAT</h2>
<p>This documentation is intended for internal Performance Co-Pilot (PCP) developer use.</p>
<p>These interfaces are not part of the PCP APIs that are guaranteed to remain fixed across releases, and they may not work, or may provide different semantics at some point in the future.</p> <h2>DESCRIPTION</h2>
<p><b>__pmFreeProfile</b> frees the storage for the PMAPI instance profile <i>prof</i>, assuming the storage was allocated using <b><a href="/docs/linux/man/3-malloc/">malloc</a></b>(3) according to the scheme used in <b>__pmDecodeProfile</b>(3).</p> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/3-malloc/">malloc</a></b>(3), <b><a href="/docs/linux/man/3-pmapi/">PMAPI</a></b>(3) and <b>__pmDecodeProfile</b>(3).</p>
