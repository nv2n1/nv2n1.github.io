---
title: "unicode_script(3)"
name: "unicode_script"
section: "3"
letter: "u"
url: "/docs/linux/man/3-unicode_script/"
description: "unicode_script – unicode script property"
---

<p>unicode_script – unicode script property</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;courier-unicode.h&gt;
unicode_script_t unicode_script(char32_t ch);</code></pre><h2>DESCRIPTION</h2>
<p><b>unicode_script</b>() looks up the “script” property of the specified unicode character, and returns it. The unicode_script_t enumeration encodes possible unicode script values. unicode_script_unknown gets returned for a unicode character with an unknown script property.</p> <h2>SEE ALSO</h2>
<p><b>TR-24</b>[1], <b><a href="/docs/linux/man/7-courier-unicode/">courier-unicode</a></b>(7).</p> <h2>AUTHOR</h2>
<p><b>Sam Varshavchik</b></p>
<p>Author</p> <h2>NOTES</h2>
<dl> 
<dt> 1.</dt> 
<dd>TR-24</dd>
</dl>
<p>https://www.unicode.org/reports/tr24/tr24-39.html</p>
