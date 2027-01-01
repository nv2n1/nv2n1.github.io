---
title: "function::cve_tmpdisable(3)"
name: "function-cve_tmpdisable"
section: "3"
letter: "f"
url: "/docs/linux/man/3-function-cve_tmpdisable/"
description: "function::cve_tmpdisable – Disable the cve livepatch"
---

<p>function::cve_tmpdisable – Disable the cve livepatch</p> <h2>SYNOPSIS</h2>
<pre><code>    cve_tmpdisable(duration:long)</code></pre><h2>ARGUMENTS</h2>
<p><i>duration</i></p>
<p>The number of seconds to disable</p> <h2>DESCRIPTION</h2>
<p>This function temporarily disables the conditionals which use cve_enabled_p for duration seconds. If duration is -1, disable the livepatch until reenabled.</p> <h2>SEE ALSO0</h2>
<p><i>tapset::livepatch</i>(3stap)</p>
