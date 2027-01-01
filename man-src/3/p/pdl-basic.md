---
title: "PDL::Basic(3)"
name: "pdl-basic"
section: "3"
letter: "p"
url: "/docs/linux/man/3-pdl-basic/"
description: "PDL::Basic – Basic utility functions for PDL"
---

<p>PDL::Basic -- Basic utility functions for PDL</p> <h2>DESCRIPTION</h2>
<p>This module contains basic utility functions for creating and manipulating ndarrays. Most of these functions are simplified interfaces to the more flexible functions in the modules PDL::Primitive and PDL::Slices.</p> <h2>SYNOPSIS</h2>
<pre><code> use PDL::Basic;</code></pre><h2>FUNCTIONS</h2> <h3>axisvals, xvals, yvals, zvals</h3>
<p>Fills an ndarray with index values on X, Y, Z, or Nth dimension</p>
<p>Uses similar specifications to zeroes and new_from_specification. <b>CAVEAT</b>: If you use the single argument ndarray form (top row in the usage table) the output will have the same type as the input, except that between 2.064 and 2.100, the returned ndarray will default to at least type &quot;double&quot;; as of 2.101 this upgrade is relaxed to &quot;float&quot;. As of 2.085, this will respect a given type as in the second or third form below.</p>

<pre> $x = xvals($somearray); # at least type float
 $x = xvals([OPTIONAL TYPE],$nx,$ny,$nz...);
 $x = xvals([OPTIONAL TYPE], $somarray-&gt;dims);
 $y = yvals($somearray); yvals(inplace($somearray));
 $y = yvals([OPTIONAL TYPE],$nx,$ny,$nz...);
 $z = zvals($somearray); zvals(inplace($somearray));
 $z = zvals([OPTIONAL TYPE],$nx,$ny,$nz...);
 $axisv = axisvals ($ndarray, $nth);
 $axisv = $ndarray-&gt;axisvals($nth);
 $axisv = axisvals ([type,] $nth, $dim0, $dim1, ...); # new in PDL 2.101
 $axisv = axisvals ($nth, [type,] $dim0, $dim1, ...); # new in PDL 2.101
</pre>
<p>See also &quot;allaxisvals&quot;, which generates all axis values simultaneously in a form useful for &quot;range&quot;, &quot;interpND&quot;, &quot;indexND&quot;, etc.</p>

<pre>  pdl&gt; print xvals zeroes(5,2)
  [
   [0 1 2 3 4]
   [0 1 2 3 4]
  ]
  pdl&gt; print yvals zeroes(5,2)
  [
   [0 0 0 0 0]
   [1 1 1 1 1]
  ]
  pdl&gt; print zvals zeroes(3,2,2)
  [
   [
    [0 0 0]
    [0 0 0]
   ]
   [
    [1 1 1]
    [1 1 1]
   ]
  ]
</pre> <h3>axislinvals, xlinvals, ylinvals, zlinvals</h3>
<p>Axis values linearly spaced between endpoints (see &quot;xvals&quot;).</p>

<pre> $w = zeroes(100,100);
 $x = $w-&gt;xlinvals(0.5,1.5);  # can give ndarrays as start and endpoints
 $y = $w-&gt;ylinvals(-2,-1);
 $z = f($x,$y); # calculate Z for X from 0.5 to 1.5, Y from -2 to -1
 # alternatively (new in PDL 2.101):
 $x = xlinvals(0.5,1.5,100);  # can give ndarrays as start and endpoints
 $y = xlinvals(-2,-1,100); # x = along 0-th dim
 $z = f(meshgrid($x,$y));  # should go faster as meshgrid makes better locality
 $pdl = xlinvals(float,0.5,1.5,100);        # can specify type
 $x = $w-&gt;axislinvals(0,0.5,1.5);           # same as xlinvals
 $x = axislinvals(0,0.5,1.5,100,100);       # same as xlinvals
 $x = axislinvals(float,0,0.5,1.5,100,100); # same as xlinvals
 $x = axislinvals(0,float,0.5,1.5,100,100); # same as xlinvals
</pre>
<p>&quot;xlinvals&quot;, &quot;ylinvals&quot; and &quot;zlinvals&quot; return an ndarray with the same shape as their first argument if an ndarray, and linearly scaled values between the two other arguments along the given axis. Works with dim-length of one as of 2.093, giving the starting point. As of 2.101, instead of giving an ndarray you can give an optional type at the start, and dimensions after the two mandatory arguments.</p> <h3>axislogvals, xlogvals, ylogvals, zlogvals</h3>
<p>Axis values logarithmically spaced between endpoints (see &quot;xvals&quot;).</p>

<pre> $w = zeroes(100,100);
 $x = $w-&gt;xlogvals(1e-6,1e-3);
 $y = $w-&gt;ylogvals(1e-4,1e3);
 $z = f($x,$y); # calculate Z for X from 1e-6 to 1e-3, Y from 1e-4 to 1e3
 # alternatively (new in PDL 2.101):
 $x = xlogvals(1e-6,1e-3,100);
 $y = xlogvals(1e-4,1e3,100); # x = along 0-th dim
 $z = f(meshgrid($x,$y));  # should go faster as meshgrid makes better locality
 $pdl = xlogvals(float,1e-6,1e-3,100); # can specify type
 $x = $w-&gt;axislogvals(0,0.5,1.5);           # same as xlogvals
 $x = axislogvals(0,0.5,1.5,100,100);       # same as xlogvals
 $x = axislogvals(float,0,0.5,1.5,100,100); # same as xlogvals
 $x = axislogvals(0,float,0.5,1.5,100,100); # same as xlogvals
</pre>
<p>&quot;xlogvals&quot;, &quot;ylogvals&quot; and &quot;zlogvals&quot; return an ndarray with the same shape as their first argument and logarithmically scaled values between the two other arguments along the given axis. Works with dim-length of one as of 2.093, giving the starting point. As of 2.101, instead of giving an ndarray you can give an optional type at the start, and dimensions after the two mandatory arguments.</p> <h3>ndcoords, allaxisvals, allaxislinvals, allaxislogvals</h3>
<p>Enumerate pixel coordinates for an N-D ndarray</p>
<p>&quot;ndcoords&quot; and &quot;allaxisvals&quot; return an enumerated list of coordinates suitable for use in indexND, range, or interpND: you feed in a dimension list and get out an ndarray whose 0th dimension runs over dimension index and whose 1st through Nth dimensions are the dimensions given in the input. If you feed in an ndarray instead of a perl list, then its dimension list is used, as in &quot;xvals&quot; etc.</p>
<p>Unlike &quot;xvals&quot; etc., if you supply an ndarray input, you get out an ndarray of the default ndarray type: double. This causes less surprises than the previous default of keeping the data type of the input ndarray since that rarely made sense in most usages.</p>
<p>&quot;allaxislinvals&quot; and &quot;allaxislogvals&quot; enumerate a list of linear- or logarithm-spaced values respectively, like their non-&quot;all&quot; counterparts. The start- and endpoints can be 1-dimensional ndarrays, with one value each per desired dimension.</p>

<pre>  $indices = ndcoords($pdl);                   # double
  $indices = ndcoords(@dimlist);               # double
  $indices = ndcoords($type,$pdl);             # $type
  $indices = $pdl-&gt;ndcoords($type);            # $type
  $indices = ndcoords($type,@dimlist);         # $type
  $indices = allaxisvals($pdl);
  $indices = allaxisvals(@dimlist);
  $indices = allaxisvals($type,$pdl);
  $indices = allaxisvals($type,@dimlist);
  $linvals = allaxislinvals($pdl,$start,$end); # start and end can be ndarrays
  $linvals = allaxislinvals($type,$pdl,$start,$end);     # also here
  $linvals = allaxislinvals($type,$start,$end,@dimlist); # also here
  $linvals = allaxislinvals($start,$end,@dimlist);       # not here
  $linvals = allaxislogvals($pdl,$start,$end);
  $linvals = allaxislogvals($type,$pdl,$start,$end);
  $linvals = allaxislogvals($start,$end,@dimlist);
  $linvals = allaxislogvals($type,$start,$end,@dimlist);
</pre>

<pre>  pdl&gt; print ndcoords(2,3)
  [
   [
    [0 0]
    [1 0]
   ]
   [
    [0 1]
    [1 1]
   ]
   [
    [0 2]
    [1 2]
   ]
  ]
  pdl&gt; $w = zeroes(byte,2,3);        # $w is a 2x3 byte ndarray
  pdl&gt; $y = ndcoords($w);            # $y is double to avoid problems
  pdl&gt; $c = ndcoords(long,$w-&gt;dims); # $c is a long ndarray, same dims as $y
  pdl&gt; $d = ndcoords(long,$w);       # $d overrides the default double
  pdl&gt; help $y;
  This variable is Double D [2,2,3]        P            0.09KB
  pdl&gt; help $c;
  This variable is   Long D [2,2,3]        P            0.05KB
</pre> <h3>hist, whist</h3>
<p>Create histogram, or weighted histogram, of an ndarray</p>

<pre> $hist = hist($data);
 ($xvals,$hist) = hist($data);
 # or:
 $hist = hist($data,$min,$max,$step);
 ($xvals,$hist) = hist($data,[$min,$max,$step]);
 # weighted:
 $whist = whist($data, $wt, [$min,$max,$step]);
 ($xvals,$whist) = whist($data, $wt, [$min,$max,$step]);
</pre>
<p>If requested, $xvals gives the computed bin centres as type double values. $data and $wt should have the same dimensionality and extents.</p>
<p>A nice idiom (with PDL::Graphics::Simple) is</p>

<pre> bins hist($data), {yrange=&gt;[0,$data-&gt;dim(0)]};        # Plot histogram
 bin whist $data, $wt;                                 # weighted histogram
 bins whist($data, $wt), {yrange=&gt;[0,$data-&gt;dim(0)]};  # weighted histogram
</pre>

<pre> pdl&gt; p $y
 [13 10 13 10 9 13 9 12 11 10 10 13 7 6 8 10 11 7 12 9 11 11 12 6 12 7]
 pdl&gt; $h = hist $y,0,20,1; # hist with step 1, min 0 and 20 bins
 pdl&gt; p $h
 [0 0 0 0 0 0 2 3 1 3 5 4 4 4 0 0 0 0 0 0]
 # or, weighted:
 pdl&gt; $wt = grandom($y-&gt;nelem)
 pdl&gt; $h = whist $y, $wt, 0, 20, 1 # hist with step 1, min 0 and 20 bins
 pdl&gt; p $h
 [0 0 0 0 0 0 -0.49552342  1.7987439 0.39450696  4.0073722 -2.6255299 -2.5084501  2.6458365  4.1671676 0 0 0 0 0 0]
</pre> <h3>sequence</h3>
<p>Create array filled with a sequence of values</p>

<pre> $w = sequence($y); $w = sequence [OPTIONAL TYPE], @dims;
</pre>
<p>etc. see zeroes.</p>

<pre> pdl&gt; p sequence(10)
 [0 1 2 3 4 5 6 7 8 9]
 pdl&gt; p sequence(3,4)
 [
  [ 0  1  2]
  [ 3  4  5]
  [ 6  7  8]
  [ 9 10 11]
 ]
</pre> <h3>rvals</h3>
<p>Fills an ndarray with radial distance values from some centre.</p>

<pre> $r = rvals $ndarray,{OPTIONS};
 $r = rvals [OPTIONAL TYPE],$nx,$ny,...{OPTIONS};
</pre>

<pre> Options:
 Centre =&gt; [$x,$y,$z...] # Specify centre
 Center =&gt; [$x,$y.$z...] # synonym.
 Center =&gt; $c            # as 1d array
 Squared =&gt; 1 # return distance squared (i.e., don't take the square root)
</pre>

<pre> pdl&gt; print rvals long,7,7,{Centre=&gt;[2,2]}
 [
  [2 2 2 2 2 3 4]
  [2 1 1 1 2 3 4]
  [2 1 0 1 2 3 4]
  [2 1 1 1 2 3 4]
  [2 2 2 2 2 3 4]
  [3 3 3 3 3 4 5]
  [4 4 4 4 4 5 5]
 ]
</pre>
<p>If &quot;Center&quot; is not specified, the midpoint for a given dimension of size &quot;N&quot; is given by  int(N/2) so that the midpoint always falls on an exact pixel point in the data. For dimensions of even size, that means the midpoint is shifted by 1/2 pixel from the true center of that dimension.</p>
<p>If &quot;Center&quot; has less components than the number of dimensions of the array, its remaining components are computed as above. If it has more, a warning is issued.</p>
<p>Also note that the calculation for &quot;rvals&quot; for integer values does not promote the datatype so you will have wraparound when the value calculated for &quot; r**2 &quot; is greater than the datatype can hold. If you need exact values, be sure to use large integer or floating point datatypes.</p>
<p>For a more general metric, one can define, e.g.,</p>

<pre> sub distance {
   my ($w,$centre,$f) = @_;
   my ($r) = $w-&gt;allaxisvals-$centre;
   $f-&gt;($r);
 }
 sub l1 { sumover(abs($_[0])); }
 sub euclid { use PDL::Math 'pow'; pow(sumover(pow($_[0],2)),0.5); }
 sub linfty { maximum(abs($_[0])); }
</pre>
<p>so now</p>

<pre> distance($w, $centre, \&amp;euclid);
</pre>
<p>will emulate rvals, while &quot;\&amp;l1&quot; and &quot;\&amp;linfty&quot; will generate other well-known norms.</p> <h3>sec</h3>
<p>Take a subsection of an ndarray with given coordinates.</p>

<pre>  $new  = sec($input,  $x1, $x2, $y1, $y2, $z1, $z2, ... ) # Take subsection
</pre> <h3>ins</h3>
<p>Insert one ndarray into another at given coordinates.</p>

<pre>  $newimage = ins($bigimage,$smallimage,$x,$y,$z...) # Insert at x,y,z
</pre> <h3>transpose</h3>
<p>transpose rows and columns.</p>

<pre> $y = transpose($w);
</pre>

<pre> pdl&gt; $w = sequence(3,2)
 pdl&gt; p $w
 [
  [0 1 2]
  [3 4 5]
 ]
 pdl&gt; p transpose( $w )
 [
  [0 3]
  [1 4]
  [2 5]
 ]
</pre> <h3>t</h3>
<pre> $pdl = $pdl-&gt;t(SCALAR(conj))
 conj : Conjugate Transpose = 1 | Transpose = 0, default = 0;
</pre>
<p>Convenient function for transposing real or complex 2D array(s). For complex data, if conj is true returns conjugate transposed array(s). Supports broadcasting. Not exported.</p>
<p>Originally by Grégory Vanuxem.</p>
