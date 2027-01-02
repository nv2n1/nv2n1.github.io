---
title: "Imager::Fill(3)"
name: "imager-fill"
section: "3"
letter: "i"
url: "/docs/linux/man/3-imager-fill/"
description: "Imager::Fill – Creates fill objects for use by most filled area drawing functions."
---

<pre>  Imager::Fill - general fill types
</pre> <h2>SYNOPSIS</h2>
<pre><code>  use Imager;
  use Imager::Fill;
  my $fill1 = Imager::Fill-&gt;new(solid=&gt;$color, combine=&gt;$combine);
  my $fill2 = Imager::Fill-&gt;new(hatch=&gt;'vline2', fg=&gt;$color1, bg=&gt;$color2,
                                dx=&gt;$dx, dy=&gt;$dy);
  my $fill3 = Imager::Fill-&gt;new(fountain=&gt;$type, ...);
  my $fill4 = Imager::Fill-&gt;new(image=&gt;$img, ...);
  my $fill5 = Imager::Fill-&gt;new(type =&gt; "opacity", other =&gt; $fill,
                                opacity =&gt; ...);</code></pre><h2>DESCRIPTION</h2>
<p>Creates fill objects for use by most filled area drawing functions.</p>
<p>All fills are created with the new method.</p>
<dl> 
<dt>new</dt> 
<dd> <pre>  my $fill = Imager::Fill-&gt;new(...);
    </pre> <p>The parameters depend on the type of fill being created. See below for details.</p> </dd>
</dl>
<p>The currently available fills are:</p>
<ul> <li>solid</li> <li>hatch</li> <li>fountain (similar to gradients in paint software)</li> <li>image - fill with an image, possibly transformed</li> <li>opacity - a lower opacity version of some other fill</li>
</ul> <h2>Common options</h2>
<dl> 
<dt>combine</dt> 
<dd>The way in which the fill data is combined with the underlying image. See &quot;Combine Types&quot; in Imager::Draw.</dd>
</dl>
<p>In general colors can be specified as Imager::Color or Imager::Color::Float objects. The fill object will typically store both types and convert from one to the other. If a fill takes 2 color objects they should have the same type.</p> <h3>Solid fills</h3>
<pre>  my $fill = Imager::Fill-&gt;new(solid=&gt;$color, combine =&gt;$combine)
</pre>
<p>Creates a solid fill, the only required parameter is &quot;solid&quot; which should be the color to fill with.</p>
<p>A translucent red fill:</p>

<pre>  my $red = Imager::Fill-&gt;new(solid =&gt; &quot;FF000080&quot;, combine =&gt; &quot;normal&quot;);
</pre> <h3>Hatched fills</h3>
<pre>  my $fill = Imager::Fill-&gt;new(hatch=&gt;$type, fg=&gt;$fgcolor, bg=&gt;$bgcolor,
                               dx=&gt;$dx, $dy=&gt;$dy);
</pre>
<p>Creates a hatched fill. You can specify the following keywords:</p>
<dl> 
<dt>•</dt> 
<dd>&quot;hatch&quot; - The type of hatch to perform, this can either be the numeric index of the hatch (not recommended), the symbolic name of the hatch, or an array of 8 integers which specify the pattern of the hatch. <p>Hatches are represented as cells 8x8 arrays of bits, which limits their complexity.</p> <p>Current hatch names are:</p> </dd>
</dl> <ul> <li>&quot;check1x1&quot;, &quot;check2x2&quot;, &quot;check4x4&quot; - checkerboards at various sizes</li> <li>&quot;vline1&quot;, &quot;vline2&quot;, &quot;vline4&quot; - 1, 2, or 4 vertical lines per cell</li> <li>&quot;hline1&quot;, &quot;hline2&quot;, &quot;hline4&quot; - 1, 2, or 4 horizontal lines per cell</li> <li>&quot;slash1&quot;, &quot;slash2&quot; - 1 or 2 / lines per cell.</li> <li>&quot;slosh1&quot;, &quot;slosh2&quot; - 1 or 2 \ lines per cell</li> <li>&quot;grid1&quot;, &quot;grid2&quot;, &quot;grid4&quot; - 1, 2, or 4 vertical and horizontal lines per cell</li> <li>&quot;dots1&quot;, &quot;dots4&quot;, &quot;dots16&quot; - 1, 4 or 16 dots per cell</li> <li>&quot;stipple&quot;, &quot;stipple2&quot; - see the samples</li> <li>&quot;weave&quot; - I hope this one is obvious.</li> <li>&quot;cross1&quot;, &quot;cross2&quot; - 2 densities of crosshatch</li> <li>&quot;vlozenge&quot;, &quot;hlozenge&quot; - something like lozenge tiles</li> <li>&quot;scalesdown&quot;, &quot;scalesup&quot;, &quot;scalesleft&quot;, &quot;scalesright&quot; - Vaguely like fish scales in each direction.</li> <li>&quot;tile_L&quot; - L-shaped tiles</li>
</ul> 
<ul> <li>&quot;fg&quot;, &quot;bg&quot; - The &quot;fg&quot; color is rendered where bits are set in the hatch, and the &quot;bg&quot; where they are clear. If you use a transparent &quot;fg&quot; or &quot;bg&quot;, and set combine, you can overlay the hatch onto an existing image. <p>&quot;fg&quot; defaults to black, &quot;bg&quot; to white.</p> </li> <li>&quot;dx&quot;, &quot;dy&quot; - An offset into the hatch cell. Both default to zero.</li>
</ul>
<p>A blue and white 4-pixel check pattern:</p>

<pre>  my $fill = Imager::Fill-&gt;new(hatch =&gt; &quot;check2x2&quot;, fg =&gt; &quot;blue&quot;);
</pre>
<p>You can call Imager::Fill-&gt;hatches for a list of hatch names.</p> <h3>Fountain fills</h3>
<pre>  my $fill = Imager::Fill-&gt;new(fountain=&gt;$ftype, 
       xa=&gt;$xa, ya=&gt;$ya, xb=&gt;$xb, yb=&gt;$yb, 
       segments=&gt;$segments, repeat=&gt;$repeat, combine=&gt;$combine, 
       super_sample=&gt;$super_sample, ssample_param=&gt;$ssample_param);
</pre>
<p>This fills the given region with a fountain fill. This is exactly the same fill as the &quot;fountain&quot; filter, but is restricted to the shape you are drawing, and the fountain parameter supplies the fill type, and is required.</p>
<p>A radial fill from white to transparent centered on (50, 50) with a 50 pixel radius:</p>

<pre>  use Imager::Fountain;
  my $segs = Imager::Fountain-&gt;simple(colors =&gt; [ &quot;FFFFFF&quot;, &quot;FFFFFF00&quot; ],
                                      positions =&gt; [ 0, 1 ]);
  my $fill = Imager::Fill-&gt;new(fountain =&gt; &quot;radial&quot;, segments =&gt; $segs,
                               xa =&gt; 50, ya =&gt; 50, xb =&gt; 0, yb =&gt; 50,
                               combine =&gt; &quot;normal&quot;);
</pre> <h3>Image Fills</h3>
<pre>  my $fill = Imager::Fill-&gt;new(image=&gt;$src, xoff=&gt;$xoff, yoff=&gt;$yoff,
                               matrix=&gt;$matrix, combine =&gt; $combine);
</pre>
<p>Fills the given image with a tiled version of the given image. The first non-zero value of &quot;xoff&quot; or &quot;yoff&quot; will provide an offset along the given axis between rows or columns of tiles respectively.</p>
<p>The matrix parameter performs a co-ordinate transformation from the co-ordinates in the target image to the fill image co-ordinates. Linear interpolation is used to determine the fill pixel. You can use the Imager::Matrix2d class to create transformation matrices.</p>
<p>The matrix parameter will significantly slow down the fill.</p>

<pre>  # some image to act as a texture
  my $txim = Imager-&gt;new(...);
  # simple tiling
  my $fill = Imager::Fill-&gt;new(image =&gt; $txim);
  # tile with a vertical offset
  my $fill = Imager::Fill-&gt;new(image =&gt; $txim, yoff =&gt; 10);
  # tile with a horizontal offset
  my $fill = Imager::Fill-&gt;new(image =&gt; $txim, xoff =&gt; 10);
  # rotated
  use Imager::Matrix2d;
  my $fill = Imager::Fill-&gt;new(image =&gt; $txim,
                matrix =&gt; Imager::Matrix2d-&gt;rotate(degrees =&gt; 20));
</pre> <h3>Opacity modification fill</h3>
<pre>  my $fill = Imager::Fill-&gt;new(type =&gt; &quot;opacity&quot;,
      other =&gt; $fill, opacity =&gt; 0.25);
</pre>
<p>This can be used to make a fill that is a more translucent or opaque version of an existing fill. This is intended for use where you receive a fill object as a parameter and need to change the opacity.</p>
<p>Parameters:</p>
<ul> <li>type =&gt; &quot;opacity&quot; - Required</li> <li>other - the fill to produce a modified version of. This must be an Imager::Fill object. Required.</li> <li>opacity - multiplier for the source fill opacity. Default: 0.5.</li>
</ul>
<p>The source fills combine mode is used.</p>

<pre>  my $hatch = Imager::Fill-&gt;new(hatch =&gt; &quot;check4x4&quot;, combine =&gt; &quot;normal&quot;);
  my $fill = Imager::Fill-&gt;new(type =&gt; &quot;opacity&quot;, other =&gt; $hatch);
</pre> <h2>OTHER METHODS</h2>
<dl> 
<dt>Imager::Fill-&gt;hatches</dt> 
<dd>A list of all defined hatch names.</dd> 
<dt>Imager::Fill-&gt;combines</dt> 
<dd>A list of all combine types.</dd>
</dl> <h2>FUTURE PLANS</h2>
<p>I'm planning on adding the following types of fills:</p>
<ul> <li>&quot;checkerboard&quot; - combines 2 other fills in a checkerboard</li> <li>&quot;combine&quot; - combines 2 other fills using the levels of an image</li> <li>&quot;regmach&quot; - uses the <b>transform2()</b> register machine to create fills</li>
</ul> <h2>AUTHOR</h2>
<p>Tony Cook &lt;tony@develop-help.com&gt;</p> <h2>SEE ALSO</h2>
<p><b>Imager</b>(3)</p>
