---
title: "Geo::GDAL::FFI::Feature(3)"
name: "geo-gdal-ffi-feature"
section: "3"
letter: "g"
url: "/docs/linux/man/3-geo-gdal-ffi-feature/"
description: "Geo::GDAL::FFI::Feature – A GDAL vector feature"
---

<p>Geo::GDAL::FFI::Feature – A GDAL vector feature</p>   <h2>METHODS</h2> <h3>new</h3>
<pre> my $feature = Geo::GDAL::FFI::Feature-&gt;new($defn);
</pre>
<p>Create a new Feature object. The argument is a FeatureDefn object, which you can get from a Layer object (Defn method), another Feature object (Defn method), or by explicitly creating a new FeatureDefn object.</p> <h3>GetDefn</h3>
<p>Returns the FeatureDefn object for this Feature.</p> <h3>GetFID</h3> <h3>SetFID</h3> <h3>Clone</h3> <h3>Equals</h3>
<pre> my $equals = $feature1-&gt;Equals($feature2);
</pre> <h3>SetField</h3>
<pre> $feature-&gt;SetField($fname, ...);
</pre>
<p>Set the value of field $fname. If no arguments after the name is given, the field is unset. If the arguments after the name is undefined, sets the field to NULL. Otherwise sets the field according to the field type.</p> <h3>GetField</h3>
<pre> my $value = $feature-&gt;GetField($fname);
</pre> <h3>SetGeomField</h3>
<pre> $feature-&gt;SetField($fname, $geom);
</pre>
<p>$fname is optional and by default the first geometry field.</p> <h3>GetGeomField</h3>
<pre> my $geom = $feature-&gt;GetGeomField($fname);
</pre>
<p>$fname is optional and by default the first geometry field.</p> <h2>LICENSE</h2>
<p>This software is released under the Artistic License. See perlartistic.</p> <h2>AUTHOR</h2>
<p>Ari Jolma - Ari.Jolma at gmail.com</p> <h2>SEE ALSO</h2>
<p>Geo::GDAL::FFI</p>
<p>Alien::gdal, FFI::Platypus, &lt;http://www.gdal.org&gt;</p>
