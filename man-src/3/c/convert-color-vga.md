---
title: "Convert::Color::VGA(3)"
name: "convert-color-vga"
section: "3"
letter: "c"
url: "/docs/linux/man/3-convert-color-vga/"
description: "\"Convert::Color::VGA\" – named lookup for the basic VGA colors"
---

<p>&quot;Convert::Color::VGA&quot; – named lookup for the basic VGA colors</p> <h2>SYNOPSIS</h2>
<p>Directly:</p><pre><code>   use Convert::Color::VGA;
   my $red = Convert::Color::VGA-&gt;new( 'red' );
   # Can also use index
   my $black = Convert::Color::VGA-&gt;new( 0 );</code></pre><p>Via Convert::Color:</p><pre><code>   use Convert::Color;
   my $cyan = Convert::Color-&gt;new( 'vga:cyan' );</code></pre><h2>DESCRIPTION</h2>
<p>This subclass of Convert::Color::RGB provides predefined colors for the 8 basic VGA colors. Their names are</p>

<pre>   black
   red
   green
   yellow
   blue
   magenta
   cyan
   white
</pre>
<p>They may be looked up either by name, or by numerical index within this list.</p> <h2>CONSTRUCTOR</h2> <h3>new</h3>
<pre>   $color = Convert::Color::VGA-&gt;new( $name );
</pre>
<p>Returns a new object to represent the named color.</p>

<pre>   $color = Convert::Color::VGA-&gt;new( $index );
</pre>
<p>Returns a new object to represent the color at the given index.</p> <h2>METHODS</h2> <h3>index</h3>
<pre>   $index = $color-&gt;index;
</pre>
<p>The index of the VGA color.</p> <h3>name</h3>
<pre>   $name = $color-&gt;name;
</pre>
<p>The name of the VGA color.</p> <h2>SEE ALSO</h2>
<dl> 
<dt>•</dt> 
<dd>Convert::Color - color space conversions</dd>
</dl> <h2>AUTHOR</h2>
<p>Paul Evans &lt;leonerd@leonerd.org.uk&gt;</p>
