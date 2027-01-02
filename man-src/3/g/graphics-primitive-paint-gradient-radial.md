---
title: "Graphics::Primitive::Paint::Gradient::Radial(3)"
name: "graphics-primitive-paint-gradient-radial"
section: "3"
letter: "g"
url: "/docs/linux/man/3-graphics-primitive-paint-gradient-radial/"
description: "Graphics::Primitive::Paint::Gradient::Radial – Radial color blending"
---

<p>Graphics::Primitive::Paint::Gradient::Radial – Radial color blending</p> <h2>DESCRIPTION</h2>
<p>Graphics::Primitive::Paint::Gradient::Radial is a color blend between two circles.</p> <h2>SYNOPSIS</h2>
<pre><code>  use Graphics::Primitive::Paint::Gradient::Radial;
  my $gradient = Graphics::Primitive::Gradient::Radial-&gt;new(
      start =&gt; Geometry::Primitive::Circle-&gt;new(
          origin =&gt; 0, 0,
          radius =&gt; 5
      ),
      end =&gt; Geometry::Primitive::Circle-&gt;new(
          origin =&gt; 50, 25,
          radius =&gt; 5
      )
  );
  $gradient-&gt;add_stop(0.0, $color1);
  $gradient-&gt;add_stop(1.0, $color2);</code></pre><h2>METHODS</h2> <h3>Constructor</h3>
<dl> 
<dt><i>new</i></dt> 
<dd>Creates a new Graphics::Primitive::Gradient</dd>
</dl> <h3>Instance Methods</h3>
<dl> 
<dt><i>add_stop</i></dt> 
<dd>Adds a color stop at the specified position</dd> 
<dt><i>colors</i></dt> 
<dd>Hashref of colors and their stops. The stops are the keys.</dd> 
<dt><i>end</i></dt> 
<dd>The &quot;end&quot; circle.</dd> 
<dt><i>start</i></dt> 
<dd>The &quot;start&quot; circle.</dd> 
<dt><i>stop_count</i></dt> 
<dd>Count of stops added to this Gradient.</dd> 
<dt><i>stops</i></dt> 
<dd>Get the keys of all color stops.</dd>
</dl> <h2>AUTHOR</h2>
<p>Cory Watson &lt;gphat@cpan.org&gt;</p> <h2>COPYRIGHT &amp; LICENSE</h2>
<p>Copyright 2008-2010 by Cory G Watson.</p>
<p>You can redistribute and/or modify this code under the same terms as Perl itself.</p>
