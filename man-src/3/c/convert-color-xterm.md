---
title: "Convert::Color::XTerm(3)"
name: "convert-color-xterm"
section: "3"
letter: "c"
url: "/docs/linux/man/3-convert-color-xterm/"
description: "\"Convert::Color::XTerm\" – indexed colors used by XTerm"
---

<p>&quot;Convert::Color::XTerm&quot; – indexed colors used by XTerm</p> <h2>SYNOPSIS</h2>
<p>Directly:</p><pre><code>   use Convert::Color::XTerm;
   my $red = Convert::Color::XTerm-&gt;new( 1 );</code></pre><p>Via Convert::Color:</p><pre><code>   use Convert::Color;
   my $cyan = Convert::Color-&gt;new( 'xterm:14' );</code></pre><h2>DESCRIPTION</h2>
<p>This subclass of Convert::Color::RGB8 provides lookup of the colors that <i>xterm</i> uses by default. Note that the module is not intelligent enough to actually parse the XTerm configuration on a machine, nor to query a running terminal for its actual colors. It simply implements the colors that are present as defaults in the XTerm source code.</p>
<p>It implements the complete 256-color model in XTerm. This range consists of:</p>
<ul> <li>0-7: The basic VGA colors, dark intensity. 7 is a &quot;dark&quot; white, i.e. a light grey.</li> <li>8-15: The basic VGA colors, light intensity. 8 represents a &quot;light&quot; black, i.e. a dark grey.</li> <li>16-231: A 6x6x6 RGB color cube. <p><i>Since version 0.06:</i> This can also be specified as &quot;rgb(R,G,B)&quot; where each of R, G and B can be 0 to 5, or &quot;0%&quot; to &quot;100%&quot;.</p> </li> <li>232-255: 24 greyscale ramp. <p><i>Since version 0.06:</i> This can also be specified as &quot;grey(GREY)&quot;, where GREY is 0 to 23, or &quot;0%&quot; to &quot;100%&quot;.</p> </li>
</ul> <h2>CONSTRUCTOR</h2> <h3>new</h3>
<pre>   $color = Convert::Color::XTerm-&gt;new( $index )
</pre>
<p>Returns a new object to represent the color at that index.</p> <h2>METHODS</h2> <h3>index</h3>
<pre>   $index = $color-&gt;index
</pre>
<p>The index of the XTerm color.</p> <h2>SEE ALSO</h2>
<dl> 
<dt>•</dt> 
<dd>Convert::Color - color space conversions</dd>
</dl> <h2>AUTHOR</h2>
<p>Paul Evans &lt;leonerd@leonerd.org.uk&gt;</p>
