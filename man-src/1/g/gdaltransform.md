---

title: "gdaltransform(1)"
name: "gdaltransform"
section: "1"
letter: "g"
url: "/docs/linux/man/1-gdaltransform/"
description: "gdaltransform – Transforms coordinates."
---

<p>gdaltransform – Transforms coordinates.</p> <h2>SYNOPSIS</h2>
<pre><code>Usage: gdaltransform [--help] [--help-general]
       [-i] [-s_srs &lt;srs_def&gt;] [-t_srs &lt;srs_def&gt;] [-to &gt;NAME&gt;=&lt;VALUE&gt;]...
       [-s_coord_epoch &lt;epoch&gt;] [-t_coord_epoch &lt;epoch&gt;]
       [-ct &lt;proj_string&gt;] [-order &lt;n&gt;] [-tps] [-rpc] [-geoloc] 
       [-gcp &lt;pixel&gt; &lt;line&gt; &lt;easting&gt; &lt;northing&gt; [elevation]]...
       [-output_xy] [-E] [-field_sep &lt;sep&gt;] [-ignore_extra_input]
       [&lt;srcfile&gt; [&lt;dstfile&gt;]]</code></pre><h2>DESCRIPTION</h2>
<p>The gdaltransform utility reprojects a list of coordinates into any supported projection,including GCP-based transformations.</p> <dl> 
<dt><b>--help</b></dt> 
<dd>Show this help message and exit</dd>
</dl><dl> 
<dt><b>--help-general</b></dt> 
<dd>Gives a brief usage message for the generic GDAL commandline options and exit.</dd>
</dl><dl> 
<dt><b>-s_srs &lt;srs_def&gt;</b></dt> 
<dd>Set source spatial reference. The coordinate systems that can be passed are anything supported by the OGRSpatialReference.SetFromUserInput() call, which includes EPSG PCS and GCSes (i.e. EPSG:4296), PROJ.4 declarations (as above), or the name of a .prj file containing well known text.</dd>
</dl><dl> 
<dt><b>-s_coord_epoch &lt;epoch&gt;</b></dt> 
<dd>Added in version 3.8.  <p>Assign a coordinate epoch, linked with the source SRS. Useful when the source SRS is a dynamic CRS. Only taken into account if <i>-s_srs</i> is used.</p> <p>Before PROJ 9.4, <i>-s_coord_epoch</i> and <i>-t_coord_epoch</i> were mutually exclusive, due to lack of support for transformations between two dynamic CRS.</p> </dd>
</dl><dl> 
<dt><b>-t_srs &lt;srs_def&gt;</b></dt> 
<dd>set target spatial reference. The coordinate systems that can be passed are anything supported by the OGRSpatialReference.SetFromUserInput() call, which includes EPSG PCS and GCSes (i.e. EPSG:4296), PROJ.4 declarations (as above), or the name of a .prj file containing well known text.</dd>
</dl><dl> 
<dt><b>-t_coord_epoch &lt;epoch&gt;</b></dt> 
<dd>Added in version 3.8.  <p>Assign a coordinate epoch, linked with the output SRS. Useful when the output SRS is a dynamic CRS. Only taken into account if <i>-t_srs</i> is used.</p> <p>Before PROJ 9.4, <i>-s_coord_epoch</i> and <i>-t_coord_epoch</i> were mutually exclusive, due to lack of support for transformations between two dynamic CRS.</p> </dd>
</dl><dl> 
<dt><b>-ct &lt;string&gt;</b></dt> 
<dd>A PROJ string (single step operation or multiple step string starting with +proj=pipeline), a WKT2 string describing a CoordinateOperation, or a <i>urn:ogc:def:coordinateOperation:EPSG::XXXX</i> URN overriding the default transformation from the source to the target CRS. It must take into account the axis order of the source and target CRS. <p>Added in version 3.0.</p>  </dd>
</dl><dl> 
<dt><b>-to &lt;NAME&gt;=&lt;VALUE&gt;</b></dt> 
<dd>set a transformer option suitable to pass to <i>GDALCreateGenImgProjTransformer2()</i>.</dd>
</dl><dl> 
<dt><b>-order &lt;n&gt;</b></dt> 
<dd>order of polynomial used for warping (1 to 3). The default is to select a polynomial order based on the number of GCPs.</dd>
</dl><dl> 
<dt><b>-tps</b></dt> 
<dd>Force use of thin plate spline transformer based on available GCPs.</dd>
</dl><dl> 
<dt><b>-rpc</b></dt> 
<dd>Force use of RPCs.</dd>
</dl><dl> 
<dt><b>-geoloc</b></dt> 
<dd>Force use of Geolocation Arrays.</dd>
</dl><dl> 
<dt><b>-i</b></dt> 
<dd>Inverse transformation: from destination to source.</dd>
</dl><dl> 
<dt><b>-gcp &lt;pixel&gt; &lt;line&gt; &lt;easting&gt; &lt;northing&gt; [&lt;elevation&gt;]</b></dt> 
<dd>Provide a GCP to be used for transformation (generally three or more are required). Pixel and line need not be integers.</dd>
</dl><dl> 
<dt><b>-output_xy</b></dt> 
<dd>Restrict output to &quot;x y&quot; instead of &quot;x y z&quot;</dd>
</dl><dl> 
<dt><b>-ignore_extra_input</b></dt> 
<dd>Added in version 3.9.  <p>Set this flag to avoid extra non-numeric content at end of input lines to be appended to the output lines.</p> </dd>
</dl><dl> 
<dt><b>-E</b></dt> 
<dd>Added in version 3.9.  <p>Enable Echo mode, where input coordinates are prepended to the output lines.</p> </dd>
</dl><dl> 
<dt><b>-field_sep &lt;sep&gt;</b></dt> 
<dd>Added in version 3.9.  <p>Defines the field separator, to separate different values. It defaults to the space character.</p> </dd>
</dl><dl> 
<dt><b>&lt;srcfile&gt;</b></dt> 
<dd>Raster dataset with source projection definition or GCPs. If not given, source projection/GCPs are read from the command-line <i>-s_srs</i> or <i>-gcp</i> parameters. <p>Note that only the SRS and/or GCPs of this input file is taken into account, and not its pixel content.</p> </dd>
</dl><dl> 
<dt><b>&lt;dstfile&gt;</b></dt> 
<dd>Raster dataset with destination projection definition.</dd>
</dl><p>Coordinates are read as pairs, triples (for 3D,) or (since GDAL 3.0.0,) quadruplets (for X,Y,Z,time) of numbers per line from standard input, transformed, and written out to standard output in the same way. All transformations offered by gdalwarp are handled, including gcp-based ones.</p>
<p>Starting with GDAL 3.9, additional non-numeric content (typically point name) at the end of an input line will also be appended to the output line, unless the <i>-ignore_extra_input</i> is added.</p>
<p>Note that input and output must always be in decimal form. There is currently no support for DMS input or output.</p>
<p>If an input image file is provided, input is in pixel/line coordinates on that image. If an output file is provided, output is in pixel/line coordinates on that image.</p> <h2>RETURN STATUS CODE</h2>
<p>The program returns status code 0 in case of success, and non-zero in case of error (non-blocking errors emitted as warnings are considered as a successful execution).</p> <h2>EXAMPLES</h2> <h3>Reprojection Example</h3>
<p>Simple reprojection from one projected coordinate system to another:</p> 
<pre>gdaltransform -s_srs EPSG:28992 -t_srs EPSG:31370
177502 311865
</pre>
<p>Produces the following output in meters in the &quot;Belge 1972 / Belgian Lambert 72&quot; projection:</p> 
<pre>244296.724777415 165937.350217148 0
</pre>
<h3>Image RPC Example</h3>
<p>The following command requests an RPC based transformation using the RPC model associated with the named file. Because the -i (inverse) flag is used, the transformation is from output georeferenced (WGS84) coordinates back to image coordinates.</p> 
<pre>gdaltransform -i -rpc 06OCT20025052-P2AS-005553965230_01_P001.TIF
125.67206 39.85307 50
</pre>
<p>Produces this output measured in pixels and lines on the image:</p> 
<pre>3499.49282422381 2910.83892848414 50
</pre>
<h3>X,Y,Z,time transform</h3>
<p>15-term time-dependent Helmert coordinate transformation from ITRF2000 to ITRF93 for a coordinate at epoch 2000.0</p> 
<pre>gdaltransform -ct &quot;+proj=pipeline +step +proj=unitconvert +xy_in=deg \
+xy_out=rad +step +proj=cart +step +proj=helmert +convention=position_vector \
+x=0.0127 +dx=-0.0029 +rx=-0.00039 +drx=-0.00011 +y=0.0065 +dy=-0.0002 \
+ry=0.00080 +dry=-0.00019 +z=-0.0209 +dz=-0.0006 +rz=-0.00114 +drz=0.00007 \
+s=0.00195 +ds=0.00001 +t_epoch=1988.0 +step +proj=cart +inv +step \
+proj=unitconvert +xy_in=rad +xy_out=deg&quot;
2 49 0 2000
</pre>
<p>Produces this output measured in longitude degrees, latitude degrees and ellipsoid height in meters:</p> 
<pre>2.0000005420366 49.0000003766711 -0.0222802283242345
</pre>
<h3>Ground control points</h3>
<p>Task: find one address and assign another. We pick Salt Lake City, where road names <i>are</i> their grid values. We first establish some ground control points at road intersections. We'll use <i>--optfile</i> for easy reuse of our GCPs.</p> 
<pre>echo -output_xy \
-gcp 0   0    -111.89114717 40.76932606 \
-gcp 0   -500 -111.89114803 40.75846686 \
-gcp 500 0    -111.87685039 40.76940631 &gt; optfile.txt
</pre>
<p>Where is the address &quot;370 S. 300 E.&quot;?</p> 
<pre>echo 300 -370 Address 370 S. 300 E. | gdaltransform --optfile optfile.txt
-111.8825697384 40.761338402 Address 370 S. 300 E.
</pre>
<p>(The 370 is protected from being consumed as an elevation by placing a word before it.)</p>
<p>Nearby, a newly constructed building needs an address assigned. We use <i>-i</i>:</p> 
<pre>echo -111.88705 40.76502 Building ABC123 | gdaltransform -i --optfile optfile.txt
143.301947786644 -199.32683635161 Building ABC123
</pre>
<p>(i.e., 143 E. 200 S. Or 144 if across the street.)</p> <h2>AUTHOR</h2>
<p>Frank Warmerdam &lt;warmerdam@pobox.com&gt;, Jan Hartmann &lt;j.l.h.hartmann@uva.nl&gt;</p> <h2>COPYRIGHT</h2>
<p>1998-2026</p>
