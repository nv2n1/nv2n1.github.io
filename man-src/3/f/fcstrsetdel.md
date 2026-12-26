---
title: "fcstrsetdel(3)"
name: "fcstrsetdel"
section: "3"
letter: "f"
url: "/docs/linux/man/3-fcstrsetdel/"
description: "FcStrSetDel – delete from a string set"
---

<p>FcStrSetDel – delete from a string set</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;fontconfig/fontconfig.h&gt;
FcBool FcStrSetDel (FcStrSet *set, const FcChar8 *s);</code></pre><h2>DESCRIPTION</h2>
<p>Removes <i>s</i> from <i>set</i>, returning FcTrue if <i>s</i> was a member else FcFalse.</p>
