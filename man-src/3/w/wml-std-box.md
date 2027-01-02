---
title: "wml::std::box(3)"
name: "wml-std-box"
section: "3"
letter: "w"
url: "/docs/linux/man/3-wml-std-box/"
description: "wml::std::box – Easily Create Rectangular Box"
---

<p>wml::std::box – Easily Create Rectangular Box</p> <h2>SYNOPSIS</h2>
<pre><code> #use wml::std::box
 &lt;box [attributes]&gt;
 ...
 &lt;/box&gt;</code></pre><h2>DESCRIPTION</h2>
<p>The &quot;&lt;box&gt;&quot; container tag puts its body into a nice rectangular box which itself is build via a HTML &quot;&lt;table&gt;&quot; construct.</p> <h2>ATTRIBUTES</h2>
<dl> 
<dt>&quot;header&quot;</dt> 
<dd>This attribute switches between two totally different box variants. When it is present, a headlined box is created by the use of one single table but with space GIFs. When this attribute is missing a standard box is created by the use of two nested tables but without any space GIFs.</dd> 
<dt>&quot;bgcolor&quot;</dt> 
<dd>This sets the background color of the box.</dd> 
<dt>&quot;fgcolor&quot;</dt> 
<dd>This sets the foreground (text) color of the box.</dd> 
<dt>&quot;bdcolor&quot;</dt> 
<dd>This sets the color for the border of the box. The effect of this attribute is the automatic generation of a nested table construct to achieve the optical effect.</dd> 
<dt>&quot;bdspace&quot;</dt> 
<dd>This sets the space between the border and the body of the box in pixels. Default is 4 pixel.</dd> 
<dt>&quot;bdwidth&quot;</dt> 
<dd>This sets the border width in pixels. Default is 1 pixel.</dd> 
<dt>&quot;width&quot;</dt> 
<dd>This sets the total table width in pixels. Default is no specific width for the standard box and 300 pixels for the headlined box (because the headlined variant needs to know a fixed size to create the GIFs accordingly).</dd> 
<dt>&quot;summary&quot;</dt> 
<dd>Add a description of this table. This attribute is recommended in HTML 4.0.</dd>
</dl> <h2>EXAMPLE</h2>
<pre> &lt;box bdcolor=&quot;#000000&quot; bdwidth=1 bdspace=10
      bgcolor=&quot;#ffffff&quot; fgcolor=&quot;#000000&quot;&gt;
 Foo Bar Quux
 &lt;/box&gt;
 &lt;box header=&quot;Foo Bar Quux Header&quot;
      bdcolor=&quot;#000000&quot; bdwidth=1 bdspace=10
      bgcolor=&quot;#ffffff&quot; fgcolor=&quot;#000000&quot;&gt;
 Foo Bar Quux
 &lt;/box&gt;
</pre> <h2>AUTHOR</h2>
<pre> Ralf S. Engelschall
 rse@engelschall.com
 www.engelschall.com
</pre> <h2>REQUIRES</h2>
<pre> Internal: P1, P2
</pre> <h2>SEE ALSO</h2>
<p>HTML &quot;&lt;table&gt;&quot; tag.</p>
