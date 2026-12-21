---
title: "URI::geo(3)"
name: "uri-geo"
section: "3"
letter: "u"
url: "/docs/linux/man/3-uri-geo/"
description: "URI::geo – URI scheme for geo Identifiers"
---

<p>URI::geo – URI scheme for geo Identifiers</p> <h2>SYNOPSIS</h2>
<pre><code>  use URI;
  # Geo URI from textual uri
  my $guri = URI-&gt;new( 'geo:54.786989,-2.344214' );
  # From coordinates
  my $guri = URI::geo-&gt;new( 54.786989, -2.344214 );
  # Decode
  my ( $lat, $lon, $alt ) = $guri-&gt;location;
  my $latitude = $guri-&gt;latitude;
  # Update
  $guri-&gt;location( 55, -1 );
  $guri-&gt;longitude( -43.23 );</code></pre><h2>DESCRIPTION</h2>
<p>From &lt;http://geouri.org/&gt;:</p>

<pre>  More and more protocols and data formats are being extended by methods
  to add geographic information. However, all of those options are tied
  to that specific protocol or data format.
  A dedicated Uniform Resource Identifier (URI) scheme for geographic
  locations would be independent from any protocol, usable by any
  software/data format that can handle generich URIs. Like a &quot;mailto:&quot;
  URI launches your favourite mail application today, a &quot;geo:&quot; URI could
  soon launch your favourite mapping service, or queue that location for
  a navigation device.
</pre> <h2>SUBROUTINES/METHODS</h2> <h3>&quot;new&quot;</h3>
<p>Create a new URI::geo. The arguments should be either</p>
<ul> <li>latitude, longitude and optionally altitude</li> <li>a reference to an array containing lat, lon, alt</li> <li>a reference to a hash with suitably named keys or</li> <li>a reference to an object with suitably named accessors</li>
</ul>
<p>To maximize the likelihood that you can pass in some object that represents a geographical location and have URI::geo do the right thing we try a number of different accessor names.</p>
<p>If the object has a &quot;latlong&quot; method (e.g. Geo::Point) we'll use that. If there's a &quot;location&quot; method we call that. Otherwise we look for accessors called &quot;lat&quot;, &quot;latitude&quot;, &quot;lon&quot;, &quot;long&quot;, &quot;longitude&quot;, &quot;ele&quot;, &quot;alt&quot;, &quot;elevation&quot; or &quot;altitude&quot; and use them.</p>
<p>Often if you have an object or hash reference that represents a point you can pass it directly to &quot;new&quot;; so for example this will work:</p>

<pre>  use URI::geo;
  use Geo::Point;
  my $pt = Geo::Point-&gt;latlong( 48.208333, 16.372778 );
  my $guri = URI::geo-&gt;new( $pt );
</pre>
<p>As will this:</p>

<pre>  my $guri = URI::geo-&gt;new( { lat =&gt; 55, lon =&gt; -1 } );
</pre>
<p>and this:</p>

<pre>  my $guri = URI::geo-&gt;new( 55, -1 );
</pre>
<p>Note that you can also create a new &quot;URI::geo&quot; by passing a Geo URI to &quot;URI::new&quot;:</p>

<pre>  use URI;
  my $guri = URI-&gt;new( 'geo:55,-1' );
</pre> <h3>&quot;location&quot;</h3>
<p>Get or set the location of this geo URI.</p>

<pre>  my ( $lat, $lon, $alt ) = $guri-&gt;location;
  $guri-&gt;location( 55.3, -3.7, 120 );
</pre>
<p>When setting the location it is possible to pass any of the argument types that can be passed to &quot;new&quot;.</p> <h3>&quot;latitude&quot;</h3>
<p>Get or set the latitude of this geo URI.</p> <h3>&quot;longitude&quot;</h3>
<p>Get or set the longitude of this geo URI.</p> <h3>&quot;altitude&quot;</h3>
<p>Get or set the altitude &lt;https://en.wikipedia.org/wiki/Geo_URI_scheme#Altitude&gt; of this geo URI. To delete the altitude set it to &quot;undef&quot;.</p> <h3>&quot;crs&quot;</h3>
<p>Get or set the Coordinate Reference System &lt;https://en.wikipedia.org/wiki/Geo_URI_scheme#Coordinate_reference_systems&gt; of this geo URI. To delete the CRS set it to &quot;undef&quot;.</p> <h3>&quot;uncertainty&quot;</h3>
<p>Get or set the uncertainty &lt;https://en.wikipedia.org/wiki/Geo_URI_scheme#Uncertainty&gt; of this geo URI. To delete the uncertainty set it to &quot;undef&quot;.</p> <h3>&quot;field&quot;</h3> <h2>CONFIGURATION AND ENVIRONMENT</h2>
<p>URI::geo requires no configuration files or environment variables.</p> <h2>DEPENDENCIES</h2>
<p>URI</p> <h2>DIAGNOSTICS</h2>
<dl> 
<dt>&quot;Too many arguments&quot;</dt> 
<dd>The new method can only accept three parameters; latitude, longitude and altitude.</dd> 
<dt>&quot;Don't know how to convert point&quot;</dt> 
<dd>The new method doesn't know how to convert the supplied parameters into a URI::geo object.</dd> 
<dt>&quot;Need lat, lon or lat, lon, alt&quot;</dt> 
<dd>The new method needs two (latitude and longitude) or three (latitude, longitude and altitude) parameters in a list. Any less or more than this is an error.</dd> 
<dt>&quot;No such field: %s&quot;</dt> 
<dd>This field is not a known field for the URI::geo object.</dd> 
<dt>&quot;Badly formed geo uri&quot;</dt> 
<dd>The URI cannot be parsed as a URI</dd> 
<dt>&quot;Badly formed geo uri&quot;</dt> 
<dd>The URI cannot be parsed as a URI</dd> 
<dt>&quot;Latitude out of range&quot;</dt> 
<dd>Latitude may only be from -90 to +90</dd> 
<dt>&quot;Longitude out of range&quot;</dt> 
<dd>Longitude may only be from -180 to +180</dd>
</dl> <h2>INCOMPATIBILITIES</h2>
<p>None reported.</p> <h2>BUGS AND LIMITATIONS</h2>
<p>To report a bug, or view the current list of bugs, please visit &lt;https://github.com/libwww-perl/URI/issues&gt;</p> <h2>AUTHOR</h2>
<p>Andy Armstrong &quot;&lt;andy@hexten.net&gt;&quot;</p> <h2>LICENSE AND COPYRIGHT</h2>
<p>Copyright (c) 2009, Andy Armstrong &quot;&lt;andy@hexten.net&gt;&quot;.</p>
<p>This module is free software; you can redistribute it and/or modify it under the same terms as Perl itself. See perlartistic.</p>
