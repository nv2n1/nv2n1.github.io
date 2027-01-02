---
title: "Geo::GDAL::FFI::Dataset(3)"
name: "geo-gdal-ffi-dataset"
section: "3"
letter: "g"
url: "/docs/linux/man/3-geo-gdal-ffi-dataset/"
description: "Geo::GDAL::FFI::Dataset – A GDAL dataset"
---

<p>Geo::GDAL::FFI::Dataset – A GDAL dataset</p>  <h2>DESCRIPTION</h2>
<p>A collection of raster bands or vector layers. Obtain a dataset object by opening it with the Open method of Geo::GDAL::FFI object or by creating it with the Create method of a Driver object.</p> <h2>METHODS</h2> <h3>GetDriver</h3>
<pre> my $driver = $dataset-&gt;GetDriver;
</pre> <h3>GetWidth</h3>
<pre> my $w = $dataset-&gt;GetWidth;
</pre> <h3>GetHeight</h3>
<pre> my $h = $dataset-&gt;GetHeight;
</pre> <h3>GetSize</h3>
<pre> my @size = $dataset-&gt;GetSize;
</pre>
<p>Returns the size (width, height) of the bands of this raster dataset.</p> <h3>GetBand</h3>
<pre> my $band = $dataset-&gt;GetBand($i);
</pre>
<p>Get the ith (by default the first) band of a raster dataset.</p> <h3>GetBands</h3>
<pre> my @bands = $dataset-&gt;GetBands;
</pre>
<p>Returns a list of Band objects representing the bands of this raster dataset.</p> <h3>CreateLayer</h3>
<pre> my $layer = $dataset-&gt;CreateLayer({Name =&gt; 'layer', ...});
</pre>
<p>Create a new vector layer into this vector dataset.</p>
<p>Named arguments are the following.</p>
<dl> 
<dt>&quot;Name&quot;</dt> 
<dd>Optional, string, default is ''.</dd> 
<dt>&quot;GeometryType&quot;</dt> 
<dd>Optional, default is 'Unknown', the type of the first geometry field; note: if type is 'None', the layer schema does not initially contain any geometry fields.</dd> 
<dt>&quot;SpatialReference&quot;</dt> 
<dd>Optional, a SpatialReference object, the spatial reference for the first geometry field.</dd> 
<dt>&quot;Options&quot;</dt> 
<dd>Optional, driver specific options in an anonymous hash.</dd> 
<dt>&quot;Fields&quot;</dt> 
<dd>Optional, a reference to an array of Field objects or schemas, the fields to create into the layer.</dd> 
<dt>&quot;GeometryFields&quot;</dt> 
<dd>Optional, a reference to an array of GeometryField objects or schemas, the geometry fields to create into the layer; note that if this argument is defined then the arguments GeometryType and SpatialReference are ignored.</dd>
</dl> <h3>GetLayerCount</h3>
<pre> my $count = $dataset-&gt;GetLayerCount();
</pre> <h3>GetLayer</h3>
<pre> my $layer = $dataset-&gt;GetLayer($name);
</pre>
<p>If $name is strictly an integer, then returns the (name-1)th layer in the dataset, otherwise returns the layer whose name is $name. Without arguments returns the first layer.</p>
<p>If there is any risk of ambiguity, e.g. the fourth layer is called &quot;2&quot;, then &quot;GetLayerByName&quot; or &quot;GetLayerByIndex&quot; can be used.</p> <h3>GetLayerByName</h3>
<pre> my $layer = $dataset-&gt;GetLayerByName($name);
</pre>
<p>Returns the layer whose name is $name. Without arguments returns the first layer.</p> <h3>GetLayerByIndex</h3>
<pre> my $layer = $dataset-&gt;GetLayerByIndex($i);
</pre>
<p>Returns the ith layer in the dataset. Without arguments returns the first layer. Throws an exception on non-numeric input and integerises any non-integer numbers.</p> <h3>GetLayerNames</h3>
<pre> my @array = $dataset-&gt;GetLayerNames();
 my $aref  = $dataset-&gt;GetLayerNames();
</pre>
<p>Returns an array of the layer names, in index order. Returns an array ref in scalar context.</p> <h3>CopyLayer</h3>
<pre> my $copy = $dataset-&gt;CopyLayer($layer, $name, {DST_SRSWKT =&gt; 'WKT of a SRS', ...});
</pre>
<p>Copies the given layer into this dataset using the name $name and returns the new layer. The options hash is mostly driver specific.</p> <h3>ExecuteSQL $dataset-&gt;ExecuteSQL ($sql, $filter, $dialect);</h3>
<pre> #  build a spatial index
 $dataset-&gt;ExecuteSQL (qq{CREATE SPATIAL INDEX ON &quot;$some_layer_name&quot;});
 
 #  filter a data set using the SQLite dialect and a second geometry
 my $filtered = $dataset-&gt;ExecuteSQL (
   qq{SELECT &quot;$fld1&quot;, &quot;$fld2&quot; FROM &quot;$some_layer_name&quot;},
   $some_geometry,
   'SQLite',
 );
</pre> <h3>Info</h3>
<pre> my $info = $dataset-&gt;Info($options);
 my $info = $dataset-&gt;Info(['-json', '-stats']);
</pre>
<p>This is the same as gdalinfo utility. $options is a reference to an array. Valid options are as per the gdalinfo &lt;https://www.gdal.org/gdalinfo.html&gt; utility.</p> <h3>Translate</h3>
<pre> my $target = $source-&gt;Translate($path, $options, $progress, $progress_data);
</pre>
<p>Convert a raster dataset into another raster dataset. This is the same as the gdal_translate &lt;https://www.gdal.org/gdal_translate.html&gt; utility. $name is the name of the target dataset. $options is a reference to an array of switches.</p> <h3>Warp</h3>
<pre> my $result = $dataset-&gt;Warp($args);
</pre>
<p>$args is a hashref, keys may be Destination, Input, Options, Progress, ProgressData.</p>
<p>Valid options are as per the gdalwarp &lt;https://www.gdal.org/gdalwarp.html&gt; utility.</p> <h3>VectorTranslate</h3>
<pre> my $result = $dataset-&gt;VectorTranslate($args);
</pre>
<p>$args is a hashref, keys may be Destination, Input, Options, Progress, ProgressData.</p>
<p>Valid options are as per the ogr2ogr &lt;https://www.gdal.org/ogr2ogr.html&gt; utility.</p> <h3>DEMProcessing</h3>
<pre> my $result = $dataset-&gt;DEMProcessing($path, $args);
</pre>
<p>$args is a hashref, keys may be Processing, ColorFilename, Options, Progress, ProgressData.</p>
<p>See also gdaldem &lt;https://www.gdal.org/gdaldem.html&gt;.</p> <h3>NearBlack</h3>
<pre> my $result = $dataset-&gt;NearBlack($args);
</pre>
<p>$args is a hashref, keys may be Destination, Options, Progress, ProgressData.</p>
<p>Valid options are as per the nearblack &lt;https://www.gdal.org/nearblack.html&gt; utility.</p> <h3>Grid</h3>
<pre> my $result = $dataset-&gt;Grid($path, $options, $progress, $progress_data);
</pre>
<p>Valid options are as per the gdal_grid &lt;https://www.gdal.org/gdal_grid.html&gt; utility.</p> <h3>Rasterize</h3>
<pre> my $result = $dataset-&gt;Rasterize($args);
 my $result = $dataset-&gt;Rasterize({Options =&gt; [-b =&gt; 1, -at]});
</pre>
<p>$args is a hashref, keys may be Destination, Options, Progress, ProgressData.</p>
<p>Valid options are as per the gdal_rasterize &lt;https://www.gdal.org/gdal_rasterize.html&gt; utility.</p> <h3>BuildVRT</h3>
<pre> my $result = $dataset-&gt;BuildVRT($path, $args);
</pre>
<p>$args is a hashref, keys may be Input, Options, Progress, ProgressData.</p> <h2>LICENSE</h2>
<p>This software is released under the Artistic License. See perlartistic.</p> <h2>AUTHOR</h2>
<p>Ari Jolma - Ari.Jolma at gmail.com</p> <h2>SEE ALSO</h2>
<p>Geo::GDAL::FFI</p>
<p>Alien::gdal, FFI::Platypus, &lt;http://www.gdal.org&gt;</p>
