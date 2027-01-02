---
title: "wml::fmt::sdf(3)"
name: "wml-fmt-sdf"
section: "3"
letter: "w"
url: "/docs/linux/man/3-wml-fmt-sdf/"
description: "wml::fmt::sdf – Simple Document Format (SDF)"
---

<p>wml::fmt::sdf – Simple Document Format (SDF)</p> <h2>SYNOPSIS</h2>
<pre><code> #use wml::fmt::sdf
 &lt;: print &amp;wml_fmt_sdf({ FILE =&gt; $file, ... }); :&gt;
 &lt;sdf&gt;
 H1: ...
 ...
 H2: ...
 ...
 &lt;/sdf&gt;</code></pre><h2>DESCRIPTION</h2>
<p>The usage is simple: surround all SDF source text with the &quot;&lt;sdf&gt;&quot; container tag and then just write SDF format inside it as you would do when writing plain SDF documents. The corresponding HTML code is created via SDF's <i>sdf2html</i> filter.</p> <h2>AUTHOR</h2>
<pre> Ralf S. Engelschall
 rse@engelschall.com
 www.engelschall.com
</pre> <h2>REQUIRES</h2>
<pre> Internal: P1, P2, P3
 External: sdf
</pre> <h2>SEE ALSO</h2>
<p><b>sdf</b>(1), http://www.mincom.com/mtr/sdf/</p>
