---
title: "fclangsetcopy(3)"
name: "fclangsetcopy"
section: "3"
letter: "f"
url: "/docs/linux/man/3-fclangsetcopy/"
description: "FcLangSetCopy – copy a langset object"
---

<p>FcLangSetCopy – copy a langset object</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;fontconfig/fontconfig.h&gt;
FcLangSet * FcLangSetCopy (const FcLangSet *ls);</code></pre><h2>DESCRIPTION</h2>
<p><b>FcLangSetCopy</b> creates a new FcLangSet object and populates it with the contents of <i>ls</i>.</p>
