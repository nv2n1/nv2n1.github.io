---
title: "Geo::Coordinates::OSGB(3)"
name: "geo-coordinates-osgb"
section: "3"
letter: "g"
url: "/docs/linux/man/3-geo-coordinates-osgb/"
description: "Geo::Coordinates::OSGB – Convert coordinates between Lat/Lon and the British National Grid"
---

<p>Geo::Coordinates::OSGB – Convert coordinates between Lat/Lon and the British National Grid</p>
<p>An implementation of co-ordinate conversion for England, Wales, and Scotland based on formulae and data published by the Ordnance Survey of Great Britain.</p> <h2>VERSION</h2>
<p>2.20</p> <h2>SYNOPSIS</h2>
<pre><code>  use Geo::Coordinates::OSGB qw(ll_to_grid grid_to_ll);
  ($easting,$northing) = ll_to_grid($lat,$lon);
  ($lat,$lon) = grid_to_ll($easting,$northing);</code></pre><h2>DESCRIPTION</h2>
<p>These modules convert accurately between OSGB national grid references and coordinates given in latitude and longitude.</p>
<p>The default &quot;ellipsoid model&quot; used for the conversions is the <i>de facto</i> international standard WGS84. This means that you can take latitude and longitude readings from your GPS receiver, or read them from Wikipedia, or Google Earth, or your car's sat-nav, and use this module to convert them to accurate British National grid references for use with one of the Ordnance Survey's paper maps. And <i>vice versa</i>, of course.</p>
<p>The module is implemented purely in Perl, and should run on any platform with Perl version 5.8 or better.</p>
<p>In this description, the abbreviations `OS' and `OSGB' mean `the Ordnance Survey of Great Britain': the British government agency that produces the standard maps of England, Wales, and Scotland. Any mention of `sheets' or `maps' refers to one or more of the map sheets defined in the accompanying maps module.</p>
<p>This code is written for the British national grid system. It is of no use outside Britain. In fact it's only really useful in the areas covered by the OS's main series of maps, which exclude the Channel Islands and Northern Ireland.</p> <h2>SUBROUTINES/METHODS</h2>
<p>The following functions can be exported from the &quot;Geo::Coordinates::OSGB&quot; module:</p>

<pre>    grid_to_ll 
    ll_to_grid
</pre>
<p>Neither of these is exported by default.</p> <h3>Main subroutines</h3>
<p><i></i><i>&quot;ll_to_grid(lat, lon)&quot;</i><i></i></p>
<p>&quot;ll_to_grid&quot; translates a latitude and longitude pair into a grid easting and northing pair.</p>
<p>When called in a list context, &quot;ll_to_grid&quot; returns the easting and northing as a list of two. When called in a scalar context, it returns a single string with the numbers separated by a space.</p>
<p>The arguments should be supplied as real numbers representing decimal degrees, like this:</p>

<pre>    my ($e,$n) = ll_to_grid(51.5, -2.1); # (393154.801, 177900.605)
</pre>
<p>Following the normal mathematical convention, positive arguments mean North or East, negative South or West.</p>
<p>If you have data with degrees, minutes, and seconds, you can convert them to decimals like this:</p>

<pre>    my ($e,$n) = ll_to_grid(51+25/60, 0-5/60-2/3600);
</pre>
<p>If you have trouble remembering the order of the arguments, or the returned values, note that latitude comes before longitude in the alphabet too, as easting comes before northing. However, since reasonable latitudes for the OSGB are in the range 49 to 61, and reasonable longitudes in the range -9 to +2, &quot;ll_to_grid&quot; accepts the arguments in either order; if your longitude is larger than your latitude, then the values of the arguments will be silently swapped.</p>
<p>You can also supply the arguments as named keywords (but be sure to use the curly braces so that you pass them as a reference):</p>

<pre>    my ($e,$n) = ll_to_grid( { lat =&gt; 51.5, lon =&gt; -2.1 } );
</pre>
<p>The easting and northing will be returned as the orthogonal distances in metres from the `false point of origin' of the British Grid (which is a point some way to the south-west of the Scilly Isles). The returned pair refers to a point on the usual OSGB grid, which extends from the Scilly Isles in the south west to the Shetlands in the north.</p>

<pre>    my ($e,$n) = ll_to_grid(51.5, -2.1); # (393154.807, 177900.595)
    my $s      = ll_to_grid(51.5, -2.1); # &quot;393154.807 177900.595&quot;
</pre>
<p>If the coordinates you supply are in the area covered by the OSTN transformation data, then the results will be rounded to 3 decimal places, which corresponds to the nearest millimetre. If they are outside the coverage then the conversion is automagically done using a Helmert transformation instead of the OSTN data. The results will be rounded to the nearest metre in this case, although you probably should not rely on the results being more accurate than about 5m.</p>
<p>With the older OSTN02 dataset, coverage extended only to about 3km offshore, but the current OSTN15 dataset extends coverage to the whole grid area from (0,0) to (700000, 1250000), so you have be really far away to get whole metres. Even points well away from land, like this one:</p>

<pre>   # A point in the sea, to the north-west of Coll
   my $s = ll_to_grid(56.75,-7);
</pre>
<p>will get an accurate conversion. With OSTN02 that returned &quot;94471 773206&quot; but with OSTN15 you get &quot;94469.597 773209.464&quot;. For your sake, I hope you are never in a situation at sea off Coll where the 3 metres difference is important.</p>
<p>The numbers returned may be negative if your latitude and longitude are far enough south and west, but beware that the transformation is less and less accurate or useful the further you get from the British Isles.</p>
<p>If you want the result presented in a more traditional grid reference format you should pass the results to one of the grid formatting routines from Grid.pm. Like this.</p>

<pre>    my $s = ll_to_grid(51.5, -2.1);              # &quot;393154.807 177900.595&quot;
    $s = format_grid(ll_to_grid(51.5,-2.1));     # &quot;ST 931 779&quot;
    $s = format_grid_GPS(ll_to_grid(51.5,-2.1)); # &quot;ST 93154 77900&quot;
    $s = format_grid_map(ll_to_grid(51.5,-2.1)); # &quot;ST 931 779 on A:173, B:156, C:157&quot;
</pre>
<p>&quot;ll_to_grid()&quot; also takes an optional argument that sets the ellipsoid model to use. This defaults to `WGS84', the name of the normal model for working with normal GPS coordinates, but if you want to work with the traditional latitude and longitude values printed around the edges of OS maps before 2015 then you should add an optional shape parameter like this:</p>

<pre>    my ($e, $n) = ll_to_grid(49,-2, {shape =&gt; 'OSGB36'});
</pre>
<p>Incidentally, if you make this call above you will get back &quot;(400000, -100000)&quot; which are the coordinates of the `true point of origin' of the British grid. You should get back an easting of 400000 for any point with longitude 2W since this is the central meridian used for the OSGB projection. However you will get a slightly different value unless you specify &quot;{shape =&gt; 'OSGB36'}&quot; because the WGS84 meridians are not quite the same as OSGB36.</p>
<p><i></i><i>&quot;grid_to_ll(e,n)&quot;</i><i></i></p>
<p>The routine &quot;grid_to_ll()&quot; takes an easting and northing pair representing the distance in metres from the `false point of origin' of the OSGB grid and returns a pair of real numbers representing the equivalent longitude and latitude coordinates in the WGS84 model.</p>
<p>Following convention, positive results are North of the equator and East of the prime meridian, negative numbers are South and West. The fractional parts of the results represent decimal fractions of degrees.</p>
<p>No special processing is done in scalar context because there is no obvious assumption about how to round the results. You will just get the length of the list returned, which is 2.</p>
<p>The arguments must be an (easting, northing) pair representing the absolute grid reference in metres from the point of origin. You can get these from a traditional grid reference string by calling &quot;parse_grid()&quot; first.</p>

<pre>    my ($lat, $lon) = grid_to_ll(parse_grid('SM 349 231'))
</pre>
<p>An optional last argument defines the ellipsoid model to use just as it does for &quot;ll_to_grid()&quot;. This is only necessary is you are working with an ellipsoid model other than WGS84. Pass the argument as a hash ref with a `shape' key.</p>

<pre>    my ($lat, $lon) = grid_to_ll(400000, 300000, {shape =&gt; 'OSGB36'});
</pre>
<p>If you like named arguments then you can use a single hash ref for all of them (this is strictly optional):</p>

<pre>    my ($lat, $lon) = grid_to_ll({ e =&gt; 400000, n =&gt; 300000, shape =&gt; 'OSGB36'});
</pre>
<p>The results returned will be floating point numbers with the default Perl precision. Unless you are running with long double precision floats you will get 13 decimal places for latitude and 14 places for longitude; but this does not mean that the calculations are accurate to that many places. The OS online conversion tools return decimal degrees to only 6 places. A difference of 1 in the sixth decimal place represents a distance on the ground of about 10 cm. This is probably a good rule of thumb for the reliability of these calculations, but all the available decimal places are returned so that you can choose the rounding that is appropriate for your application. Here's one way to do that:</p>

<pre>    my ($lat, $lon) = map { sprintf &quot;%.6f&quot;, $_ } grid_to_ll(431234, 312653);
</pre> <h3>Additional subroutines</h3>
<p><i></i><i>&quot;set_default_shape(shape)&quot;</i><i></i></p>
<p>The default ellipsoid shape used for conversion to and from latitude and longitude is `WGS84' as used in the international GPS system. This default is set every time that you load the module. If you want to process or produce a large number latitude and longitude coordinates in the British Ordnance Survey system (as printed round the edges of OS Landranger and Explorer maps before 2015) you can use &quot;set_default_shape('OSGB36');&quot; to set the default shape to OSGB36. This saves you having to add &quot;{ shape =&gt; 'OSGB36' }&quot; to every call of &quot;ll_to_grid&quot; or &quot;grid_to_ll&quot;.</p>
<p>You can use &quot;set_default_shape('WGS84');&quot; to set the default shape back to WGS84 again when finished with OSGB36 coordinates.</p>
<p><i></i><i>&quot;ll_to_grid_helmert(lat, lon)&quot;</i><i></i></p>
<p>You can use this function to do a conversion from WGS84 lat/lon to the OS grid without using the whole OSTN data set. The algorithm used is known as a Helmert transformation. This is the usual coordinate conversion algorithm implemented in most consumer-level GPS devices, which generally do not have enough memory space for the whole of OSTN. It is based on parameters supplied by the OS; they suggest that in most of the UK this conversion is accurate to within about 5m.</p>

<pre>    my ($e, $n) = ll_to_grid_helmert(51.477811, -0.001475);  # RO Greenwich
</pre>
<p>The input must be decimal degrees in the WGS84 model, with latitude first and longitude second. The results are rounded to the nearest whole metre. They can be used with &quot;format_grid&quot; in the same way as the results from &quot;ll_to_grid&quot;.</p>
<p>This function is called automatically by &quot;ll_to_grid&quot; if your coordinates are WGS84 and lie outside the OSTN polygon.</p>
<p><i></i><i>&quot;grid_to_ll_helmert(e,n)&quot;</i><i></i></p>
<p>You can use this function to do a slightly quicker conversion from OS grid references to WGS84 latitude and longitude coordinates without using the whole OSTN data set. The algorithm used is known as a Helmert transformation. This is the usual coordinate conversion algorithm implemented in most consumer-level GPS devices. It is based on parameters supplied by the OS; they suggest that in most of the UK this conversion is accurate to within about 5m.</p>

<pre>    my ($lat, $lon) = grid_to_ll_helmert(538885, 177322);
</pre>
<p>The input must be in metres from false point of origin (as produced by &quot;parse_grid&quot;) and the results are in decimal degrees using the WGS84 model.</p>
<p>The results are returned with the full Perl precision in the same way as &quot;grid_to_ll&quot; so that you can choose an appropriate rounding for your needs. Four or five decimal places is probably appropriate in most cases. This represents somewhere between 1 and 10 m on the ground.</p>
<p>This function is called automatically by &quot;grid_to_ll&quot; if the grid reference you supply lies outside the OSTN polygon. (All such spots are far out to sea). The results are only useful close to mainland Britain.</p>
<p><i>Importing all the functions</i></p>
<p>You can import all the functions defined in &quot;OSGB.pm&quot; with an &quot;:all&quot; tag.</p>

<pre>    use Geo::Coordinates::OSGB ':all';
</pre> <h2>EXAMPLES</h2>
<pre>  use Geo::Coordinates::OSGB qw/ll_to_grid grid_to_ll/;
  # Latitude and longitude according to the WGS84 model
  ($lat, $lon) = grid_to_ll($e, $n);
  # and to go the other way
  ($e, $n) = ll_to_grid($lat,$lon);
</pre>
<p>See the test files for more examples of usage.</p> <h2>BUGS AND LIMITATIONS</h2>
<p>The formulae supplied by the OS and used for the conversion routines are specifically designed to be close floating-point approximations rather than exact mathematical equivalences. So after round-trips like these:</p>

<pre>  ($lat1,$lon1) = grid_to_ll(ll_to_grid($lat0,$lon0));
  ($e1,$n1)     = ll_to_grid(grid_to_ll($e0,$n0));
</pre>
<p>neither &quot;$lat1 == $lat0&quot; nor &quot;$lon1 == $lon0&quot; nor &quot;$e1 == $e0&quot; nor &quot;$n1 == $n0&quot; exactly. However the differences should be very small.</p>
<p>The OS formulae were designed to give an accuracy of about 1 mm of error. This means that you can rely on the third decimal place for grid references and about the seventh or eighth for latitude and longitude (although the OS themselves only provide six decimal places in their results).</p>
<p>For all of England, Wales, Scotland, and the Isle of Man the error will be tiny. All other areas, like Northern Ireland, the Channel Islands or Rockall, and any areas of sea more than a few miles off shore, are outside the coverage of OSTN, so the simpler, less accurate transformation is used. The OS state that this is accurate to about 5m but that the parameters used are only valid in the reasonably close vicinity of the British Isles.</p>
<p>Not enough testing has been done. I am always grateful for the feedback I get from users, but especially for problem reports that help me to make this a better module.</p> <h2>DIAGNOSTICS</h2>
<p>The only error message you will get from this module is about the ellipsoid shape used for the transformation. If you try to set &quot;{shape =&gt; 'blah'}&quot; the module will croak with a message saying &quot;Unknown shape: blah&quot;. The shape should be one of the shapes defined: WGS84 or OSGB36.</p>
<p>Should this software not do what you expect, then please first read this documentation, secondly verify that you have installed it correctly and that it passes all the installation tests on your set up, thirdly study the source code to see what it's supposed to be doing, fourthly get in touch to ask me about it.</p> <h2>CONFIGURATION AND ENVIRONMENT</h2>
<p>There is no configuration required either of these modules or your environment. It should work on any recent version of Perl, on any platform.</p> <h2>DEPENDENCIES</h2>
<p>Perl 5.10 or better.</p> <h2>INCOMPATIBILITIES</h2>
<p>None known.</p> <h2>LICENSE AND COPYRIGHT</h2>
<p>Copyright (C) 2002-2017 Toby Thurston</p>
<p>OSTN transformation data included in this module is freely available from the Ordnance Survey but remains Crown Copyright (C) 2002</p>
<p>This program is free software; you can redistribute it and/or modify it under the terms of the GNU General Public License as published by the Free Software Foundation; either version 2 of the License, or (at your option) any later version.</p>
<p>This program is distributed in the hope that it will be useful, but WITHOUT ANY WARRANTY; without even the implied warranty of MERCHANTABILITY or FITNESS FOR A PARTICULAR PURPOSE. See the GNU General Public License for more details.</p>
<p>You should have received a copy of the GNU General Public License along with this program; if not, write to the Free Software Foundation, Inc., 51 Franklin Street, Fifth Floor, Boston, MA 02110-1301 USA.</p> <h2>AUTHOR</h2>
<p>Toby Thurston -- 29 Oct 2017</p>
<p>toby@cpan.org</p> <h2>SEE ALSO</h2>
<p>See Geo::Coordinates::OSGB::Grid for routines to format grid references.</p>
<p>The UK Ordnance Survey's explanations on their web pages.</p>
<p>See Geo::Coordinates::Convert for a general approach (not based on the OSGB).</p>
