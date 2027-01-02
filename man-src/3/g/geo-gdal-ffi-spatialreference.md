---
title: "Geo::GDAL::FFI::SpatialReference(3)"
name: "geo-gdal-ffi-spatialreference"
section: "3"
letter: "g"
url: "/docs/linux/man/3-geo-gdal-ffi-spatialreference/"
description: "Geo::GDAL::FFI::SpatialReference – A spatial reference system in GDAL"
---

<p>Geo::GDAL::FFI::SpatialReference – A spatial reference system in GDAL</p>   <h2>METHODS</h2> <h3>new</h3>
<p>Create a new SpatialReference object.</p>

<pre> my $sr = Geo::GDAL::FFI::SpatialReference-&gt;new('WKT here...');
</pre>
<p>If only one argument is given, it is taken as the well known text (WKT) associated with the spatial reference system (SRS).</p>

<pre> my $sr = Geo::GDAL::FFI::SpatialReference-&gt;new(EPSG =&gt; 3067);
</pre>
<p>If there are more than one argument, the first argument is taken as a format and the rest of the arguments are taken as arguments to the format. The list of formats known to GDAL (at the time of this writing) is EPSG, EPSGA, Wkt, Proj4, ESRI, PCI, USGS, XML, Dict, Panorama, Ozi, MICoordSys, ERM, Url.</p> <h3>Export</h3>
<pre> $sr-&gt;Export($format, @args);
</pre>
<p>Export a SpatialReference object to a format. The list of formats known to GDAL (at the time of this writing) is Wkt, PrettyWkt, Proj4, PCI, USGS, XML, Panorama, MICoordSys, ERM.</p> <h3>Set</h3>
<pre> $sr-&gt;Set($proj, @args);
</pre>
<p>Set projection parameters in a SpatialReference object. The list of projection parameters known to GDAL (at the time of this writing) is Axes, ACEA, AE, Bonne, CEA, CS, EC, Eckert, EckertIV, EckertVI, Equirectangular, Equirectangular2, GS, GH, IGH, GEOS, GaussSchreiberTMercator, Gnomonic, HOM, HOMAC, HOM2PNO, IWMPolyconic, Krovak, LAEA, LCC, LCC1SP, LCCB, MC, Mercator, Mercator2SP, Mollweide, NZMG, OS, Orthographic, Polyconic, PS, Robinson, Sinusoidal, Stereographic, SOC, TM, TMVariant, TMG, TMSO, TPED, VDG, Wagner, QSC, SCH.</p> <h2>LICENSE</h2>
<p>This software is released under the Artistic License. See perlartistic.</p> <h2>AUTHOR</h2>
<p>Ari Jolma - Ari.Jolma at gmail.com</p> <h2>SEE ALSO</h2>
<p>Geo::GDAL::FFI</p>
<p>Alien::gdal, FFI::Platypus, &lt;http://www.gdal.org&gt;</p>
