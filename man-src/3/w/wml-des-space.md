---
title: "wml::des::space(3)"
name: "wml-des-space"
section: "3"
letter: "w"
url: "/docs/linux/man/3-wml-des-space/"
description: "wml::des::space – Layout Space"
---

<p>wml::des::space – Layout Space</p> <h2>SYNOPSIS</h2>
<pre><code> #use wml::des::space
 &lt;space [width=X] [height=Y]&gt;
 &lt;hspace X&gt;
 &lt;vspace Y&gt;
 &lt;over X&gt;
 &lt;/over&gt;</code></pre><h2>DESCRIPTION</h2>
<p>These are high-level layouting tags for preserving whitespace which use the &quot;&lt;imgdot&gt;&quot; tag from <b>wml::des::imgdot</b>(3). Use them to create whitespace on a webpage.</p>
<dl> 
<dt>&quot;&lt;space&quot; [&quot;width=&quot;X] [&quot;height=&quot;Y]&quot;&gt;&quot;</dt> 
<dd>Creates a 1pt transparent dot-image and resizes it to the size X times Y in points, so a rectangular white area if size XxY is the effect.</dd> 
<dt>&quot;&lt;hspace&quot; X&quot;&gt;&quot;</dt> 
<dd>Creates a horizontal line, i.e. a rectangular area of size Xx1.</dd> 
<dt>&quot;&lt;vspace&quot; Y&quot;&gt;&quot;</dt> 
<dd>Creates a vertical line, i.e. a rectangular area of size 1xY.</dd> 
<dt>&quot;&lt;over&quot; X&quot;&gt;&quot;...&quot;&lt;/over&gt;&quot;</dt> 
<dd>This pushs over contained body X pixels to the right.</dd>
</dl> <h2>AUTHOR</h2>
<pre> Ralf S. Engelschall
 rse@engelschall.com
 www.engelschall.com
</pre> <h2>REQUIRES</h2>
<pre> Internal: P1, P2, wml::des::imgdot (WML)
</pre> <h2>SEE ALSO</h2>
<p><b>wml::des::imgdot</b>(3)</p>
