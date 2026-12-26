---
title: "fclangsethash(3)"
name: "fclangsethash"
section: "3"
letter: "f"
url: "/docs/linux/man/3-fclangsethash/"
description: "FcLangSetHash – return a hash value for a langset"
---

<p>FcLangSetHash – return a hash value for a langset</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;fontconfig/fontconfig.h&gt;
FcChar32 FcLangSetHash (const FcLangSet *ls);</code></pre><h2>DESCRIPTION</h2>
<p>This function returns a value which depends solely on the languages supported by <i>ls</i>. Any language which equals <i>ls</i> will have the same result from <b>FcLangSetHash</b>. However, two langsets with the same hash value may not be equal.</p>
