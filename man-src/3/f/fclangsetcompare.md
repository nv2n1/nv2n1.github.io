---
title: "fclangsetcompare(3)"
name: "fclangsetcompare"
section: "3"
letter: "f"
url: "/docs/linux/man/3-fclangsetcompare/"
description: "FcLangSetCompare – compare language sets"
---

<p>FcLangSetCompare – compare language sets</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;fontconfig/fontconfig.h&gt;
FcLangResult FcLangSetCompare (const FcLangSet *ls_a, const FcLangSet *ls_b);</code></pre><h2>DESCRIPTION</h2>
<p><b>FcLangSetCompare</b> compares language coverage for <i>ls_a</i> and <i>ls_b</i>. If they share any language and territory pair, this function returns FcLangEqual. If they share a language but differ in which territory that language is for, this function returns FcLangDifferentTerritory. If they share no languages in common, this function returns FcLangDifferentLang.</p>
