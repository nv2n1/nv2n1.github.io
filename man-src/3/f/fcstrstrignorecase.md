---
title: "fcstrstrignorecase(3)"
name: "fcstrstrignorecase"
section: "3"
letter: "f"
url: "/docs/linux/man/3-fcstrstrignorecase/"
description: "FcStrStrIgnoreCase – locate UTF-8 substring ignoring case"
---

<p>FcStrStrIgnoreCase – locate UTF-8 substring ignoring case</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;fontconfig/fontconfig.h&gt;
FcChar8 * FcStrStrIgnoreCase (const FcChar8 *s1, const FcChar8 *s2);</code></pre><h2>DESCRIPTION</h2>
<p>Returns the location of <i>s2</i> in <i>s1</i>, ignoring case. Returns NULL if <i>s2</i> is not present in <i>s1</i>. This test is case-insensitive for all proper UTF-8 encoded strings.</p>
