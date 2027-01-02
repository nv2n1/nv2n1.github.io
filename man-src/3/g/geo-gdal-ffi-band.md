---
title: "Geo::GDAL::FFI::Band(3)"
name: "geo-gdal-ffi-band"
section: "3"
letter: "g"
url: "/docs/linux/man/3-geo-gdal-ffi-band/"
description: "Geo::GDAL::FFI::Band – A GDAL raster band"
---

<p>Geo::GDAL::FFI::Band – A GDAL raster band</p>  <h2>DESCRIPTION</h2>
<p>A band (channel) in a raster dataset. Use the Band method of a dataset object to obtain a band object.</p> <h2>METHODS</h2> <h3>GetDataType</h3>
<pre> my $datatype = $band-&gt;GetDataType;
</pre> <h3>GetSize</h3>
<pre> my @size = $band-&gt;GetSize;
</pre> <h3>GetBlockSize</h3>
<pre> my @size = $band-&gt;GetBlockSize;
</pre> <h3>GetNoDataValue</h3>
<pre> my $nodata = $band-&gt;GetNoDataValue;
</pre> <h3>SetNoDataValue</h3>
<pre> $band-&gt;SetNoDataValue($value);
</pre>
<p>Calling the method without arguments deletes the nodata value.</p>

<pre> $band-&gt;SetNoDataValue;
</pre> <h3>Read</h3>
<pre> my $data = $band-&gt;Read($xoff, $yoff, $xsize, $ysize, $bufxsize, $bufysize);
</pre>
<p>All arguments are optional. If no arguments are given, reads the whole raster band into a 2D Perl array. The returned array is an array of references to arrays of row values.</p> <h3>ReadBlock</h3>
<pre> my $data = $band-&gt;ReadBlock($xoff, $yoff, @blocksize, $datatype);
</pre>
<p>Reads a block of data from the band and returns it as a Perl 2D array. @blocksize and $datatype (an integer) are optional and obtained from the GDAL raster object if not given.</p> <h3>Write</h3>
<pre> $band-&gt;Write($data, $xoff, $yoff, $xsize, $ysize);
</pre> <h3>WriteBlock</h3>
<pre> $band-&gt;WriteBlock($data, $xoff, $yoff);
</pre> <h3>SetPiddle</h3>
<pre> $band-&gt;SetPiddle($pdl, $xoff, $yoff, $xsize, $ysize);
</pre>
<p>Read data from a piddle into this Band.</p> <h3>GetPiddle</h3>
<pre> $band-&gt;GetPiddle($xoff, $yoff, $xsize, $ysize, $xdim, $ydim);
</pre>
<p>Read data from this Band into a piddle.</p> <h3>GetColorInterpretation</h3>
<pre> my $ci = $band-&gt;GetColorInterpretation;
</pre> <h3>SetColorInterpretation</h3>
<pre> $band-&gt;SetColorInterpretation($ci);
</pre> <h3>GetColorTable</h3>
<pre> my $color_table = $band-&gt;GetColorTable;
</pre>
<p>Returns the color table as an array of arrays. The inner tables are colors [c1...c4].</p> <h3>SetColorTable</h3>
<pre> $band-&gt;SetColorTable($color_table);
</pre> <h2>LICENSE</h2>
<p>This software is released under the Artistic License. See perlartistic.</p> <h2>AUTHOR</h2>
<p>Ari Jolma - Ari.Jolma at gmail.com</p> <h2>SEE ALSO</h2>
<p>Geo::GDAL::FFI</p>
<p>Alien::gdal, FFI::Platypus, &lt;http://www.gdal.org&gt;</p>
