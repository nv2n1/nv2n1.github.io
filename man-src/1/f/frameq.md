---
title: "frameq(1)"
name: "frameq"
section: "1"
letter: "f"
url: "/docs/linux/man/1-frameq/"
description: "frameq – Classify frames from a directory"
---

<p>frameq – Classify frames from a directory</p> <h2>SYNOPSIS</h2>
<pre><code>frameq &lt;directory_name&gt;</code></pre><h2>DESCRIPTION</h2>
<p><b>frameq</b> is aimed at classifying lists of frames a bit like the DO and RBS do. The aim is to put frames produced by the same template execution together.</p> <h2>ALGORITHM</h2>
<p>The classification is using the TPl.NEXP and TPL.EXPNO to identify the sequences of frames. The TPL.ID keyword is also used.</p> <h2>OPTIONS</h2>
<p>None</p> <h2>FILES</h2>
<p>Files shall all comply with FITS format and contain keyword like TPL keys.</p>
