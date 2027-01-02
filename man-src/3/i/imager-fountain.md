---
title: "Imager::Fountain(3)"
name: "imager-fountain"
section: "3"
letter: "i"
url: "/docs/linux/man/3-imager-fountain/"
description: "Imager::Fountain – Provide an interface to build arrays suitable for use by the Imager fountain filter."
---

<pre>  Imager::Fountain - a class for building fountain fills suitable for use by
 the fountain filter.
</pre> <h2>SYNOPSIS</h2>
<pre><code>  use Imager::Fountain;
  my $f1 = Imager::Fountain-&gt;read(gimp=&gt;$filename);
  $f-&gt;write(gimp=&gt;$filename);
  my $f1 = Imager::Fountain-&gt;new;
  $f1-&gt;add(start=&gt;0, middle=&gt;0.5, end=&gt;1.0,
           c0=&gt;Imager::Color-&gt;new(...),
           c1=&gt;Imager::Color-&gt;new(...),
           type=&gt;$trans_type, color=&gt;$color_trans_type);</code></pre><h2>DESCRIPTION</h2>
<p>Provide an interface to build arrays suitable for use by the Imager fountain filter. These can be loaded from or saved to a GIMP gradient file or you can build them from scratch.</p>
<dl> 
<dt>read(gimp=&gt;$filename)</dt> 
 
<dt>read(gimp=&gt;$filename, name=&gt;\$name)</dt> 
<dd>Loads a gradient from the given GIMP gradient file, and returns a new Imager::Fountain object. <p>If the name parameter is supplied as a scalar reference then any name field from newer GIMP gradient files will be returned in it.</p>  <pre>  my $gradient = Imager::Fountain-&gt;read(gimp=&gt;'foo.ggr');
  my $name;
  my $gradient2 = Imager::Fountain-&gt;read(gimp=&gt;'bar.ggr', name=&gt;\$name);
    </pre> </dd> 
<dt>write(gimp=&gt;$filename)</dt> 
 
<dt>write(gimp=&gt;$filename, name=&gt;$name)</dt> 
<dd>Save the gradient to a GIMP gradient file. <p>The second variant allows the gradient name to be set (for newer versions of the GIMP).</p>  <pre>  $gradient-&gt;write(gimp=&gt;'foo.ggr')
    or die Imager-&gt;errstr;
  $gradient-&gt;write(gimp=&gt;'bar.ggr', name=&gt;'the bar gradient')
    or die Imager-&gt;errstr;
    </pre> </dd> 
<dt>new</dt> 
<dd>Create an empty fountain fill description.</dd> 
<dt>add(start=&gt;$start, middle=&gt;$middle, end=&gt;1.0, c0=&gt;$start_color, c1=&gt;$end_color, type=&gt;$trans_type, color=&gt;$color_trans_type)</dt> 
<dd>Adds a new segment to the fountain fill, the possible options are:</dd>
</dl> <ul> <li>&quot;start&quot; - the start position in the gradient where this segment takes effect between 0 and 1. Default: 0.</li> <li>&quot;middle&quot; - the mid-point of the transition between the 2 colors, between 0 and 1. Default: average of &quot;start&quot; and &quot;end&quot;.</li> <li>&quot;end&quot; - the end of the gradient, from 0 to 1. Default: 1.</li> <li>&quot;c0&quot; - the color of the fountain fill where the fill parameter is equal to <i>start</i>. Default: opaque black.</li> <li>&quot;c1&quot; - the color of the fountain fill where the fill parameter is equal to <i>end</i>. Default: opaque black.</li> <li>&quot;type&quot; - the type of segment, controls the way in which the fill parameter moves from 0 to 1. Default: linear. <p>This can take any of the following values:</p> </li>
</ul> <ul> <li>&quot;linear&quot;</li> <li>&quot;curved&quot; - unimplemented so far.</li> <li>&quot;sine&quot;</li> <li>&quot;sphereup&quot;</li> <li>&quot;spheredown&quot;</li>
</ul> 
<dl> 
<dt>•</dt> 
<dd>&quot;color&quot; - the way in which the color transitions between &quot;c0&quot; and &quot;c1&quot;. Default: direct. <p>This can take any of the following values:</p> </dd>
</dl> <ul> <li>&quot;direct&quot; - each channel is simple scaled between c0 and c1.</li> <li>&quot;hueup&quot; - the color is converted to a HSV value and the scaling is done such that the hue increases as the fill parameter increases.</li> <li>&quot;huedown&quot; - the color is converted to a HSV value and the scaling is done such that the hue decreases as the fill parameter increases.</li>
</ul>  <p>In most cases you can ignore some of the arguments, eg.</p>

<pre>  # assuming $f is a new Imager::Fountain in each case here
  use Imager ':handy';
  # simple transition from red to blue
  $f-&gt;add(c0=&gt;NC('#FF0000'), c1=&gt;NC('#0000FF'));
  # simple 2 stages from red to green to blue
  $f-&gt;add(end=&gt;0.5, c0=&gt;NC('#FF0000'), c1=&gt;NC('#00FF00'))
  $f-&gt;add(start=&gt;0.5, c0=&gt;NC('#00FF00'), c1=&gt;NC('#0000FF'));
</pre> <dl> 
<dt>simple(positions=&gt;[ ... ], colors=&gt;[...])</dt> 
<dd>Creates a simple fountain fill object consisting of linear segments. <p>The array references passed as positions and colors must have the same number of elements. They must have at least 2 elements each.</p> <p>colors must contain Imager::Color or Imager::Color::Float objects.</p> <p>eg.</p>  <pre>  my $f = Imager::Fountain-&gt;simple(positions=&gt;[0, 0.2, 1.0],
                                   colors=&gt;[ NC(255,0,0), NC(0,255,0), 
                                             NC(0,0,255) ]);
    </pre> </dd>
</dl> <h3>Implementation Functions</h3>
<p>Documented for internal use.</p>
<dl> 
<dt>_load_gimp_gradient($class, $fh, $name)</dt> 
<dd>Does the work of loading a GIMP gradient file.</dd> 
<dt>_save_gimp_gradient($self, $fh, $name)</dt> 
<dd>Does the work of saving to a GIMP gradient file.</dd>
</dl> <h2>FILL PARAMETER</h2>
<p>The <b>add()</b> documentation mentions a fill parameter in a few places, this is as good a place as any to discuss it.</p>
<p>The process of deciding the color produced by the gradient works through the following steps:</p>
<dl> 
<dt>1.</dt> 
<dd>calculate the base value, which is typically a distance or an angle of some sort. This can be positive or occasionally negative, depending on the type of fill being performed (linear, radial, etc).</dd> 
<dt>2.</dt> 
<dd>clamp or convert the base value to the range 0 through 1, how this is done depends on the repeat parameter. I'm calling this result the fill parameter.</dd> 
<dt>3.</dt> 
<dd>the appropriate segment is found. This is currently done with a linear search, and the first matching segment is used. If there is no matching segment the pixel is not touched.</dd> 
<dt>4.</dt> 
<dd>the fill parameter is scaled from 0 to 1 depending on the segment type.</dd> 
<dt>5.</dt> 
<dd>the color produced, depending on the segment color type.</dd>
</dl> <h2>AUTHOR</h2>
<p>Tony Cook &lt;tony@develop-help.com&gt;</p> <h2>SEE ALSO</h2>
<p><b>Imager</b>(3)</p>
