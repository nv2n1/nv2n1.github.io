---
title: "wml::std::href(3)"
name: "wml-std-href"
section: "3"
letter: "w"
url: "/docs/linux/man/3-wml-std-href/"
description: "wml::std::href – Enhanced Hyperlink"
---

<p>wml::std::href – Enhanced Hyperlink</p> <h2>SYNOPSIS</h2>
<pre><code> #use wml::std::href
 &lt;href url="..." [name="..."] [image="..."] [hint="..."] [target="..."]&gt;</code></pre><h2>DESCRIPTION</h2>
<p>This is an interface to the standard HTML anchor tag (&quot;&lt;a href=&quot;...&quot;&gt;...&lt;/a&gt;&quot;). The intended use of &quot;&lt;href&gt;&quot; is to simplify the creation of hyperlinks. The following</p>

<pre>  &lt;href url=&quot;THE://URL&quot;&gt;
  &lt;href url=&quot;THE://URL&quot; name=&quot;THE_NAME&quot;&gt;
  &lt;href url=&quot;THE://URL&quot; image=&quot;THE_IMG.EXT&quot;&gt;
  &lt;href url=&quot;THE://URL&quot; name=&quot;THE_NAME&quot; image=&quot;THE_IMG.EXT&quot;&gt;
  &lt;href url=&quot;THE://URL&quot; hint=&quot;THE_HINT&quot;&gt;
  &lt;href url=&quot;THE://URL&quot; name=&quot;THE_NAME&quot; image=&quot;THE_IMG.EXT&quot; hint=&quot;THE_HINT&quot;&gt;
</pre>
<p>gets expanded to</p>

<pre>  &lt;a href=&quot;THE://URL&quot;&gt;&lt;tt&gt;THE://URL&lt;/tt&gt;&lt;/a&gt;
  &lt;a href=&quot;THE://URL&quot;&gt;THE_NAME&lt;/a&gt;
  &lt;a href=&quot;THE://URL&quot;&gt;&lt;img src=&quot;THE_IMG.EXT&quot; alt=&quot;THE://URL&quot; border=&quot;0&quot;&gt;&lt;/a&gt;
  &lt;a href=&quot;THE://URL&quot;&gt;&lt;img src=&quot;THE_IMG.EXT&quot; alt=&quot;THE_NAME&quot; border=&quot;0&quot;&gt;&lt;/a&gt;
  &lt;a href=&quot;THE://URL&quot; onmouseover=&quot;self.status='THE_HINT';return true&quot; onmouseout=&quot;self.status='';return true&quot; onfocus=&quot;self.status='THE_HINT';return true&quot; onblur=&quot;self.status='';return true&quot;&gt;&lt;tt&gt;THE://URL&lt;/tt&gt;&lt;/a&gt;
  &lt;a href=&quot;THE://URL&quot; onmouseover=&quot;self.status='THE_HINT';return true&quot; onmouseout=&quot;self.status='';return true&quot; onfocus=&quot;self.status='THE_HINT';return true&quot; onblur=&quot;self.status='';return true&quot;&gt;&lt;img src=&quot;THE_IMG.EXT&quot; alt=&quot;THE_NAME&quot; border=&quot;0&quot;&gt;&lt;/a&gt;
</pre> <h2>AUTHOR</h2>
<pre> Ralf S. Engelschall
 rse@engelschall.com
 www.engelschall.com
</pre> <h2>REQUIRES</h2>
<pre> Internal: P1, P2
 External: --
</pre> <h2>SEE ALSO</h2>
<p>HTML &quot;&lt;a&gt;&quot; and &quot;&lt;img&gt;&quot; tags.</p>
