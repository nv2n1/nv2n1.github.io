---
title: "Geo::GDAL::FFI::GeomFieldDefn(3)"
name: "geo-gdal-ffi-geomfielddefn"
section: "3"
letter: "g"
url: "/docs/linux/man/3-geo-gdal-ffi-geomfielddefn/"
description: "Geo::GDAL::FFI::GeomFieldDefn – A spatial field in a GDAL feature schema"
---

<p>Geo::GDAL::FFI::GeomFieldDefn – A spatial field in a GDAL feature schema</p>  <h2>DESCRIPTION</h2>
<p>There should not usually be any reason to directly access this method except for the ignore methods. This object is created/read from/to the Perl data structure in the CreateLayer method of a dataset, or in the constructor or schema method of FeatureDefn.</p>
<p>The schema of a GeomFieldDefn is (Name, Type, SpatialReference, NotNullable).</p> <h2>METHODS</h2> <h3>SetIgnored</h3>
<pre> $defn-&gt;SetIgnored($arg);
</pre>
<p>Ignore this field when reading features from a layer. To not ignore this field call this method with defined but false (0) argument.</p> <h3>IsIgnored</h3>
<p>Is this field ignored when reading features from a layer.</p> <h2>LICENSE</h2>
<p>This software is released under the Artistic License. See perlartistic.</p> <h2>AUTHOR</h2>
<p>Ari Jolma - Ari.Jolma at gmail.com</p> <h2>SEE ALSO</h2>
<p>Geo::GDAL::FFI</p>
<p>Alien::gdal, FFI::Platypus, &lt;http://www.gdal.org&gt;</p>
