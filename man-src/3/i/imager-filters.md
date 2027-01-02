---
title: "Imager::Filters(3)"
name: "imager-filters"
section: "3"
letter: "i"
url: "/docs/linux/man/3-imager-filters/"
description: "Imager::Filters – Entire Image Filtering Operations"
---

<p>Imager::Filters – Entire Image Filtering Operations</p> <h2>SYNOPSIS</h2>
<pre><code>  use Imager;
  $img = ...;
  $img-&gt;filter(type=&gt;'autolevels');
  $img-&gt;filter(type=&gt;'autolevels', lsat=&gt;0.2);
  $img-&gt;filter(type=&gt;'turbnoise')
  # and lots of others
  load_plugin("dynfilt/dyntest.so")
    or die "unable to load plugin\n";
  $img-&gt;filter(type=&gt;'lin_stretch', a=&gt;35, b=&gt;200);
  unload_plugin("dynfilt/dyntest.so")
    or die "unable to load plugin\n";
  $out = $img-&gt;difference(other=&gt;$other_img);</code></pre><h2>DESCRIPTION</h2>
<p>Filters are operations that have similar calling interface.</p>
<dl> 
<dt><b>filter()</b></dt> 
<dd>Parameters:</dd>
</dl> <ul> <li>type - the type of filter, see &quot;Types of Filters&quot;.</li> <li>many other possible parameters, see &quot;Types of Filters&quot; below.</li>
</ul> <p>Returns the invocant ($self) on success, returns a false value on failure. You can call &quot;$self-&gt;errstr&quot; to determine the cause of the failure.</p>

<pre>  $self-&gt;filter(type =&gt; $type, ...)
    or die $self-&gt;errstr;
</pre> <h3>Types of Filters</h3>
<p>Here is a list of the filters that are always available in Imager. This list can be obtained by running the &quot;filterlist.perl&quot; script that comes with the module source.</p>

<pre>  Filter          Arguments   Default value
  autolevels      lsat        0.1
                  usat        0.1
  autolevels_skew lsat        0.1
                  usat        0.1
                  skew        0
  bumpmap         bump lightx lighty
                  elevation   0
                  st          2
  bumpmap_complex bump
                  channel     0
                  tx          0
                  ty          0
                  Lx          0.2
                  Ly          0.4
                  Lz          -1 
                  cd          1.0 
                  cs          40.0
                  n           1.3
                  Ia          (0 0 0)
                  Il          (255 255 255)
                  Is          (255 255 255)
  contrast        intensity
  conv            coef
  fountain        xa ya xb yb
                  ftype        linear
                  repeat       none
                  combine      none
                  super_sample none
                  ssample_param 4
                  segments(see below)
  gaussian        stddev
  gaussian2       stddevX
                  stddevY
  gradgen         xo yo colors 
                  dist         0
  hardinvert
  hardinvertall
  mosaic          size         20
  noise           amount       3
                  subtype      0
  postlevels      levels       10
  radnoise        xo           100
                  yo           100
                  ascale       17.0
                  rscale       0.02
  turbnoise       xo           0.0
                  yo           0.0
                  scale        10.0
  unsharpmask     stddev       2.0
                  scale        1.0
  watermark       wmark
                  pixdiff      10
                  tx           0
                  ty           0
</pre>
<p>All parameters must have some value but if a parameter has a default value it may be omitted when calling the filter function.</p>
<p>Every one of these filters modifies the image in place.</p>
<p>If none of the filters here do what you need, the &quot;<b>transform()</b>&quot; in Imager::Engines or &quot;<b>transform2()</b>&quot; in Imager::Engines function may be useful.</p>
<p>A reference of the filters follows:</p>
<dl> 
<dt>&quot;autolevels&quot;</dt> 
<dd>Scales the luminance of the image so that the luminance will cover the possible range for the image. &quot;lsat&quot; and &quot;usat&quot; truncate the range by the specified fraction at the top and bottom of the range respectively.  <pre>  # increase contrast, losing little detail
  $img-&gt;filter(type=&gt;&quot;autolevels&quot;)
    or die $img-&gt;errstr;
    </pre> <p>The method used here is typically called Histogram Equalization &lt;http://en.wikipedia.org/wiki/Histogram_equalization&gt;.</p> </dd> 
<dt>&quot;autolevels_skew&quot;</dt> 
<dd>Scales the value of each channel so that the values in the image will cover the whole possible range for the channel. &quot;lsat&quot; and &quot;usat&quot; truncate the range by the specified fraction at the top and bottom of the range respectively.  <pre>  # increase contrast per channel, losing little detail
  $img-&gt;filter(type=&gt;&quot;autolevels_skew&quot;)
    or die $img-&gt;errstr;
  # increase contrast, losing 20% of highlight at top and bottom range
  $img-&gt;filter(type=&gt;&quot;autolevels&quot;, lsat=&gt;0.2, usat=&gt;0.2)
    or die $img-&gt;errstr;
    </pre> <p>This filter was the original &quot;autolevels&quot; filter, but it's typically useless due to the significant color skew it can produce.</p> </dd> 
<dt>&quot;bumpmap&quot;</dt> 
<dd>uses the channel &quot;elevation&quot; image &quot;bump&quot; as a bump map on your image, with the light at (&quot;lightx&quot;, &quot;lightty&quot;), with a shadow length of &quot;st&quot;.  <pre>  $img-&gt;filter(type=&gt;&quot;bumpmap&quot;, bump=&gt;$bumpmap_img,
               lightx=&gt;10, lighty=&gt;10, st=&gt;5)
    or die $img-&gt;errstr;
    </pre> </dd> 
<dt>&quot;bumpmap_complex&quot;</dt> 
<dd>uses the channel &quot;channel&quot; image &quot;bump&quot; as a bump map on your image. If &quot;Lz &lt; 0&quot; the three L parameters are considered to be the direction of the light. If &quot;Lz &gt; 0&quot; the L parameters are considered to be the light position. &quot;Ia&quot; is the ambient color, &quot;Il&quot; is the light color, &quot;Is&quot; is the color of specular highlights. &quot;cd&quot; is the diffuse coefficient and &quot;cs&quot; is the specular coefficient. &quot;n&quot; is the shininess of the surface.  <pre>  $img-&gt;filter(type=&gt;&quot;bumpmap_complex&quot;, bump=&gt;$bumpmap_img)
    or die $img-&gt;errstr;
    </pre> </dd> 
<dt>&quot;contrast&quot;</dt> 
<dd>scales each channel by &quot;intensity&quot;. Values of &quot;intensity&quot; &lt; 1.0 will reduce the contrast.  <pre>  # higher contrast
  $img-&gt;filter(type=&gt;&quot;contrast&quot;, intensity=&gt;1.3)
    or die $img-&gt;errstr;
  # lower contrast
  $img-&gt;filter(type=&gt;&quot;contrast&quot;, intensity=&gt;0.8)
    or die $img-&gt;errstr;
    </pre> </dd> 
<dt>&quot;conv&quot;</dt> 
<dd>performs 2 1-dimensional convolutions on the image using the values from &quot;coef&quot;. &quot;coef&quot; should be have an odd length and the sum of the coefficients must be non-zero.  <pre>  # sharper
  $img-&gt;filter(type=&gt;&quot;conv&quot;, coef=&gt;[-0.5, 2, -0.5 ])
    or die $img-&gt;errstr;
  # blur
  $img-&gt;filter(type=&gt;&quot;conv&quot;, coef=&gt;[ 1, 2, 1 ])
    or die $img-&gt;errstr;
  # error
  $img-&gt;filter(type=&gt;&quot;conv&quot;, coef=&gt;[ -0.5, 1, -0.5 ])
    or die $img-&gt;errstr;
    </pre> </dd> 
<dt>&quot;fountain&quot;</dt> 
<dd>renders a fountain fill, similar to the gradient tool in most paint software. The default fill is a linear fill from opaque black to opaque white. The points &quot;A(Cxa, ya)&quot; and &quot;B(xb, yb)&quot; control the way the fill is performed, depending on the &quot;ftype&quot; parameter:</dd>
</dl> <dl> 
<dt>&quot;linear&quot;</dt> 
<dd>the fill ramps from A through to B.</dd> 
<dt>&quot;bilinear&quot;</dt> 
<dd>the fill ramps in both directions from A, where AB defines the length of the gradient.</dd> 
<dt>&quot;radial&quot;</dt> 
<dd>A is the center of a circle, and B is a point on it's circumference. The fill ramps from the center out to the circumference.</dd> 
<dt>&quot;radial_square&quot;</dt> 
<dd>A is the center of a square and B is the center of one of it's sides. This can be used to rotate the square. The fill ramps out to the edges of the square.</dd> 
<dt>&quot;revolution&quot;</dt> 
<dd>A is the center of a circle and B is a point on its circumference. B marks the 0 and 360 point on the circle, with the fill ramping clockwise.</dd> 
<dt>&quot;conical&quot;</dt> 
<dd>A is the center of a circle and B is a point on it's circumference. B marks the 0 and point on the circle, with the fill ramping in both directions to meet opposite.</dd>
</dl> <p>The &quot;repeat&quot; option controls how the fill is repeated for some &quot;ftype&quot;s after it leaves the AB range:</p>
<dl> 
<dt>&quot;none&quot;</dt> 
<dd>no repeats, points outside of each range are treated as if they were on the extreme end of that range.</dd> 
<dt>&quot;sawtooth&quot;</dt> 
<dd>the fill simply repeats in the positive direction</dd> 
<dt>&quot;triangle&quot;</dt> 
<dd>the fill repeats in reverse and then forward and so on, in the positive direction</dd> 
<dt>&quot;saw_both&quot;</dt> 
<dd>the fill repeats in both the positive and negative directions (only meaningful for a linear fill).</dd> 
<dt>&quot;tri_both&quot;</dt> 
<dd>as for triangle, but in the negative direction too (only meaningful for a linear fill).</dd>
</dl> <p>By default the fill simply overwrites the whole image (unless you have parts of the range 0 through 1 that aren't covered by a segment), if any segments of your fill have any transparency, you can set the <i>combine</i> option to 'normal' to have the fill combined with the existing pixels. See the description of <i>combine</i> in Imager::Fill.</p>
<p>If your fill has sharp edges, for example between steps if you use repeat set to 'triangle', you may see some aliased or ragged edges. You can enable super-sampling which will take extra samples within the pixel in an attempt anti-alias the fill.</p>
<p>The possible values for the super_sample option are:</p>
<dl> 
<dt>&quot;none&quot;</dt> 
<dd>no super-sampling is done</dd> 
<dt>&quot;grid&quot;</dt> 
<dd>a square grid of points are sampled. The number of points sampled is the square of ceil(0.5 + sqrt(ssample_param)).</dd> 
<dt>&quot;random&quot;</dt> 
<dd>a random set of points within the pixel are sampled. This looks pretty bad for low ssample_param values.</dd> 
<dt>&quot;circle&quot;</dt> 
<dd>the points on the radius of a circle within the pixel are sampled. This seems to produce the best results, but is fairly slow (for now).</dd>
</dl> <p>You can control the level of sampling by setting the ssample_param option. This is roughly the number of points sampled, but depends on the type of sampling.</p>
<p>The segments option is an arrayref of segments. You really should use the Imager::Fountain class to build your fountain fill. Each segment is an array ref containing:</p>
<dl> 
<dt>&quot;start&quot;</dt> 
<dd>a floating point number between 0 and 1, the start of the range of fill parameters covered by this segment.</dd> 
<dt>&quot;middle&quot;</dt> 
<dd>a floating point number between start and end which can be used to push the color range towards one end of the segment.</dd> 
<dt>&quot;end&quot;</dt> 
<dd>a floating point number between 0 and 1, the end of the range of fill parameters covered by this segment. This should be greater than start.</dd> 
<dt>&quot;c0&quot;</dt> 
 
<dt>&quot;c1&quot;</dt> 
<dd>The colors at each end of the segment. These can be either Imager::Color or Imager::Color::Float objects.</dd> 
<dt>segment type</dt> 
<dd>The type of segment, this controls the way the fill parameter varies over the segment. 0 for linear, 1 for curved (unimplemented), 2 for sine, 3 for sphere increasing, 4 for sphere decreasing.</dd> 
<dt>color type</dt> 
<dd>The way the color varies within the segment, 0 for simple RGB, 1 for hue increasing and 2 for hue decreasing.</dd>
</dl> <p>Don't forget to use Imager::Fountain instead of building your own. Really. It even loads GIMP gradient files.</p>

<pre>  # build the gradient the hard way - linear from black to white,
  # then back again
  my @simple =
   (
     [   0, 0.25, 0.5, 'black', 'white', 0, 0 ],
     [ 0.5. 0.75, 1.0, 'white', 'black', 0, 0 ],
   );
  # across
  my $linear = $img-&gt;copy;
  $linear-&gt;filter(type     =&gt; &quot;fountain&quot;,
                  ftype    =&gt; 'linear',
                  repeat   =&gt; 'sawtooth',
                  segments =&gt; \@simple,
                  xa       =&gt; 0,
                  ya       =&gt; $linear-&gt;getheight / 2,
                  xb       =&gt; $linear-&gt;getwidth - 1,
                  yb       =&gt; $linear-&gt;getheight / 2)
    or die $linear-&gt;errstr;
  # around
  my $revolution = $img-&gt;copy;
  $revolution-&gt;filter(type     =&gt; &quot;fountain&quot;,
                      ftype    =&gt; 'revolution',
                      segments =&gt; \@simple,
                      xa       =&gt; $revolution-&gt;getwidth / 2,
                      ya       =&gt; $revolution-&gt;getheight / 2,
                      xb       =&gt; $revolution-&gt;getwidth / 2,
                      yb       =&gt; 0)
    or die $revolution-&gt;errstr;
  # out from the middle
  my $radial = $img-&gt;copy;
  $radial-&gt;filter(type     =&gt; &quot;fountain&quot;,
                  ftype    =&gt; 'radial',
                  segments =&gt; \@simple,
                  xa       =&gt; $im-&gt;getwidth / 2,
                  ya       =&gt; $im-&gt;getheight / 2,
                  xb       =&gt; $im-&gt;getwidth / 2,
                  yb       =&gt; 0)
    or die $radial-&gt;errstr;
</pre> <dl> 
<dt>&quot;gaussian&quot;</dt> 
<dd>performs a Gaussian blur of the image, using &quot;stddev&quot; as the standard deviation of the curve used to combine pixels, larger values give bigger blurs. For a definition of Gaussian Blur, see:  <pre>  http://www.maths.abdn.ac.uk/~igc/tch/mx4002/notes/node99.html
    </pre> <p>Values of &quot;stddev&quot; around 0.5 provide a barely noticeable blur, values around 5 provide a very strong blur.</p>  <pre>  # only slightly blurred
  $img-&gt;filter(type=&gt;&quot;gaussian&quot;, stddev=&gt;0.5)
    or die $img-&gt;errstr;
  # more strongly blurred
  $img-&gt;filter(type=&gt;&quot;gaussian&quot;, stddev=&gt;5)
    or die $img-&gt;errstr;
    </pre> </dd> 
<dt>&quot;gaussian2&quot;</dt> 
<dd>performs a Gaussian blur of the image, using &quot;stddevX&quot;, &quot;stddevY&quot; as the standard deviation of the curve used to combine pixels on the X and Y axis, respectively. Larger values give bigger blurs. For a definition of Gaussian Blur, see:  <pre>  http://www.maths.abdn.ac.uk/~igc/tch/mx4002/notes/node99.html
    </pre> <p>Values of &quot;stddevX&quot; or &quot;stddevY&quot; around 0.5 provide a barely noticeable blur, values around 5 provide a very strong blur.</p>  <pre>  # only slightly blurred
  $img-&gt;filter(type=&gt;&quot;gaussian2&quot;, stddevX=&gt;0.5, stddevY=&gt;0.5)
    or die $img-&gt;errstr;
  # blur an image in the Y axis
  $img-&gt;filter(type=&gt;&quot;gaussian&quot;, stddevX=&gt;0, stddevY=&gt;5 )
    or die $img-&gt;errstr;
    </pre> </dd> 
<dt>&quot;gradgen&quot;</dt> 
<dd>renders a gradient, with the given <i>colors</i> at the corresponding points (x,y) in &quot;xo&quot; and &quot;yo&quot;. You can specify the way distance is measured for color blending by setting &quot;dist&quot; to 0 for Euclidean, 1 for Euclidean squared, and 2 for Manhattan distance.  <pre>  $img-&gt;filter(type=&quot;gradgen&quot;, 
               xo=&gt;[ 10, 50, 10 ], 
               yo=&gt;[ 10, 50, 50 ],
               colors=&gt;[ qw(red blue green) ]);
    </pre> </dd> 
<dt>&quot;hardinvert&quot;</dt> 
<dd>inverts the image, black to white, white to black. All color channels are inverted, excluding the alpha channel if any.  <pre>  $img-&gt;filter(type=&gt;&quot;hardinvert&quot;)
    or die $img-&gt;errstr;
    </pre> </dd> 
<dt>&quot;hardinvertall&quot;</dt> 
<dd>inverts the image, black to white, white to black. All channels are inverted, including the alpha channel if any.  <pre>  $img-&gt;filter(type=&gt;&quot;hardinvertall&quot;)
    or die $img-&gt;errstr;
    </pre> </dd> 
<dt>&quot;mosaic&quot;</dt> 
<dd>produces averaged tiles of the given &quot;size&quot;.  <pre>  $img-&gt;filter(type=&gt;&quot;mosaic&quot;, size=&gt;5)
    or die $img-&gt;errstr;
    </pre> </dd> 
<dt>&quot;noise&quot;</dt> 
<dd>adds noise of the given &quot;amount&quot; to the image. If &quot;subtype&quot; is zero, the noise is even to each channel, otherwise noise is added to each channel independently.  <pre>  # monochrome noise
  $img-&gt;filter(type=&gt;&quot;noise&quot;, amount=&gt;20, subtype=&gt;0)
    or die $img-&gt;errstr;
  # color noise
  $img-&gt;filter(type=&gt;&quot;noise&quot;, amount=&gt;20, subtype=&gt;1)
    or die $img-&gt;errstr;
    </pre> </dd> 
<dt>&quot;radnoise&quot;</dt> 
<dd>renders radiant Perlin turbulent noise. The center of the noise is at (&quot;xo&quot;, &quot;yo&quot;), &quot;ascale&quot; controls the angular scale of the noise , and &quot;rscale&quot; the radial scale, higher numbers give more detail.  <pre>  $img-&gt;filter(type=&gt;&quot;radnoise&quot;, xo=&gt;50, yo=&gt;50,
               ascale=&gt;1, rscale=&gt;0.02)
    or die $img-&gt;errstr;
    </pre> </dd> 
<dt>&quot;postlevels&quot;</dt> 
<dd>alters the image to have only &quot;levels&quot; distinct level in each channel.  <pre>  $img-&gt;filter(type=&gt;&quot;postlevels&quot;, levels=&gt;10)
    or die $img-&gt;errstr;
    </pre> </dd> 
<dt>&quot;turbnoise&quot;</dt> 
<dd>renders Perlin turbulent noise. (&quot;xo&quot;, &quot;yo&quot;) controls the origin of the noise, and &quot;scale&quot; the scale of the noise, with lower numbers giving more detail.  <pre>  $img-&gt;filter(type=&gt;&quot;turbnoise&quot;, xo=&gt;10, yo=&gt;10, scale=&gt;10)
    or die $img-&gt;errstr;
    </pre> </dd> 
<dt>&quot;unsharpmask&quot;</dt> 
<dd>performs an unsharp mask on the image. This increases the contrast of edges in the image. <p>This is the result of subtracting a Gaussian blurred version of the image from the original. &quot;stddev&quot; controls the &quot;stddev&quot; parameter of the Gaussian blur. Each output pixel is:</p>  <pre>  in + scale * (in - blurred)
    </pre> <p>eg.</p>  <pre>  $img-&gt;filter(type=&gt;&quot;unsharpmask&quot;, stddev=&gt;1, scale=&gt;0.5)
    or die $img-&gt;errstr;
    </pre> <p>&quot;unsharpmark&quot; has the following parameters:</p> </dd>
</dl> <ul> <li>&quot;stddev&quot; - this is equivalent to the &quot;Radius&quot; value in the GIMP's unsharp mask filter. This controls the size of the contrast increase around edges, larger values will remove fine detail. You should probably experiment on the types of images you plan to work with. Default: 2.0.</li> <li>&quot;scale&quot; - controls the strength of the edge enhancement, equivalent to <i>Amount</i> in the GIMP's unsharp mask filter. Default: 1.0.</li>
</ul> 
<dl> 
<dt>&quot;watermark&quot;</dt> 
<dd>applies &quot;wmark&quot; as a watermark on the image with strength &quot;pixdiff&quot;, with an origin at (&quot;tx&quot;, &quot;ty&quot;)  <pre>  $img-&gt;filter(type=&gt;&quot;watermark&quot;, tx=&gt;10, ty=&gt;50, 
               wmark=&gt;$wmark_image, pixdiff=&gt;50)
    or die $img-&gt;errstr;
    </pre> </dd>
</dl>
<p>A demonstration of most of the filters can be found at:</p>

<pre>  http://www.develop-help.com/imager/filters.html
</pre> <h3>External Filters</h3>
<p>As of Imager 0.48 you can create perl or XS based filters and hook them into Imager's <b>filter()</b> method:</p>
<dl> 
<dt><b>register_filter()</b></dt> 
<dd>Registers a filter so it is visible via Imager's <b>filter()</b> method.  <pre>  Imager-&gt;register_filter(type =&gt; 'your_filter',
                          defaults =&gt; { parm1 =&gt; 'default1' },
                          callseq =&gt; [ qw/image parm1/ ],
                          callsub =&gt; \&amp;your_filter);
  $img-&gt;filter(type=&gt;'your_filter', parm1 =&gt; 'something');
    </pre> <p>The following parameters are needed:</p> </dd>
</dl> <ul> <li>&quot;type&quot; - the type value that will be supplied to <b>filter()</b> to use your filter.</li> <li>&quot;defaults&quot; - a hash of defaults for the filter's parameters</li> <li>&quot;callseq&quot; - a reference to an array of required parameter names.</li> <li>&quot;callsub&quot; - a code reference called to execute your filter. The parameters passed to <b>filter()</b> are supplied as a list of parameter name, value ... which can be assigned to a hash. <p>The special parameters &quot;image&quot; and &quot;imager&quot; are supplied as the low level image object from $self and $self itself respectively.</p> <p>The function you supply must modify the image in place.</p> <p>To indicate an error, die with an error message followed by a newline. filter() will store the error message as the errstr() for the invocant and return false to indicate failure.</p>  <pre>  sub my_filter {
    my %opts = @_;
    _is_valid($opts{myparam})
      or die &quot;myparam invalid!\n&quot;;
    # actually do the filtering...
  }
    </pre> </li>
</ul> <p>See Imager::Filter::Mandelbrot for an example.</p> <h3>Plug-ins</h3>
<p>The plug in interface is deprecated. Please use the Imager API, see Imager::API and &quot;External Filters&quot; for details</p>
<p>It is possible to add filters to the module without recompiling Imager itself. This is done by using DSOs (Dynamic shared object) available on most systems. This way you can maintain your own filters and not have to have it added to Imager, or worse patch every new version of Imager. Modules can be loaded AND UNLOADED at run time. This means that you can have a server/daemon thingy that can do something like:</p>

<pre>  load_plugin(&quot;dynfilt/dyntest.so&quot;)
    or die &quot;unable to load plugin\n&quot;;
  $img-&gt;filter(type=&gt;'lin_stretch', a=&gt;35, b=&gt;200);
  unload_plugin(&quot;dynfilt/dyntest.so&quot;)
    or die &quot;unable to load plugin\n&quot;;
</pre>
<p>Someone decides that the filter is not working as it should - <i>dyntest.c</i> can be modified and recompiled, and then reloaded:</p>

<pre>  load_plugin(&quot;dynfilt/dyntest.so&quot;)
    or die &quot;unable to load plugin\n&quot;;
  $img-&gt;filter(%hsh);
</pre>
<p>Note: This has been tested successfully on the following systems: Linux, Solaris, HPUX, OpenBSD, FreeBSD, TRU64/OSF1, AIX, Win32, OS X.</p>
<dl> 
<dt><b>load_plugin()</b></dt> 
<dd>This is a function, not a method, exported by default. You should import this function explicitly for future compatibility if you need it. <p>Accepts a single parameter, the name of a shared library file to load.</p> <p>Returns true on success. Check Imager-&gt;errstr on failure.</p> </dd> 
<dt><b>unload_plugin()</b></dt> 
<dd>This is a function, not a method, which is exported by default. You should import this function explicitly for future compatibility if you need it. <p>Accepts a single parameter, the name of a shared library to unload. This library must have been previously loaded by <b>load_plugin()</b>.</p> <p>Returns true on success. Check Imager-&gt;errstr on failure.</p> </dd>
</dl>
<p>A few example plug-ins are included and built (but not installed):</p>
<ul> <li><i>plugins/dyntest.c</i> - provides the &quot;null&quot; (no action) filter, and &quot;lin_stretch&quot; filters. &quot;lin_stretch&quot; stretches sample values between &quot;a&quot; and &quot;b&quot; out to the full sample range.</li> <li><i>plugins/dt2.c</i> - provides the &quot;html_art&quot; filter that writes the image to the HTML fragment file supplied in &quot;fname&quot; as a HTML table.</li> <li><i>plugins/flines.c</i> - provides the &quot;flines&quot; filter that dims alternate lines to emulate an old CRT display. Imager::Filter::Flines provides the same functionality.</li> <li><i>plugins/mandelbrot.c</i> - provides the &quot;mandelbrot&quot; filter that renders the Mandelbrot set within the given range of x [-2, 0.5) and y [-1.25, 1,25). Imager::Filter::Mandelbrot provides a more flexible Mandelbrot set renderer.</li>
</ul> <h3>Image Difference</h3>
<dl> 
<dt><b>difference()</b></dt> 
<dd>You can create a new image that is the difference between 2 other images.  <pre>  my $diff = $img-&gt;difference(other=&gt;$other_img);
    </pre> <p>For each pixel in $img that is different to the pixel in $other_img, the pixel from $other_img is given, otherwise the pixel is transparent black.</p> <p>This can be used for debugging image differences (&quot;Where are they different?&quot;), and for optimizing animated GIFs.</p> <p>Note that $img and $other_img must have the same number of channels. The width and height of $diff will be the minimum of each of the width and height of $img and $other_img.</p> <p>Parameters:</p> </dd>
</dl> <ul> <li>&quot;other&quot; - the other image object to compare against</li> <li>&quot;mindist&quot; - the difference between corresponding samples must be greater than &quot;mindist&quot; for the pixel to be considered different. So a value of zero returns all different pixels, not all pixels. Range: 0 to 255 inclusive. Default: 0. <p>For large sample images this is scaled down to the range 0 .. 1.</p> </li>
</ul> 
<dl> 
<dt><b>rgb_difference()</b></dt> 
<dd>You can create a new image that is the difference between 2 other images.  <pre>  my $diff = $img-&gt;rgb_difference(other=&gt;$other_img);
    </pre> <p>For each pixel in $img that is different to the pixel in $other_img, the arithmetic difference for the value of the pixel in $img from $other_img per color is given. Transparency is ignored.</p> <p>This can be used for measuring image differences (&quot;How much are they different?&quot;).</p> <p>Note that $img and $other_img must have the same number of channels. The width and height of $diff will be the minimum of each of the width and height of $img and $other_img.</p> <p>Parameters:</p> </dd>
</dl> <dl> 
<dt>•</dt> 
<dd>&quot;other&quot; - the other image object to compare against</dd>
</dl>  <h2>AUTHOR</h2>
<p>Arnar M. Hrafnkelsson, Tony Cook &lt;tonyc@cpan.org&gt;.</p> <h2>SEE ALSO</h2>
<p>Imager, Imager::Filter::Flines, Imager::Filter::Mandelbrot</p> <h2>REVISION</h2>
<p>$Revision$</p>
