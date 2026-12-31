---
title: "unicode_default_chset(3)"
name: "unicode_default_chset"
section: "3"
letter: "u"
url: "/docs/linux/man/3-unicode_default_chset/"
description: "unicode_default_chset, unicode_locale_chset – return the system character set name"
---

<p>unicode_default_chset, unicode_locale_chset – return the system character set name</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;courier-unicode.h&gt;
const char *unicode_default_chset(void);
const char *unicode_locale_chset(void);</code></pre><h2>DESCRIPTION</h2>
<p><b>unicode_default_chset</b>() returns the name of the system environment character set (usually “nl_langinfo(CODESET)”, or from some suitable environment variable). <b>unicode_locale_chset</b>() returns the name of the current application locale's character set.</p> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/7-courier-unicode/">courier-unicode</a></b>(7), <b><a href="/docs/linux/man/3-unicode_convert_tocase/">unicode_convert_tocase</a></b>(3).</p> <h2>AUTHOR</h2>
<p><b>Sam Varshavchik</b></p>
<p>Author</p>
