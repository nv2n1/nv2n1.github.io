---
title: "Geo::Coordinates::Transform(3)"
name: "geo-coordinates-transform"
section: "3"
letter: "g"
url: "/docs/linux/man/3-geo-coordinates-transform/"
description: "Geo::Coordinates::Transform – Transform Latitude/Longitude between various different coordinate functions"
---

<p>Geo::Coordinates::Transform – Transform Latitude/Longitude between various different coordinate functions</p> <h2>SYNOPSIS</h2>
<pre><code>  use Geo::Coordinates::Convert;
  # List of a lat/longs in various formats. 
  my @lst = ( 47.9805, -116.5586, '47 58.8300', '-116 33.5160', '47 58 49', '-116 33 30'); 
 
  my $cnv = new Geo::Coordinates::Convert();
  my $out_ref = []; # Array reference
  
  # Convert List to Decimal-Degrees... DD.DDDD
  $out_ref = $cnv-&gt;cnv_to_dd(\@lst); 
  
  # Convert List to Degree Decimal-Degrees... DD MM.MMMM
  $out_ref = $cnv-&gt;cnv_to_ddm(\@lst); 
  # Convert List to Degrees Minutes Decimal Seconds DD MM SS.SSSS
  $out_ref = $cnv-&gt;cnv_to_dms(\@lst);</code></pre><h2>DESCRIPTION</h2>
<p>There are several formats used to present geographic coordinates. For example:</p>

<pre> * DMS Degrees:Minutes:Seconds (48 30 30, -117 30' 30&quot;)
 * DM Degrees:Decimal-Minutes (48 30.5, -117 30.5'), 
 * DD Decimal-Degrees (48.5083333, -17.5083333)
</pre>
<p>This module converts a list of provided latitude and longitude coordinates in any of the three formats above (mixed input is ok) and converts to the desired format. Note that special characters or non-numerical characters such as &quot; will throw an warning and return NaN for that list item.</p>
<p>In addition, the input does not interpert N,S,W,E designators but expects coordinates to be in positive or negative representation.</p>
<p>Format of the output can be controlled via input arguments in the constructor. The arguments are expected to be in the form of a hash reference. For example:</p>

<pre>        # Change output format
        # Hash aruements are 
        # 'dd_fmt' = Decimal-Degrees format
        # 'dm_fmt' = Decimal-Minutes format
        # 'ds_fmt' = Decimal-Second format
        
        # Example 
        my $cnv = new Geo::Coordinates::Convert( {dd_fmt=&gt;'%3.2f', dm_fmt=&gt;'%3.1f', ds_fmt=&gt;'%d'} );
</pre>
<p>Minimal sanity checks are performed. 75 minutes will be handled as 1 degree and 15 minutes.</p> <h2>SEE ALSO</h2>
<p>The Geographic Coordinate System wiki ia good place for background documentation http://en.wikipedia.org/wiki/Geographic_coordinate_system</p>
<p>A useful web interface using this module can be found here.</p>
<p>http://perlworks.com/calculate/latitude-longitude-conversion/</p> <h2>METHODS</h2>
<p>Only three methods provided. Expected input is a reference to a list and output is a reference to list.</p>

<pre>  $out_ref = $cnv-&gt;cnv_to_dd(\@lst);   # To Degree Decimal-Degrees... DD.DDDDDDD
  $out_ref = $cnv-&gt;cnv_to_ddm(\@lst);  # To Degree Decimal-Minutes... DD MM.MMMM
  $out_ref = $cnv-&gt;cnv_to_dms(\@lst);  # To Degrees Minutes Decimal Seconds DD MM SS.SSSS
</pre> <h2>AUTHOR</h2>
<p>&lt;troxel at perlworks.com&gt;</p> <h2>COPYRIGHT AND LICENSE</h2>
<p>Copyright (C) 2010 by Troxel</p>
<p>This library is free software; you can redistribute it and/or modify it under the same terms as Perl itself, either Perl version 5.8.8 or, at your option, any later version of Perl 5 you may have available.</p>
