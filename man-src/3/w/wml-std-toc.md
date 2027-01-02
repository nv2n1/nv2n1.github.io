---
title: "wml::std::toc(3)"
name: "wml-std-toc"
section: "3"
letter: "w"
url: "/docs/linux/man/3-wml-std-toc/"
description: "wml::std::toc – Table of Contents Generation"
---

<p>wml::std::toc – Table of Contents Generation</p> <h2>SYNOPSIS</h2>
<pre><code> #use wml::std::toc [style={pre,nbsp,hspace,ul,ol} [type=...]]
 &lt;toc&gt;
 &lt;hN&gt;...&lt;/hN&gt;
 &lt;toc_hN ...&gt;...&lt;/toc_hN&gt;</code></pre><h2>DESCRIPTION</h2>
<p>This creates a table of contents which can be inserted at any point (even more than once) by the &quot;&lt;toc&gt;&quot; tag. The contents gets created out of all header tags ``&quot;&lt;hN&gt;&quot;'' where ``N'' also controls the indention in the table of contents.</p>
<p>Alternatively you can use the &quot;&lt;toc_hN&gt;&quot; tags to insert its body (can be empty!) at the current location and into the Table Of Contents. If specified, the &quot;alt&quot; attribute is included into the ToC instead of the body.</p> <h2>STYLES</h2>
<p>You may specify any of the five styles &quot;pre&quot;, &quot;nbsp&quot;, &quot;hspace&quot;, &quot;ul&quot; and &quot;ol&quot;. The last two accept special options to render HTML lists. With &quot;style=ol&quot;, you may choose types 1, &quot;A&quot;, &quot;a&quot;, &quot;i&quot; and &quot;I&quot; whereas &quot;style=ul&quot; provides &quot;d&quot;, &quot;c&quot; and &quot;s&quot; for respectively discs, circles and squares.</p> <h2>EXAMPLE</h2>
<p>Below is an example to render the Table of Contents with HTML &quot;&lt;pre&gt;&quot; tag.</p>

<pre> #use wml::std::toc style=pre
 #use wml::std::page
 &lt;page&gt;
 &lt;h1&gt;Chapter 1&lt;/h1&gt;
 &lt;h2&gt;Section 1&lt;/h2&gt;
 &lt;h2&gt;Section 2&lt;/h2&gt;
 &lt;h1&gt;Chapter 2&lt;/h1&gt;
 &lt;h2&gt;Section 1&lt;/h2&gt;
 &lt;h2&gt;Section 2&lt;/h2&gt;
 &lt;toc&gt;
</pre>
<p>Play and choose your favorite!</p>

<pre> #use wml::std::toc style=ol type=A1ai
</pre>
<p>or</p>

<pre> #use wml::std::toc style=ul type=dssccc
</pre> <h2>AUTHORS</h2>
<pre> Ralf S. Engelschall
 rse@engelschall.com
 www.engelschall.com
 Denis Barbier
 barbier@engelschall.com
</pre> <h2>REQUIRES</h2>
<pre> Internal: P1, P2, P5, P6
</pre> <h2>SEE ALSO</h2>
<p>HTML &quot;&lt;Hx&gt;&quot; &quot;&lt;UL&gt;&quot; &quot;&lt;OL&gt;&quot; tags.</p>
