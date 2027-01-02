---
title: "Geo::GDAL::FFI::Driver(3)"
name: "geo-gdal-ffi-driver"
section: "3"
letter: "g"
url: "/docs/linux/man/3-geo-gdal-ffi-driver/"
description: "Geo::GDAL::FFI::Driver – A GDAL data access driver"
---

<p>Geo::GDAL::FFI::Driver – A GDAL data access driver</p>  <h2>DESCRIPTION</h2>
<p>A format driver. Use the Driver method of a Geo::GDAL::FFI object to obtain one.</p> <h2>METHODS</h2> <h3>GetName</h3>
<pre> my $name = $driver-&gt;GetName;
</pre>
<p>Returns the name of the driver.</p> <h3>Create</h3>
<pre> my $name = $driver-&gt;Create($name, {Width =&gt; 100, ...});
</pre>
<p>Create a dataset. $name is the name for the dataset to create. Named arguments are the following.</p>
<dl> 
<dt>&quot;Width&quot;</dt> 
<dd>Optional, but required to create a raster dataset.</dd> 
<dt>&quot;Height&quot;</dt> 
<dd>Optional, default is the same as width.</dd> 
<dt>&quot;Bands&quot;</dt> 
<dd>Optional, the number of raster bands in the dataset, default is one.</dd> 
<dt>&quot;DataType&quot;</dt> 
<dd>Optional, the data type (a string) for the raster cells, default is 'Byte'.</dd> 
<dt>&quot;Source&quot;</dt> 
<dd>Optional, the dataset to copy.</dd> 
<dt>&quot;Progress&quot;</dt> 
<dd>Optional, used only in dataset copy, a reference to a subroutine. The subroutine is called with three arguments &quot;($fraction, $msg, $data)&quot;, where $fraction is a number, $msg is a string, and $data is a pointer that is given as the progress data argument.</dd> 
<dt>&quot;ProgressData&quot;</dt> 
<dd>Optional, used only in dataset copy, a reference.</dd> 
<dt>&quot;Strict&quot;</dt> 
<dd>Optional, used only in dataset copy, default is false (0).</dd> 
<dt>&quot;Options&quot;</dt> 
<dd>Optional, driver specific creation options, default is reference to an empty hash.</dd>
</dl>

<pre> my $name = $driver-&gt;Create($name, $width);
</pre>
<p>A simple syntax for calling Create to create a raster dataset.</p> <h2>LICENSE</h2>
<p>This software is released under the Artistic License. See perlartistic.</p> <h2>AUTHOR</h2>
<p>Ari Jolma - Ari.Jolma at gmail.com</p> <h2>SEE ALSO</h2>
<p>Geo::GDAL::FFI</p>
<p>Alien::gdal, FFI::Platypus, &lt;http://www.gdal.org&gt;</p>
