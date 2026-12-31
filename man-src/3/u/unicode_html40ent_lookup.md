---
title: "unicode_html40ent_lookup(3)"
name: "unicode_html40ent_lookup"
section: "3"
letter: "u"
url: "/docs/linux/man/3-unicode_html40ent_lookup/"
description: "unicode_html40ent_lookup – look up unicode character for an HTML 4.0 entity"
---

<p>unicode_html40ent_lookup – look up unicode character for an HTML 4.0 entity</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;courier-unicode.h&gt;
char32_t unicode_html40ent_lookup(const char *entity);</code></pre><h2>DESCRIPTION</h2>
<p><b>unicode_html40ent_lookup</b>() returns the unicode character represented by an HTML 4.0 entity. The <i>entity</i> is a string, such as “quot”, in which case <b>unicode_html40ent_lookup</b>() returns 34.</p>
<p>Additionally, <b>unicode_html40ent_lookup</b>() parses a numerical entity given as “#<i>decimal</i>” or “#x<i>hex</i>”.</p>
<p><b>unicode_html40ent_lookup</b>() returns 0 if the <i>entity</i> is not a known entity that represents a single unicode character.</p> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/7-courier-unicode/">courier-unicode</a></b>(7), <b><a href="/docs/linux/man/3-unicode_convert_tocase/">unicode_convert_tocase</a></b>(3).</p> <h2>AUTHOR</h2>
<p><b>Sam Varshavchik</b></p>
<p>Author</p>
