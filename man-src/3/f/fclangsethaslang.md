---
title: "fclangsethaslang(3)"
name: "fclangsethaslang"
section: "3"
letter: "f"
url: "/docs/linux/man/3-fclangsethaslang/"
description: "FcLangSetHasLang – test langset for language support"
---

<p>FcLangSetHasLang – test langset for language support</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;fontconfig/fontconfig.h&gt;
FcLangResult FcLangSetHasLang (const FcLangSet *ls, const FcChar8 *lang);</code></pre><h2>DESCRIPTION</h2>
<p><b>FcLangSetHasLang</b> checks whether <i>ls</i> supports <i>lang</i>. If <i>ls</i> has a matching language and territory pair, this function returns FcLangEqual. If <i>ls</i> has a matching language but differs in which territory that language is for, this function returns FcLangDifferentTerritory. If <i>ls</i> has no matching language, this function returns FcLangDifferentLang.</p>
