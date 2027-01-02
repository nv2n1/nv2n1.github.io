---
title: "wml::fmt::isolatin(3)"
name: "wml-fmt-isolatin"
section: "3"
letter: "w"
url: "/docs/linux/man/3-wml-fmt-isolatin/"
description: "wml::fmt::isolatin – ISO-Latin-1 to HTML Entity Conversion"
---

<p>wml::fmt::isolatin – ISO-Latin-1 to HTML Entity Conversion</p> <h2>SYNOPSIS</h2>
<pre><code>  #use wml::fmt::isolatin [global]
  &lt;isolatin&gt;
  Text with ISO latin 1 characters
  for instance german umlauts: ``�������''
  &lt;/isolatin&gt;</code></pre><h2>DESCRIPTION</h2>
<p>This creates an area substitution with Pass 6 (asubst) for all ISO-Latin-1 characters to their corresponding HTML entities. Note that this is not really necessary because HTML 3.2 states that every browser has to understand ISO-Latin-1 characters. So there is no real need to encode them with this container tag. But it is safe, because the result is 7Bit which can be transferred over more mediums then the 8 Bit version with ISO-Latin-1 characters.</p>
<p>When adding the &quot;global&quot; argument, the complete document gets automatically encapsulated into a &quot;&lt;isolatin&gt;&quot; container.</p> <h2>AUTHOR</h2>
<pre> Ralf S. Engelschall
 rse@engelschall.com
 www.engelschall.com
</pre> <h2>REQUIRES</h2>
<pre> Internal: P1, P2, P6
 External: --
</pre> <h2>SEE ALSO</h2>
<p>ISO Latin 1 character table</p>
