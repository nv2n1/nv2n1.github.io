---
title: "Geo::GDAL::FFI(3)"
name: "geo-gdal-ffi"
section: "3"
letter: "g"
url: "/docs/linux/man/3-geo-gdal-ffi/"
description: "Geo::GDAL::FFI – A foreign function interface to GDAL"
---

<p>Geo::GDAL::FFI – A foreign function interface to GDAL</p> <h2>SYNOPSIS</h2>
<p>This is an example of creating a vector dataset.</p><pre><code> use Geo::GDAL::FFI qw/GetDriver/;
 my $sr = Geo::GDAL::FFI::SpatialReference-&gt;new(EPSG =&gt; 3067);
 my $layer = GetDriver('ESRI Shapefile')
     -&gt;Create('test.shp')
     -&gt;CreateLayer({
         Name =&gt; 'test',
         SpatialReference =&gt; $sr,
         GeometryType =&gt; 'Point',
         Fields =&gt; [
         {
             Name =&gt; 'name',
             Type =&gt; 'String'
         }
         ]
     });
 my $f = Geo::GDAL::FFI::Feature-&gt;new($layer-&gt;GetDefn);
 $f-&gt;SetField(name =&gt; 'a');
 my $g = Geo::GDAL::FFI::Geometry-&gt;new('Point');
 $g-&gt;SetPoint(1, 2);
 $f-&gt;SetGeomField($g);
 $layer-&gt;CreateFeature($f);</code></pre><p>This is an example of reading a vector dataset.</p><pre><code> use Geo::GDAL::FFI qw/Open/;
 my $layer = Open('test.shp')-&gt;GetLayer;
 $layer-&gt;ResetReading;
 while (my $feature = $layer-&gt;GetNextFeature) {
     my $value = $feature-&gt;GetField('name');
     my $geom = $feature-&gt;GetGeomField;
     say $value, ' ', $geom-&gt;AsText;
 }</code></pre><p>This is an example of creating a raster dataset.</p><pre><code> use Geo::GDAL::FFI qw/GetDriver/;
 my $tiff = GetDriver('GTiff')-&gt;Create('test.tiff', 3, 2);
 my $ogc_wkt = 
        'GEOGCS["WGS 84",DATUM["WGS_1984",SPHEROID["WGS84",6378137,298.257223563,'.
        'AUTHORITY["EPSG","7030"]],AUTHORITY["EPSG","6326"]],PRIMEM["Greenwich",0,'.
        'AUTHORITY["EPSG","8901"]],UNIT["degree",0.01745329251994328,'.
        'AUTHORITY["EPSG","9122"]],AUTHORITY["EPSG","4326"]]';
 $tiff-&gt;SetProjectionString($ogc_wkt);
 my $transform = [10,2,0,20,0,3];
 $tiff-&gt;SetGeoTransform($transform);
 my $data = [[0,1,2],[3,4,5]];
 $tiff-&gt;GetBand-&gt;Write($data);</code></pre><p>This is an example of reading a raster dataset. Note that using PDL and MCE::Shared can greatly reduce the time needed to process large raster datasets.</p><pre><code> use Geo::GDAL::FFI qw/Open/;
 my $band = Open($ARGV[0])-&gt;GetBand;
 my ($w_band, $h_band) = $band-&gt;GetSize;
 my ($w_block, $h_block) = $band-&gt;GetBlockSize;
 my $nodata = $band-&gt;GetNoDataValue;
 my ($xoff, $yoff) = (0,0);
 my ($min, $max);
 while (1) {
     if ($xoff &gt;= $w_band) {
         $xoff = 0;
         $yoff += $h_block;
         last if $yoff &gt;= $h_band;
     }
     my $w_real = $w_band - $xoff;
     $w_real = $w_block if $w_real &gt; $w_block;
     my $h_real = $h_band - $yoff;
     $h_real = $h_block if $h_real &gt; $h_block;
     my $data = $band-&gt;Read($xoff, $yoff, $w_real, $h_real);
     for my $y (0..$#$data) {
         my $row = $data-&gt;[$y];
         for my $x (0..$#$row) {
             my $value = $row-&gt;[$x];
             next if defined $nodata &amp;&amp; $value == $nodata;
             $min = $value if !defined $min || $value &lt; $min;
             $max = $value if !defined $max || $value &gt; $max;
         }
     }
     
     $xoff += $w_block;
 }
 say "min = $min, max = $max";</code></pre><h2>DESCRIPTION</h2>
<p>This is a foreign function interface to the GDAL geospatial data access library.</p> <h2>IMPORTABLE FUNCTIONS</h2>
<p>The most important importable functions are GetDriver and Open, which return a driver and a dataset objects respectively. GetDrivers returns all available drivers as objects.</p>
<p>Other importable functions include error handling configuration (SetErrorHandling and UnsetErrorHandling), functions that return lists of strings that are used in methods (Capabilities, OpenFlags, DataTypes, ResamplingMethods, FieldTypes, FieldSubtypes, Justifications, ColorInterpretations, GeometryTypes, GeometryFormats, GridAlgorithms), also functions GetVersionInfo, HaveGEOS, SetConfigOption, GetConfigOption, FindFile, PushFinderLocation, PopFinderLocation, and FinderClean can be imported.</p>
<p>:all imports all above functions.</p> <h3>GetVersionInfo</h3>
<pre> my $info = GetVersionInfo($request);
</pre>
<p>Returns the version information from the underlying GDAL library. $request is optional and by default 'VERSION_NUM'.</p> <h3>GetDriver</h3>
<pre> my $driver = GetDriver($name);
</pre>
<p>Returns the specific driver object.</p> <h3>GetDrivers</h3>
<p>Returns a list of all available driver objects.</p> <h3>Open</h3>
<pre> my $dataset = Open($name, {Flags =&gt; [qw/READONLY/], ...});
</pre>
<p>Open a dataset. $name is the name of the dataset. Named arguments are the following.</p>
<dl> 
<dt>&quot;Flags&quot;</dt> 
<dd>Optional, default is a reference to an empty array. Note that some drivers can open both raster and vector datasets.</dd> 
<dt>&quot;AllowedDrivers&quot;</dt> 
<dd>Optional, default is all drivers. Use a reference to an array of driver names to limit which drivers to test.</dd> 
<dt>&quot;SiblingFiles&quot;</dt> 
<dd>Optional, default is to probe the file system. You may use a reference to an array of auxiliary file names.</dd> 
<dt>&quot;Options&quot;</dt> 
<dd>Optional, a reference to an array of driver specific open options. Consult the main GDAL documentation for open options.</dd>
</dl> <h3>Capabilities</h3>
<p>Returns the list of capabilities (strings) a GDAL major object (Driver, Dataset, Band, or Layer in Geo::GDAL::FFI) can have.</p> <h3>OpenFlags</h3>
<p>Returns the list of opening flags to be used in the Open method.</p> <h3>DataTypes</h3>
<p>Returns the list of raster cell data types to be used in e.g. the CreateDataset method of the Driver class.</p> <h3>FieldTypes</h3>
<p>Returns the list of field types.</p> <h3>FieldSubtypes</h3>
<p>Returns the list of field subtypes.</p> <h3>Justifications</h3>
<p>Returns the list of field justifications.</p> <h3>ColorInterpretations</h3>
<p>Returns the list of color interpretations.</p> <h3>GeometryTypes</h3>
<p>Returns the list of geometry types.</p> <h3>SetErrorHandling</h3>
<p>Set a Perl function to catch errors reported within GDAL with CPLError. The errors are collected into @Geo::GDAL::FFI::errors and confessed if a method fails. This is the default.</p> <h3>UnsetErrorHandling</h3>
<p>Unset the Perl function to catch GDAL errors. If no other error handler is set, GDAL prints the errors into stderr.</p> <h2>NOTES ABOUT THREAD-SAFETY</h2>
<p>This module is thread-safe provided the error handling is taken care of. To ensure thread-safety GDAL error handling is automatically disabled before creating a new thread and re-enabled after that in the just created thread. The main thread needs to re-enable it via &quot;SetErrorHandling&quot;, after all thread creations and before eventually using any GDAL function. This must be done explicitly in the main thread because there is no way to do that automatically as for other threads.</p> <h2>METHODS</h2> <h3>get_instance</h3>
<pre> my $gdal = Geo::GDAL::FFI-&gt;get_instance;
</pre>
<p>Obtain the Geo::GDAL::FFI singleton object. The object is usually not needed.</p> <h2>LICENSE</h2>
<p>This software is released under the Artistic License. See perlartistic.</p> <h2>AUTHOR</h2>
<p>Ari Jolma - Ari.Jolma at gmail.com</p> <h2>SEE ALSO</h2>
<p>Geo::GDAL::FFI::Object</p>
<p>Geo::GDAL::FFI::Driver</p>
<p>Geo::GDAL::FFI::SpatialReference</p>
<p>Geo::GDAL::FFI::Dataset</p>
<p>Geo::GDAL::FFI::Band</p>
<p>Geo::GDAL::FFI::FeatureDefn</p>
<p>Geo::GDAL::FFI::FieldDefn</p>
<p>Geo::GDAL::FFI::GeomFieldDefn</p>
<p>Geo::GDAL::FFI::Layer</p>
<p>Geo::GDAL::FFI::Feature</p>
<p>Geo::GDAL::FFI::Geometry</p>
<p>Geo::GDAL::FFI::VSI</p>
<p>Geo::GDAL::FFI::VSI::File</p>
<p>Alien::gdal, FFI::Platypus, &lt;http://www.gdal.org&gt;</p>
