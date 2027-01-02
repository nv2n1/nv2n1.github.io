---
title: "Geo::Gpx::Point(3)"
name: "geo-gpx-point"
section: "3"
letter: "g"
url: "/docs/linux/man/3-geo-gpx-point/"
description: "Geo::Gpx::Point – Class to store and edit GPX Waypoints"
---

<p>Geo::Gpx::Point – Class to store and edit GPX Waypoints</p> <h2>SYNOPSIS</h2>
<pre><code>  use Geo::Gpx::Point;</code></pre><h2>DESCRIPTION</h2>
<p>Geo::Gpx::Point provides a data structure for GPX points and provides accessor methods to read and edit point data.</p> <h3>Constructor Method</h3>
<dl> 
<dt>new( lat =&gt; $lat, lon =&gt; $lon [, ele =&gt; $ele, desc =&gt; $desc, … ] )</dt> 
<dd>Create and return a new point as per the fields provided, which can be any of &quot;lat lon ele time magvar geoidheight name cmt desc src link sym type fix sat hdop vdop pdop ageofdgpsdata dgpsid&quot;. Most expect numberial values except: &quot;name&quot;, &quot;cmt&quot;, &quot;desc&quot;, &quot;src&quot;, &quot;sym&quot;, &quot;type&quot;, &quot;fix&quot; that can contain strings. <p>&quot;lat&quot; and &quot;lon&quot; are required, all others keys are optional.</p>  <pre>  %fields = ( lat =&gt; 47.0871, lon =&gt; 70.9318, ele =&gt; 808.000, name =&gt; 'MSA', desc =&gt; 'A nice view of the River at the top');
  $pt = Geo::Gpx::Point-&gt;new( %fields );
    </pre> <p>The &quot;link&quot; field is expected to be structured as:</p>  <pre>  link =&gt; { href =&gt; 'http://hexten.net/', text =&gt; 'Hexten', type =&gt; 'Blah' },
    </pre> </dd> 
<dt>flex_coordinates( $lat, $lon, %fields )</dt> 
<dd>Takes latitude and longitude decimal values or strings and returns a &quot;Geo::Gpx::Point&quot; object. The latitude should always appear before the longitude and both can be in formatted form (i.e Degrees, Minutes, Seconds or &quot;dms&quot;) and the constructor will attempt to convert them to decimals. Any other <i>%fields</i><i></i> are optional.  <pre>  $pt = Geo::Gpx::Point-&gt;flex_coordinates( '47.0871', '-70.9318', desc =&gt; 'Mont Ste-Anne' );
    </pre> <p>If a string reference is passed as the first argument (instead of <i>$lat</i><i></i> and <i></i><i>$lon</i><i></i>), the constructor will attempt to parse it as coordinates (decimal-form only). For instance you can simply call &quot;flex_coordinates( '47.0871 -70.9318' )&quot; with or without a comma along with optional fields.</p>  <pre>  $str_ref = \'47.0871 -70.9318';
  $pt = Geo::Gpx::Point-&gt;flex_coordinates($str_ref, desc =&gt; 'Mont Ste-Anne' );
    </pre> </dd> 
<dt><b>clone()</b></dt> 
<dd>Returns a deep copy of the &quot;Geo::Gpx::Point&quot;.  <pre>  $clone = $ggp-&gt;clone;
    </pre> </dd>
</dl> <h3>AUTOLOAD Methods</h3>
<dl> 
<dt><i>field</i>( $value )</dt> 
<dd>Methods with respect to fields of the object can be autoloaded. <p>Possible fields consist of those listed and accepted by new(), specifically: lat, lon, ele, time, magvar, geoidheight, name, cmt, desc, src, link, sym, type, fix, sat, hdop, vdop, pdop, ageofdgpsdata, and dgpsid.</p> <p>Some fields may contain a value of 0. It is safer to check if a field is defined with &quot;if (defined $point-&gt;ele)&quot; rather than &quot;if ($point-&gt;ele)&quot;.</p> <p>Caution should be used if setting a <i>$value</i><i></i> as no checks are performed to ensure the value is appropriate or in the proper format.</p> </dd>
</dl> <h3>Object Methods</h3>
<dl> 
<dt>distance_to( $pt or lat =&gt; $lat, lon =&gt; $lon, [ %options ] )</dt> 
<dd>Returns the distance in meters from the &quot;Geo::Gpx::Point&quot; <i>$pt</i><i></i> or from the coordinates provided by <i></i><i>$lat</i><i></i> and <i></i><i>$lon</i><i></i>. The distance is calculated as the straight-line distance, ignoring any topography. <i></i><i>$pt</i><i></i> must be the first argument if specified. <p><i>%options</i><i></i> may be any of the following <i>key/value</i> pairs (all optional):</p> <p> <br/> &quot;dec =&gt; <i>$decimals</i>&quot;: how many digits to return after the decimal point. Defaults to 6 but this will change to 1 or 2 in the future. <br/> &quot;km =&gt; <i>boole</i>&quot;: scale the return value to kilometers rather than meters (default is false). <br/> &quot;rad =&gt; <i>$radius</i>&quot;: the earth's radius in kilometers (see below).</p> <p><i>$radius</i><i></i> should rarely be specified unless the user knows what they are doing. The default is the global average of 6371 kilometers and any value outside the 6357 to 6378 range will be ignored. This implies that a given value would affect the returned distance by at most 0.16 percent versus the global average.</p> </dd> 
<dt><b>to_geocalc()</b></dt> 
<dd>Returns a point as a Geo::Calc object. (Requires that the Geo::Calc module be installed.)</dd> 
<dt><b>to_tcx()</b></dt> 
<dd>Returns a point as a basic Geo::TCX::Trackpoint object, i.e. a point with only Position information. (Requires that the Geo::TCX module be installed.)</dd> 
<dt>time_datetime ()</dt> 
<dd>Return a DateTime object corresponding to the time of the point. The &quot;time_zone&quot; of the object will be 'UTC'. Specify &quot;time_zone =&gt; $tz&quot; to set a different one.</dd> 
<dt><b>summ()</b></dt> 
<dd>For debugging purposes mostly. Summarizes the fields of point by printing to screen. Returns nothing.</dd> 
<dt><b>as_string()</b></dt> 
<dd>Returns a string with the coordinates e.g. &quot;lat=&quot;47.0871&quot; lon=&quot;-70.9318&quot;&quot;.</dd>
</dl> <h3>Overloaded Methods</h3>
<p>as_string() is called when using a &quot;Geo::Gpx::Point&quot; instance as a string.</p> <h2>EXAMPLES</h2>
<p>Coming soon.</p> <h2>AUTHOR</h2>
<p>Patrick Joly &quot;&lt;patjol@cpan.org&gt;&quot;.</p> <h2>VERSION</h2>
<p>1.11</p> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/1-perl/">perl</a></b>(1).</p>
