---
title: "Geo::GDAL::FFI::Layer(3)"
name: "geo-gdal-ffi-layer"
section: "3"
letter: "g"
url: "/docs/linux/man/3-geo-gdal-ffi-layer/"
description: "Geo::GDAL::FFI::Layer – A collection of vector features in GDAL"
---

<p>Geo::GDAL::FFI::Layer – A collection of vector features in GDAL</p>  <h2>DESCRIPTION</h2>
<p>A set of (vector) features having a same schema (the same Defn object). Obtain a layer object by the CreateLayer or GetLayer method of a vector dataset object.</p>
<p>Note that the system stores a reference to the parent dataset for each layer object to ensure layer objects remain viable. If you are relying on a dataset object's destruction to flush its dataset cache and then close it then you need to ensure all associated child layers are also destroyed. Failure to do so could lead to corrupt data when reading in newly written files.</p> <h2>METHODS</h2> <h3>GetDefn</h3>
<pre> my $defn = $layer-&gt;GetDefn;
</pre>
<p>Returns the FeatureDefn object for this layer.</p> <h3>ResetReading</h3>
<pre> $layer-&gt;ResetReading;
</pre> <h3>GetNextFeature</h3>
<pre> my $feature = $layer-&gt;GetNextFeature;
</pre> <h3>GetFeature</h3>
<pre> my $feature = $layer-&gt;GetFeature($fid);
</pre> <h3>SetFeature</h3>
<pre> $layer-&gt;SetFeature($feature);
</pre> <h3>CreateFeature</h3>
<pre> $layer-&gt;CreateFeature($feature);
</pre> <h3>DeleteFeature</h3>
<pre> $layer-&gt;DeleteFeature($fid);
</pre> <h3>GetFeatureCount</h3>
<pre> my $count = $layer-&gt;GetFeatureCount();
</pre> <h3>GetExtent $layer-&gt;<b>GetExtent()</b>; $layer-&gt;<b>GetExtent</b>(1);</h3>
<p>Returns an array ref with [minx, miny, maxx, maxy]. Argument is a boolean to force calculation even if it is expensive.</p> <h3>Intersection, Union, SymDifference, Identity, Update, Clip, Erase</h3>
<pre> $result = $layer-&gt;&lt;Method&gt;($method, $args);
</pre>
<p>Runs the &lt;method&gt; algorithm between layer and method layer. Named arguments are the following.</p>
<dl> 
<dt>&quot;Result&quot;</dt> 
<dd>Optional, allows the user to define the result layer.</dd> 
<dt>&quot;Options&quot;</dt> 
<dd>Optional, allows the user to define the options (see GDAL docs).</dd> 
<dt>&quot;Progress&quot;</dt> 
<dd>Optional, the progress indicator callback.</dd> 
<dt>&quot;ProgressData&quot;</dt> 
<dd>Optional, data for the progress callback.</dd>
</dl> <h2>LICENSE</h2>
<p>This software is released under the Artistic License. See perlartistic.</p> <h2>AUTHOR</h2>
<p>Ari Jolma - Ari.Jolma at gmail.com</p> <h2>SEE ALSO</h2>
<p>Geo::GDAL::FFI</p>
<p>Alien::gdal, FFI::Platypus, &lt;http://www.gdal.org&gt;</p>
