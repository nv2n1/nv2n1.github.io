---
title: "fclangsetdel(3)"
name: "fclangsetdel"
section: "3"
letter: "f"
url: "/docs/linux/man/3-fclangsetdel/"
description: "FcLangSetDel – delete a language from a langset"
---

<p>FcLangSetDel – delete a language from a langset</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;fontconfig/fontconfig.h&gt;
FcBool FcLangSetDel (FcLangSet *ls, const FcChar8 *lang);</code></pre><h2>DESCRIPTION</h2>
<p><i>lang</i> is removed from <i>ls</i>. <i>lang</i> should be of the form Ll-Tt where Ll is a two or three letter language from ISO 639 and Tt is a territory from ISO 3166.</p> <h2>SINCE</h2>
<p>version 2.9.0</p>
