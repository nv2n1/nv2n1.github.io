---
title: "Imager::Handy(3)"
name: "imager-handy"
section: "3"
letter: "i"
url: "/docs/linux/man/3-imager-handy/"
description: "Imager::Handy – simple access to common functions"
---

<p>Imager::Handy – simple access to common functions</p> <h2>SYNOPSIS</h2>
<pre><code>  use Imager ':handy';
  my $color = NC(255, 0, 0);
  my $font = NF(1.0, 0, 0);</code></pre><h2>DESCRIPTION</h2>
<p>If you use Imager with the &quot;:handy&quot; import tag, it will export a number of functions that can shorter your code.</p>
<dl> 
<dt><b>NC()</b></dt> 
 
<dt><b>newcolor()</b></dt> 
 
<dt><b>newcolour()</b></dt> 
<dd>Create a new Imager::Color object, supplying any parameters to the <b>new()</b> method.  <pre>  my $color = NC('red');
    </pre> </dd> 
<dt><b>NF()</b></dt> 
 
<dt><b>newfont()</b></dt> 
<dd>Create a new Imager::Font object, supplying any parameters to the <b>new()</b> method.  <pre>  my $font = NF(file =&gt; 'foo.ttf');
    </pre> </dd> 
<dt><b>NCF()</b></dt> 
<dd>Create a new Imager::Color::Float object, supplying any parameters to the <b>new()</b> method.  <pre>  my $colorf = NCF(1.0, 0, 0);
    </pre> </dd>
</dl> <h2>BUGS</h2>
<p><b>NC()</b> can be mostly replaced by supplying the color name or other description directly to the drawing method.</p> <h2>AUTHOR</h2>
<p>Tony Cook &lt;tonyc@cpan.org&gt;</p>
