---
title: "mini18n(3)"
name: "mini18n"
section: "3"
letter: "m"
url: "/docs/linux/man/3-mini18n/"
description: "mini18n – translates strings"
---

<p>mini18n – translates strings</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;mini18n.h&gt;
const char * mini18n(const char * source);
const char * mini18n_with_conversion(const char * source, unsigned int format);</code></pre><h2>DESCRIPTION</h2>
<p><b>mini18n()</b> searches for <i>source</i> in the currently loaded translation and returns the translated value if it's found. In this case, the returned string points to a mini18n internal buffer and thus should not be<b> free()</b>'d or modified in any way. If <i>source</i> is not found or no translation is loaded, the <i>source</i> string is returned.</p>
<p><b>mini18n_with_conversion()</b> do the same as <b>mini18n()</b> but also converts the returned to the specified <i>format</i>. Another difference is that the returned string is always converted to the <i>format</i>. For now the only possible value of <i>format</i> is <b>MINI18N_UTF16</b> and is only implemented for the Windows operating system.</p>
 <h2>RETURN VALUE</h2>
<p>The translated string if successul and the source string otherwise.</p>
