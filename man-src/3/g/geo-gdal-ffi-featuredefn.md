---
title: "Geo::GDAL::FFI::FeatureDefn(3)"
name: "geo-gdal-ffi-featuredefn"
section: "3"
letter: "g"
url: "/docs/linux/man/3-geo-gdal-ffi-featuredefn/"
description: "Geo::GDAL::FFI::FeatureDefn – A GDAL feature schema"
---

<p>Geo::GDAL::FFI::FeatureDefn – A GDAL feature schema</p>   <h2>METHODS</h2> <h3>new</h3>
<pre> $defn = Geo::GDAL::FFI::FeatureDefn-&gt;new({Fields =&gt; [...], GeometryType =&gt; 'Point'});
</pre>
<p>Create a new FeatureDefn object.</p>
<p>The named arguments (optional) are the following.</p>
<dl> 
<dt>&quot;Name&quot;</dt> 
<dd>Optional; the name for this feature class; default is the empty string.</dd> 
<dt>&quot;Fields&quot;</dt> 
<dd>Optional, a reference to an array of FieldDefn objects or schemas.</dd> 
<dt>&quot;GeometryFields&quot;</dt> 
<dd>Optional, a reference to an array of GeomFieldDefn objects or schemas.</dd> 
<dt>&quot;GeometryType&quot;</dt> 
<dd>Optional, the type for the first geometry field; default is Unknown. Note that this argument is ignored if GeometryFields is given.</dd> 
<dt>&quot;StyleIgnored&quot;</dt> 

</dl> <h3>GetSchema</h3>
<p>Returns the definition as a perl data structure.</p> <h3>GetFieldDefn</h3>
<pre> my $field_defn = $defn-&gt;GetFieldDefn($name);
</pre>
<p>Get the specified non spatial field object. If the argument is explicitly an integer and not a string, it is taken as the field index.</p> <h3>GetFieldDefns</h3>
<pre> my @field_defns = $defn-&gt;GetFieldDefns;
</pre> <h3>GetGeomFieldDefn</h3>
<pre> my $geom_field_defn = $defn-&gt;GetGeomFieldDefn($name);
</pre>
<p>Get the specified spatial field object. If the argument is explicitly an integer and not a string, it is taken as the field index.</p> <h3>GetGeomFieldDefns</h3>
<pre> my @geom_field_defns = $defn-&gt;GetGeomFieldDefns;
</pre> <h3>SetGeometryIgnored</h3>
<pre> $defn-&gt;SetGeometryIgnored($arg);
</pre>
<p>Ignore the first geometry field when reading features from a layer. To not ignore the first geometry field call this method with defined but false (0) argument.</p> <h3>IsGeometryIgnored</h3>
<pre> my $is = $defn-&gt;IsGeometryIgnored;
</pre>
<p>Is the first geometry field ignored when reading features from a layer.</p> <h2>LICENSE</h2>
<p>This software is released under the Artistic License. See perlartistic.</p> <h2>AUTHOR</h2>
<p>Ari Jolma - Ari.Jolma at gmail.com</p> <h2>SEE ALSO</h2>
<p>Geo::GDAL::FFI</p>
<p>Alien::gdal, FFI::Platypus, &lt;http://www.gdal.org&gt;</p>
