---
title: "Imager::TrimColorList(3)"
name: "imager-trimcolorlist"
section: "3"
letter: "i"
url: "/docs/linux/man/3-imager-trimcolorlist/"
description: "Imager::TrimColorList – represent a list of color ranges for Imager's trim() method."
---

<p>Imager::TrimColorList – represent a list of color ranges for Imager's trim() method.</p> <h2>SYNOPSIS</h2>
<pre><code>  use Imager::TrimColorList;
  # empty list
  my $tcl = Imager::TrimColorList-&gt;new;
  # add an entry in a variety of forms
  $tcl-&gt;add($entry);
  # add an explicit color object entry
  $tcl-&gt;add_color($c1, $c2);
  # add an explicit floating color object entry
  $tcl-&gt;add_fcolor($cf1, $cf2);
  # number of entries
  my $count = $tcl-&gt;count;
  # fetch an entry
  my $entry = $tcl-&gt;get($index);
  # fetch all entries
  my @all = $tcl-&gt;all;
  # make a list and populate it
  my $tcl = Imager::TrimColorList-&gt;new($entry1, $entry2, ...);
  # dump contents of the list as a string
  print $tcl-&gt;describe;</code></pre><h2>DESCRIPTION</h2>
<p>An Imager::TrimColorList represents a list of color ranges to supply to the <b>trim()</b> method.</p>
<p>Each range can be either an 8-bit color range, ie. Imager::Color objects, or a floating point color range, ie. Imager::Color::Float objects, these can be mixed freely in a single list but each range must be 8-bit or floating point.</p>
<p>You can supply an entry in a small variety of forms:</p>
<ul> <li>a simple color object of either type, or something convertible to a color object such as a color name such as &quot;red&quot;, a hex color such as &quot;#FFF&quot;. Any of the forms that Imager::Color supports should work here <i>except</i> for the array form. This becomes a range of only that color.  <pre>  $tcl-&gt;add(&quot;#000&quot;);
  $tcl-&gt;add(Imager::Color-&gt;new(0, 0, 0));
  $tcl-&gt;add(Imager::Color::Float-&gt;new(0, 0, 0));
    </pre> </li> <li>an arrayref containing a single color object, or something convertible to a color object. This becomes a range of only that color.  <pre>  $tcl-&gt;add([ &quot;#000&quot; ]);
  $tcl-&gt;add([ Imager::Color-&gt;new(0, 0, 0) ]);
  $tcl-&gt;add([ Imager::Color::Float-&gt;new(0, 0, 0) ]);
    </pre> </li> <li>an arrayref containing two color objects of the same type, ie. both Imager::Color objects or convertible to Imager::Color objects, or two Imager::Color::Float objects. This becomes a range between those two colors inclusive.  <pre>  $tcl-&gt;add([ &quot;#000&quot;, &quot;#002&quot; ]);
  $tcl-&gt;add([ Imager::Color-&gt;new(0, 0, 0), Imager::Color-&gt;new(0, 0, 2) ]);
  $tcl-&gt;add([ Imager::Color::Float-&gt;new(0, 0, 0), Imager::Color::Float-&gt;new(0, 0, 2/255) ]);
    </pre> </li> <li>an arrayref containing a color object of either type and a number representing the variance within the color space on either side of the specified color to include.  <pre>  $tcl-&gt;add([ &quot;#000&quot;, 0.01 ])
  $tcl-&gt;add([ Imager::Color-&gt;new(0, 0, 0), 0.01 ]);
  $tcl-&gt;add([ Imager::Color::Float-&gt;new(0, 0, 0), 0.01 ]);
    </pre> <p>A range specified this way with an 8-bit color clips at the top and bottom of the sample ranges, so the example 8-bit range above goes from (0, 0, 0) to (2, 2, 2) inclusive, while the floating point range isn't clipped and results in the floating color range (-0.01, -0.01, -0.01) to (0.01, 0.01, 0.01) inclusive.</p> </li>
</ul> <h2>METHODS</h2>
<dl> 
<dt><b>new()</b></dt> 
 
<dt>new($entry1, ...)</dt> 
<dd>Class method. Create a new Imager::TrimColorList object and optionally add some color ranges to it. <p>Returns an optionally populated Imager::TrimColorList object, or an empty list (or undef) or failure.</p> </dd> 
<dt>add($entry)</dt> 
<dd>Add a single range entry. Note that this accepts a single value which can be a color or convertible to a color, or a reference to an array as described above. <p>Returns a true value on success and a false value on failure.</p> </dd> 
<dt>add_color($color1, $color2)</dt> 
<dd>Add a single 8-bit color range going from the $color1 object to the $color2 object inclusive. Both parameters must be Image::Color objects or an exception is thrown.</dd> 
<dt>add_fcolor($fcolor1, $fcolor2)</dt> 
<dd>Add a single floating point color range going from the $fcolor1 object to the $fcolor2 object inclusive. Both parameters must be Image::Color::Float objects or an exception is thrown.</dd> 
<dt><b>count()</b></dt> 
<dd>Fetch the number of color ranges stored in the object.</dd> 
<dt>get($index)</dt> 
<dd>Fetch the color range at the given index. This returns a reference to an array containing either two Imager::Color objects or two Imager::Color::Float objects. <p>Returns undef if $index is out of range and does not set &quot;Imager-&gt;errstr&quot;.</p> </dd> 
<dt><b>all()</b></dt> 
<dd>Fetch all ranges from the object.</dd> 
<dt><b>describe()</b></dt> 
<dd>Return a string describing the color range as code that can create the object.</dd> 
<dt><b>clone()</b></dt> 
<dd>Duplicate the object.</dd> 
<dt><b>auto()</b></dt> 
<dd>Automatically produce a trim color list based on an input image. <p>This is used to implement 'auto' for image <b>trim()</b> and <b>trim_rect()</b> methods.</p> <p>Parameters:</p> </dd>
</dl> <ul> <li>&quot;image&quot; - the image to base the color list on. Required.</li> <li>&quot;auto&quot; - the mechanism used to produce the color list, one of:</li>
</ul> <ul> <li>1 - a &quot;best&quot; mechanism is selected, this is currently the &quot;center&quot; method, but it subject to change.</li> <li>&quot;center&quot;, &quot;centre&quot; - the pixels at the center of each side of the image are used.</li>
</ul> <p>Default: 1.</p> <ul> <li>&quot;tolerance&quot; - used to control the range of pixel colors to be accepted as part of the color list. Default: 0.01.</li> <li>&quot;name&quot; - used internally to attribute errors back to the original method. Default: &quot;auto&quot;.</li>
</ul> 
<p>If any method returns an error you can fetch a diagnostic from &quot;Imager-&gt;errstr&quot;.</p> <h2>THREADS</h2>
<p>Imager::TrimColorList objects are properly duplicated when new perl threads are created.</p> <h2>AUTHOR</h2>
<p>Tony Cook &lt;tonyc@cpan.org&gt;</p> <h2>HISTORY</h2>
<p>Originally the range handling for this was going to be embedded in the <b>trim()</b> method, but this meant that every called that used color ranges would pay some cost as the range list was checked for names (vs color objects) and non-standard forms such as single colors and the color plus variance.</p>
<p>The object allows a simple test for the <b>trim()</b> &quot;colors&quot; parameter that doesn't pay that cost, and still allows a caller to use the explicit convention.</p>
