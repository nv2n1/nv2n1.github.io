---
title: "fclangsetcontains(3)"
name: "fclangsetcontains"
section: "3"
letter: "f"
url: "/docs/linux/man/3-fclangsetcontains/"
description: "FcLangSetContains – check langset subset relation"
---

<p>FcLangSetContains – check langset subset relation</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;fontconfig/fontconfig.h&gt;
FcBool FcLangSetContains (const FcLangSet *ls_a, const FcLangSet *ls_b);</code></pre><h2>DESCRIPTION</h2>
<p><b>FcLangSetContains</b> returns FcTrue if <i>ls_a</i> contains every language in <i>ls_b</i>. <i>ls_a</i> will 'contain' a language from <i>ls_b</i> if <i>ls_a</i> has exactly the language, or either the language or <i>ls_a</i> has no territory.</p>
