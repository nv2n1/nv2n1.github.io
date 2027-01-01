---
title: "PDL::Func(3)"
name: "pdl-func"
section: "3"
letter: "p"
url: "/docs/linux/man/3-pdl-func/"
description: "PDL::Func – interpolation, integration, & gradient estimation (differentiation) of functions"
---

<p>PDL::Func – interpolation, integration, &amp; gradient estimation (differentiation) of functions</p> <h2>SYNOPSIS</h2>
<pre><code> use PDL::Func;
 use PDL::Math;
 # somewhat pointless way to estimate cos and sin,
 # but is shows that you can broadcast if you want to
 # (and the library lets you)
 #
 my $obj = PDL::Func-&gt;init( Interpolate =&gt; "Hermite" );
 #
 my $x = pdl( 0 .. 45 ) * 4 * 3.14159 / 180;
 my $y = cat( sin($x), cos($x) );
 $obj-&gt;set( x =&gt; $x, y =&gt; $y, bc =&gt; "simple" );
 #
 my $xi = pdl( 0.5, 1.5, 2.5 );
 my $yi = $obj-&gt;interpolate( $xi );
 #
 print "sin( $xi ) equals ", $yi-&gt;slice(':,(0)'), "\n";
 sin( [0.5 1.5 2.5] ) equals  [0.87759844 0.070737667 -0.80115622]
 #
 print "cos( $xi ) equals ", $yi-&gt;slice(':,(1)'), "\n";
 cos( [0.5 1.5 2.5] ) equals  [ 0.4794191 0.99768655 0.59846449]
 #
 print sin($xi), "\n", cos($xi), "\n";
 [0.47942554 0.99749499 0.59847214]
 [0.87758256 0.070737202 -0.80114362]</code></pre><h2>DESCRIPTION</h2>
<p>This module aims to provide a uniform interface to the various interpolation methods available to PDL. The idea is that a different interpolation scheme can be used just by changing an attribute of a &quot;PDL::Func&quot; object. Some interpolation schemes (as exemplified by the SLATEC library) also provide additional functionality, such as integration and gradient estimation.</p>
<p>Throughout this documentation, $x and $y refer to the function to be interpolated whilst $xi and $yi are the interpolated values.</p>
<p>The available types, or <i>schemes</i>, of interpolation are listed below. Also given are the valid attributes for each scheme: the flag value indicates whether it can be set (s), got (g), and if it is required (r) for the method to work.</p> <h3>Interpolate =&gt; Linear</h3>
<p>An extravagent way of calling the linear interpolation routine PDL::Primitive::interpolate.</p>
<p>The valid attributes are:</p>

<pre> Attribute    Flag  Description
 x            sgr   x positions of data
 y            sgr   function values at x positions
 err          g     error flag
</pre> <h3>Interpolate =&gt; Hermite</h3>
<p>Use the piecewise cubic Hermite interpolation routines from the SLATEC library.</p>
<p>The valid attributes are:</p>

<pre> Attribute    Flag  Description
 x            sgr   x positions of data
 y            sgr   function values at x positions
 bc           sgr   boundary conditions
 g            g     estimated gradient at x positions
 err          g     error flag
</pre>
<p>Given the initial set of points &quot;(x,y)&quot;, an estimate of the gradient is made at these points, using the given boundary conditions. The gradients are stored in the &quot;g&quot; attribute, accessible via:</p>

<pre> $gradient = $obj-&gt;get( 'g' );
</pre>
<p>However, as this gradient is only calculated 'at the last moment', &quot;g&quot; will only contain data <i>after</i> one of &quot;interpolate&quot;, &quot;gradient&quot;, or &quot;integrate&quot; is used.</p>
<p><i>Boundary conditions for the Hermite routines</i></p>
<p>If your data is monotonic, and you are not too bothered about edge effects, then the default value of &quot;bc&quot; of &quot;simple&quot; is for you. Otherwise, take a look at the description of PDL::Primitive::pchip_chic and use a hash reference for the &quot;bc&quot; attribute, with the following keys:</p>
<dl> 
<dt>monotonic</dt> 
<dd>0 if the interpolant is to be monotonic in each interval (so the gradient will be 0 at each switch point), otherwise the gradient is calculated using a 3-point difference formula at switch points. If &gt; 0 then the interpolant is forced to lie close to the data, if &lt; 0 no such control is imposed. Default = <b>0</b>.</dd> 
<dt>start</dt> 
<dd>A perl list of one or two elements. The first element defines how the boundary condition for the start of the array is to be calculated; it has a range of &quot;-5 .. 5&quot;, as given for the &quot;ic&quot; parameter of pchip_chic. The second element, only used if options 2, 1, -1, or 2 are chosen, contains the value of the &quot;vc&quot; parameter. Default = <b>[ 0 ]</b>.</dd> 
<dt>end</dt> 
<dd>As for &quot;start&quot;, but for the end of the data.</dd>
</dl>
<p>An example would be</p>

<pre> $obj-&gt;set( bc =&gt; { start =&gt; [ 1, 0 ], end =&gt; [ 1, -1 ] } )
</pre>
<p>which sets the first derivative at the first point to 0, and at the last point to -1.</p> <h3>Interpolate =&gt; CSpline</h3>
<p>Use the cubic spline interpolation routines from the SLATEC library's PCHIP package.</p>
<p>The valid attributes are:</p>

<pre> Attribute    Flag  Description
 x            sgr   x positions of data
 y            sgr   function values at x positions
 bc           sgr   boundary conditions (see Hermite but no &quot;simple&quot; or monotonic)
 g            g     estimated gradient at x positions
 err          g     error flag
</pre>
<p>Given the initial set of points &quot;(x,y)&quot;, an estimate of the gradient is made at these points, using the given parameters. The gradients are stored in the &quot;g&quot; attribute, accessible via:</p>

<pre> $gradient = $obj-&gt;get( 'g' );
</pre>
<p>However, as this gradient is only calculated 'at the last moment', &quot;g&quot; will only contain data <i>after</i> one of &quot;interpolate&quot;, &quot;gradient&quot;, or &quot;integrate&quot; is used.</p> <h3>Errors</h3>
<p>The &quot;status&quot; method provides a simple mechanism to check if the previous method was successful. If the function returns an error flag, then it is stored in the &quot;err&quot; attribute. To find out which routine was used, use the &quot;routine&quot; method.</p> <h2>FUNCTIONS</h2> <h3>init</h3>
<pre> $obj = PDL::Func-&gt;init( Interpolate =&gt; &quot;Hermite&quot;, x =&gt; $x, y =&gt; $y );
 $obj = PDL::Func-&gt;init( { x =&gt; $x, y =&gt; $y } );
</pre>
<p>Create a PDL::Func object, which can interpolate, and possibly integrate and calculate gradients of a dataset.</p>
<p>If not specified, the value of Interpolate is taken to be &quot;Linear&quot;, which means the interpolation is performed by PDL::Primitive::interpolate. A value of &quot;Hermite&quot; uses piecewise cubic Hermite functions, which also allows the integral and gradient of the data to be estimated.</p>
<p>Options can either be provided directly to the method, as in the first example, or within a hash reference, as shown in the second example.</p> <h3>set</h3>
<pre> my $nset = $obj-&gt;set( x =&gt; $newx, y =&gt; $newy );
 my $nset = $obj-&gt;set( { x =&gt; $newx, y =&gt; $newy } );
</pre>
<p>Set attributes for a PDL::Func object.</p>
<p>The return value gives the number of the supplied attributes which were actually set.</p> <h3>get</h3>
<pre> my $x         = $obj-&gt;get( x );
 my ( $x, $y ) = $obj-&gt;get( qw( x y ) );
</pre>
<p>Get attributes from a PDL::Func object.</p>
<p>Given a list of attribute names, return a list of their values; in scalar mode return a scalar value. If the supplied list contains an unknown attribute, &quot;get&quot; returns a value of &quot;undef&quot; for that attribute.</p> <h3>scheme</h3>
<pre> my $scheme = $obj-&gt;scheme;
</pre>
<p>Return the type of interpolation of a PDL::Func object.</p>
<p>Returns either &quot;Linear&quot;, &quot;Hermite&quot;, or &quot;CSpline&quot;.</p> <h3>status</h3>
<pre> my $status = $obj-&gt;status;
</pre>
<p>Returns the status of a PDL::Func object.</p>
<p>This method provides a high-level indication of the success of the last method called (except for &quot;get&quot; which is ignored). Returns <b>1</b> if everything is okay, <b>0</b> if there has been a serious error, and <b>-1</b> if there was a problem which was not serious. In the latter case, &quot;$obj-&gt;get(&quot;err&quot;)&quot; may provide more information, depending on the particular scheme in use.</p> <h3>routine</h3>
<pre> my $name = $obj-&gt;routine;
</pre>
<p>Returns the name of the last routine called by a PDL::Func object.</p>
<p>This is mainly useful for decoding the value stored in the &quot;err&quot; attribute.</p> <h3>attributes</h3>
<pre> $obj-&gt;attributes;
 PDL::Func-&gt;attributes;
</pre>
<p>Print out the flags for the attributes of a PDL::Func object.</p>
<p>Useful in case the documentation is just too opaque!</p>

<pre> PDL::Func-&gt;attributes;
 Flags  Attribute
  SGR    x
  SGR    y
  G      err
</pre> <h3>interpolate</h3>
<pre> my $yi = $obj-&gt;interpolate( $xi );
</pre>
<p>Returns the interpolated function at a given set of points (PDL::Func).</p>
<p>A status value of -1, as returned by the &quot;status&quot; method, means that some of the $xi points lay outside the range of the data. The values for these points were calculated by extrapolation (the details depend on the scheme being used).</p> <h3>gradient</h3>
<pre> my $gi          = $obj-&gt;gradient( $xi );
 my ( $yi, $gi ) = $obj-&gt;gradient( $xi );
</pre>
<p>Returns the derivative and, optionally, the interpolated function for other than the &quot;Linear&quot; scheme (PDL::Func).</p> <h3>integrate</h3>
<pre> my $ans = $obj-&gt;integrate( index =&gt; pdl( 2, 5 ) );
 my $ans = $obj-&gt;integrate( x =&gt; pdl( 2.3, 4.5 ) );
</pre>
<p>Integrate the function stored in the PDL::Func object, if the scheme is &quot;Hermite&quot;.</p>
<p>The integration can either be between points of the original &quot;x&quot; array (&quot;index&quot;), or arbitrary x values (&quot;x&quot;). For both cases, a two element ndarray should be given, to specify the start and end points of the integration.</p>
<dl> 
<dt>index</dt> 
<dd>The values given refer to the indices of the points in the &quot;x&quot; array.</dd> 
<dt>x</dt> 
<dd>The array contains the actual values to integrate between.</dd>
</dl>
<p>If the &quot;status&quot; method returns a value of -1, then one or both of the integration limits did not lie inside the &quot;x&quot; array. <i>Caveat emptor</i> with the result in such a case.</p> <h3>pchip</h3>
<p>Convenience function to interpolate using &quot;Hermite&quot; method. Exportable.</p>

<pre>  use PDL::Func qw(pchip);
  $yi = pchip($x, $y, $xi);
</pre> <h3>spline</h3>
<p>Convenience function to interpolate using &quot;CSpline&quot; method. Exportable.</p>

<pre>  use PDL::Func qw(spline);
  $yi = spline($x, $y, $xi);
</pre> <h2>TODO</h2>
<p>It should be relatively easy to provide an interface to other interpolation routines, such as those provided by the Gnu Scientific Library (GSL), or the B-spline routines in the SLATEC library.</p>
<p>In the documentation, the methods are preceded by &quot;PDL::Func::&quot; to avoid clashes with functions such as &quot;set&quot; when using the &quot;help&quot; or &quot;apropos&quot; commands within <i>perldl</i>.</p> <h2>AUTHOR</h2>
<p>Copyright (C) 2000,2001 Doug Burke (dburke@cfa.harvard.edu). All rights reserved. There is no warranty. You are allowed to redistribute this software / documentation as described in the file COPYING in the PDL distribution.</p>
<p>Thanks to Robin Williams, Halldór Olafsson, and Vince McIntyre.</p>
