---
title: "unicode_general_category_lookup(3)"
name: "unicode_general_category_lookup"
section: "3"
letter: "u"
url: "/docs/linux/man/3-unicode_general_category_lookup/"
description: "unicode_general_category_lookup – unicode general category lookup"
---

<p>unicode_general_category_lookup – unicode general category lookup</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;courier-unicode.h&gt;
unicode_general_category_t unicode_general_category_lookup(char32_t c);</code></pre><h2>DESCRIPTION</h2>
<p><b>unicode_general_category_lookup</b>() looks up the Unicode character's general category, from the Unicode character database database. <b>unicode_general_category_lookup</b>() returns one of the UNICODE_GENERAL_CATEGORY_<i>value</i> values.</p> <h2>SEE ALSO</h2>
<p><b>TR-44</b>[1], <b><a href="/docs/linux/man/7-courier-unicode/">courier-unicode</a></b>(7).</p> <h2>AUTHOR</h2>
<p><b>Sam Varshavchik</b></p>
<p>Author</p> <h2>NOTES</h2>
<dl> 
<dt> 1.</dt> 
<dd>TR-44</dd>
</dl>
<p>https://www.unicode.org/reports/tr44/</p>
