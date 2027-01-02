---
title: "wml::fmt::text(3)"
name: "wml-fmt-text"
section: "3"
letter: "w"
url: "/docs/linux/man/3-wml-fmt-text/"
description: "wml::fmt::text – Plain ASCII with Special Formatting Semantic"
---

<p>wml::fmt::text – Plain ASCII with Special Formatting Semantic</p> <h2>SYNOPSIS</h2>
<pre><code> #use wml::fmt::text
 &lt;: print &amp;wml_fmt_text({ FILE =&gt; $file, OPTIONS =&gt; '--xhtml', ...}); :&gt;
 &lt;text notypo&gt;
 FOO
 ===
 1. bar
 2. quux
    a. baz
    b. foo
 ...
 &lt;/text&gt;</code></pre><h2>DESCRIPTION</h2>
<p>The usage is simple: Surround the text with the &quot;&lt;text&gt;&quot; container tag and then just write plain ASCII text inside it. The corresponding HTML code is created via <i>txt2html</i>(3), a filter which gives the ASCII text nice formatting semantic which control the HTML result.</p>
<p>If <b>OPTIONS</b> field is specified, a newer <i>txt2html</i>(1) filter is called instead of <i>txt2html</i>, which is dead upstream. This allows for instance generation of XHTML markup.</p>
<p>The core conversion function is <b>wml_fmt_text()</b> which also can be used by other include files.</p> <h2>ATTRIBUTES</h2>
<p>These attributes can be used both in the &quot;&lt;text&gt;&quot; tag (in lowercase letters) and in &quot;wml_fmt_text&quot;'s arguments, as shown in the examples above.</p>
<dl> 
<dt>&quot;NOTYPO&quot;</dt> 
<dd>By default, font commands are added to headings to highlight them. This attribute prevents alteration of <i>txt2html</i>'s output.</dd> 
<dt>&quot;OPTIONS=<i>str</i>&quot;</dt> 
<dd>This attribute performs two actions: select <i>txt2html</i> as a filter instead of <i>txt2html</i>, and make <i>str</i> arguments be passed literally on the command line of <i>txt2html</i>.</dd>
</dl> <h2>AUTHOR</h2>
<pre> Ralf S. Engelschall
 rse@engelschall.com
 www.engelschall.com
</pre> <h2>REQUIRES</h2>
<pre> Internal: P1, P2, P3, txt2html (WML)
 External: --
</pre> <h2>SEE ALSO</h2>
<p><b>txt2html</b>(1)</p>
