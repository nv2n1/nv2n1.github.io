---
title: "Geo::Coordinates::ITM(3)"
name: "geo-coordinates-itm"
section: "3"
letter: "g"
url: "/docs/linux/man/3-geo-coordinates-itm/"
description: "Geo::Coordinates::ITM – Convert coordinates between lat/lon and Irish Transverse Mercator"
---

<p>Geo::Coordinates::ITM – Convert coordinates between lat/lon and Irish Transverse Mercator</p> <h2>VERSION</h2>
<p>This document describes Geo::Coordinates::ITM version 0.02</p> <h2>SYNOPSIS</h2>
<pre><code>  use Geo::Coordinates::ITM qw( ll_to_grid grid_to_ll );
  my ( $lat, $lon ) = grid_to_ll( $east, $north );
  my ( $east, $north ) = ll_to_grid( $lat, $lon );</code></pre><h2>DESCRIPTION</h2>
<p>Convert back and forth between Irish Transverse Mercator grid and WGS84. The conversion code was stolen wholesale from &lt;http://bit.ly/ZqpUA&gt;.</p>

<pre>  http://svn.geograph.org.uk/svn/branches/british-isles/libs/geograph \
    /conversionslatlong.class.php
</pre>
<p>Nothing is exported by default. The exportable functions are &quot;ll_to_grid&quot; and &quot;grid_to_ll&quot;.</p> <h2>INTERFACE</h2> <h3>&quot;ll_to_grid&quot;</h3>
<p>Convert a latitude, longitude (WGS84) coordinate pair into an ITM easting and northing.</p>

<pre>  my ( $east, $north ) = ll_to_grid( $lat, $lon );
</pre> <h3>&quot;grid_to_ll&quot;</h3>
<p>Convert an ITM easting, northing pair to a WGS84 latitude, longitude.</p>

<pre>  my ( $lat, $lon ) = grid_to_ll( $east, $north );
</pre> <h2>BUGS</h2>
<p>Please report any bugs or feature requests to &quot;bug-geo-coordinates-itm@rt.cpan.org&quot;, or through the web interface at &lt;http://rt.cpan.org&gt;.</p> <h2>AUTHOR</h2>
<p>Andy Armstrong &quot;&lt;andy@hexten.net&gt;&quot;</p>
<p>Code gratefully stolen from &lt;http://bit.ly/ZqpUA&gt;</p>

<pre>  http://svn.geograph.org.uk/svn/branches/british-isles/libs/geograph \
    /conversionslatlong.class.php
</pre> <h2>LICENCE AND COPYRIGHT</h2>
<p>Copyright (c) 2009, Andy Armstrong &quot;&lt;andy@hexten.net&gt;&quot;.</p>
<p>This module is free software; you can redistribute it and/or modify it under the same terms as Perl itself. See perlartistic.</p>
