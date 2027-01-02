---
title: "Convert::Color::X11(3)"
name: "convert-color-x11"
section: "3"
letter: "c"
url: "/docs/linux/man/3-convert-color-x11/"
description: "\"Convert::Color::X11\" – named lookup of colors from X11's rgb.txt"
---

<p>&quot;Convert::Color::X11&quot; – named lookup of colors from X11's rgb.txt</p> <h2>SYNOPSIS</h2>
<p>Directly:</p><pre><code>   use Convert::Color::X11;
   my $red = Convert::Color::X11-&gt;new( 'red' );</code></pre><p>Via Convert::Color:</p><pre><code>   use Convert::Color;
   my $cyan = Convert::Color-&gt;new( 'x11:cyan' );</code></pre><h2>DESCRIPTION</h2>
<p>This subclass of Convert::Color::RGB8 provides lookup of color names provided by X11's <i>rgb.txt</i> file.</p> <h2>CLASS METHODS</h2> <h3>colors</h3>
<pre>   @colors = Convert::Color::X11-&gt;colors;
</pre>
<p>Returns a list of the defined color names, in the order they were found in the <i>rgb.txt</i> file.</p>

<pre>   $num_colors = Convert::Color::X11-&gt;colors;
</pre>
<p>When called in scalar context, this method returns the count of the number of defined colors.</p> <h2>CONSTRUCTOR</h2> <h3>new</h3>
<pre>   $color = Convert::Color::X11-&gt;new( $name );
</pre>
<p>Returns a new object to represent the named color.</p> <h2>METHODS</h2> <h3>name</h3>
<pre>   $name = $color-&gt;name;
</pre>
<p>The name of the VGA color.</p> <h2>SEE ALSO</h2>
<dl> 
<dt>•</dt> 
<dd>Convert::Color - color space conversions</dd>
</dl> <h2>AUTHOR</h2>
<p>Paul Evans &lt;leonerd@leonerd.org.uk&gt;</p>
