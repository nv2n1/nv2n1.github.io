---
title: "r.out.gdal(1)"
name: "r-out-gdal"
section: "1"
letter: "r"
url: "/docs/linux/man/1-r-out-gdal/"
description: "r.out.gdal – Exports GRASS raster maps into GDAL supported formats."
---

<p><i></i><b>r.out.gdal</b> - Exports GRASS raster maps into GDAL supported formats.</p> <h2>KEYWORDS</h2>
<p>raster, export, output</p> <h2>SYNOPSIS</h2>
<p>r.out.gdal r.out.gdal --help r.out.gdal [-lcmtf] input=name output=name format=string [type=string] [createopt=string[,string,...]] [metaopt=string[,string,...]] [nodata=float] [overviews=integer] [offset=float] [scale=float] [--overwrite] [--help] [--verbose] [--quiet] [--ui]</p><h3>Flags:</h3><dl> 
<dt><b>-l</b></dt> 
<dd>List supported output formats</dd> 
<dt><b>-c</b></dt> 
<dd>Do not write GDAL standard colortable <br/> Only applicable to Byte or UInt16 data types</dd> 
<dt><b>-m</b></dt> 
<dd>Do not write non-standard metadata <br/> Enhances compatibility with other GIS software</dd> 
<dt><b>-t</b></dt> 
<dd>Write raster attribute table <br/> Some export formats may not be supported</dd> 
<dt><b>-f</b></dt> 
<dd>Force raster export despite any warnings of data loss <br/> Overrides nodata safety check</dd> 
<dt><b>--overwrite</b></dt> 
<dd>Allow output files to overwrite existing files</dd> 
<dt><b>--help</b></dt> 
<dd>Print usage summary</dd> 
<dt><b>--verbose</b></dt> 
<dd>Verbose module output</dd> 
<dt><b>--quiet</b></dt> 
<dd>Quiet module output</dd> 
<dt><b>--ui</b></dt> 
<dd>Force launching GUI dialog</dd>
</dl><h3>Parameters:</h3><dl> 
<dt><b>input</b>=<i>name</i> <b>[required]</b></dt> 
<dd>Name of raster map (or group) to export</dd> 
<dt><b>output</b>=<i>name</i> <b>[required]</b></dt> 
<dd>Name for output raster file</dd> 
<dt><b>format</b>=<i>string</i> <b>[required]</b></dt> 
<dd>Raster data format to write (case sensitive, see also -l flag) <br/> Options: <i>GTiff, COG, VRT, NITF, HFA, AAIGrid, DTED, PNG, JPEG, MEM, GIF, FITS, BMP, PCIDSK, PCRaster, ILWIS, SRTMHGT, Leveller, Terragen, netCDF, HDF4Image, ISIS3, PDS4, VICAR, ERS, JP2OpenJPEG, GRIB, RMF, WMS, RST, GSAG, GSBG, GS7BG, KMLSUPEROVERLAY, WEBP, PDF, MBTiles, CALS, WMTS, MRF, PNM, BT, LCP, GTX, KRO, ROI_PAC, RRASTER, BAG, S102, S104, S111, NWT_GRD, PostGISRaster, SAGA, XYZ, HF2, ZMap, SIGDEM, AVIF, HEIF, JPEGXL, GPKG, OpenFileGDB, NGW, ENVI, EHdr, ISCE, Zarr, MiraMonRaster</i> <br/> Default: <i>GTiff</i></dd> 
<dt><b>type</b>=<i>string</i></dt> 
<dd>Data type <br/> Options: <i>Byte, Int16, UInt16, Int32, UInt32, Float32, Float64, CInt16, CInt32, CFloat32, CFloat64</i></dd> 
<dt><b>createopt</b>=<i>string[,</i><i>string</i>,...]</dt> 
<dd>Creation option(s) to pass to the output format driver <br/> In the form of &quot;NAME=VALUE&quot;, separate multiple entries with a comma</dd> 
<dt><b>metaopt</b>=<i>string[,</i><i>string</i>,...]</dt> 
<dd>Metadata key(s) and value(s) to include <br/> In the form of &quot;META-TAG=VALUE&quot;, separate multiple entries with a comma. Not supported by all output format drivers.</dd> 
<dt><b>nodata</b>=<i>float</i></dt> 
<dd>Assign a specified nodata value to output bands <br/> If given, the nodata value is always written to metadata even if there are no NULL cells in the input band (enhances output compatibility).</dd> 
<dt><b>overviews</b>=<i>integer</i></dt> 
<dd>Number of overviews to create for the output dataset <br/> Options: <i>0-5</i> <br/> Default: <i>0</i></dd> 
<dt><b>offset</b>=<i>float</i></dt> 
<dd>Assign a specified offset value to output bands</dd> 
<dt><b>scale</b>=<i>float</i></dt> 
<dd>Assign a specified scale value to output bands</dd>
</dl><h2>DESCRIPTION</h2>
<p><i>r.out.gdal</i> allows a user to export a GRASS raster map layer into any GDAL supported raster map format. If a GRASS raster map is exported for a particular application, the application’s native format would be preferable. GeoTIFF is supported by a wide range of applications (see also <b>NOTES</b> on GeoTIFF below).</p>
<p>To specify multiple creation options use a comma separated list (<i>createopt=&quot;TFW=YES,COMPRESS=DEFLATE&quot;</i>).</p>
<p>For possible <i>createopt</i> and <i>metaopt</i> parameters please consult the individual supported formats pages on the GDAL website. The <i>createopt</i> parameter may be used to create TFW or World files (&quot;TFW=YES&quot;,&quot;WORLDFILE=ON&quot;).</p>
<p><i>r.out.gdal</i> also supports the export of multiband rasters as a group, when the imagery group’s name is entered as input. (created imagery groups with the <i>i.group</i> module)</p>
<p>As with most GRASS raster modules, the current region extents and region resolution are used, and a raster mask is respected if present. Use <i>g.region</i>’s &quot;align=&quot;, or &quot;raster=&quot; options if you need to realign the region settings to match the original map’s before export.</p> <h2>SUPPORTED RASTER FORMATS</h2>
<p>The set of supported raster formats written by <i>r.out.gdal</i> depends on the local GDAL installation, printed with the <i>-l</i> flag. Available may be (incomplete list):</p>

<pre>  AAIGrid: Arc/Info ASCII Grid
  BMP: MS Windows Device Independent Bitmap
  BSB: Maptech BSB Nautical Charts
  DTED: DTED Elevation Raster
  ELAS: ELAS
  ENVI: ENVI .hdr Labelled
  FIT: FIT Image
  GIF: Graphics Interchange Format (.gif)
  GTiff: GeoTIFF
  HDF4Image: HDF4 Dataset
  HFA: Erdas Imagine Images (.img)
  JPEG2000: JPEG-2000 part 1 (ISO/IEC 15444-1)
  JPEG: JPEG JFIF
  MEM: In Memory Raster
  MFF2: Atlantis MFF2 (HKV) Raster
  MFF: Atlantis MFF Raster
  NITF: National Imagery Transmission Format
  PAux: PCI .aux Labelled
  PCIDSK: PCIDSK Database File
  PNG: Portable Network Graphics
  PNM: Portable Pixmap Format (netpbm)
  VRT: Virtual Raster
  XPM: X11 PixMap Format
</pre> <h2>NOTES</h2>
<p>Out of the GDAL data types, the closest match for GRASS CELL, FCELL and DCELL rasters are respectively Int32, Float32 and Float64. These are not exact equivalents, but they will preserve the maximum possible data range and number of decimal places for each respective GRASS raster data type. Please keep in mind that not all CELL rasters will require Int32 - e.g., 0-255 CELL raster are covered by the Byte <i>type</i> as well. Moreover, some GDAL-supported formats do not support all the data types possible in GDAL and GRASS. Use <i>r.info</i> to check the data type and range for your GRASS raster, refer to specific format documentation (on the GDAL website), format vendor’s documentation, and e.g. the Wikipedia article <i></i> <i>Typical boundaries of primitive integral types</i> for details.</p> <h3>Ranges of GDAL data types</h3>
<pre>  GDAL data type	       minimum  	maximum
  Byte  			     0  	    255
  UInt16			     0  	 65,535
  Int16, CInt16 	       -32,768  	 32,767
  UInt32			     0    4,294,967,295
  Int32, CInt32 	-2,147,483,648    2,147,483,647
  Float32, CFloat32	       -3.4E38  	 3.4E38
  Float64, CFloat64	     -1.79E308         1.79E308
</pre>
<p>If there is a need to keep file sizes small, use the simplest data type covering the data range of the raster(s) to be exported, e.g., if suitable use Byte rather than UInt16; use Int16 rather than Int32; or use Float32 rather than Float64. In addition, the COMPRESS <b>createopt</b> used can have a very large impact on the size of the output file.</p>
<p>Some software may not recognize all of the compression methods available for a given file format, and certain compression methods may only be supported for certain data types (depends on vendor and version).</p>
<p>By default, <i>r.out.gdal</i> identifies suitable settings for <b>nodata</b> and data <b>type</b>, if not given by the user. If however the export settings are set such that data loss would occur in the output file (i.e, due to the particular choice of data type and/or file type), the normal behaviour of <i>r.out.gdal</i> in this case would be to issue an error message describing the problem and exit without exporting. However, depending on the size of the data, tests to check for data loss may take some time. For performance reasons, these tests can be skipped if the <b>-f</b>b&gt; flag, the <b>nodata</b>b&gt; option and the <b>type</b>b&gt; option are all specified. The assumption here is that the user has made a deliberate choice about these settings and considered the potential risk of data loss when forcing the export with the <b>-f</b>b&gt; flag.</p>
<p><i>r.out.gdal</i> exports may appear all black or gray on initial display in other GIS software. This is not a bug of <i>r.out.gdal</i>, but often caused by the default color table assigned by that software. The default color table may be grayscale covering the whole range of possible values which is very large for e.g. Int32 or Float32. E.g. stretching the color table to actual min/max would help (sometimes under symbology).</p> <h3>Adding overviews to speed up map display in other software</h3>
<p>Adding overviews with gdaladdo after exporting can speed up display. The overviews are created internally within the exported file. The amount of levels (power-of-two factors) are controlled with the <b>overviews</b> parameter. The higher the overview level defined by the user the more lower resolution internal overviews are added Note that other software might create their own overviews, ignoring existing overviews.</p> <h3>GeoTIFF caveats</h3>
<p>GeoTIFF exports can only be displayed by standard image viewers if the GDAL data type was set to Byte and the GeoTIFF contains either one or three bands. All other data types and numbers of bands can be properly read with GIS software only. Although GeoTIFF files usually have a .tif extension, these files are not necessarily images but first of all spatial raster datasets, e.g. land cover or elevation.</p>
<p>When writing out multi-band GeoTIFF images for users of ESRI software or ImageMagick, the interleaving mode should be set to &quot;pixel&quot; using <i>createopt=&quot;INTERLEAVE=PIXEL&quot;</i>. BAND interleaving is slightly more efficient, but not supported by some applications. This issue only arises when writing out multi-band imagery groups.</p>
<p>Classic TIFF format supports only files with up to 4GB. Files that exceed this limit (in compressed or uncompressed form) need to be exported with <i>createopt=&quot;BIGTIFF=YES&quot;</i>. BIGTIFF is available if GDAL is built with libtiff &amp;= 4.0.</p> <h3>Improving GeoTIFF compatibility</h3>
<p>To create a GeoTIFF that is highly compatible with various other GIS software packages, it is recommended to keep the GeoTIFF file as simple as possible. You will have to experiment with which options your software is compatible with, as this varies widely between vendors and versions. Long term, the less metadata you have to remove the more self-documenting (and useful) the dataset will be.</p>
<p>Here are some things to try:</p> <ul> <li>Create a World file with createopt=&quot;TFW=YES&quot;.</li> <li>Do not use GeoTIFF internal compression. Other GIS software often supports only a subset of the available compression methods with the supported methods differing between GIS software packages. Unfortunately this means the output image can be rather huge, but the file can be compressed with software like zip, gnuzip, or bzip2.</li> <li>Skip exporting the color table. Color tables are not always properly rendered, particularly for type UInt16, and the GeoTIFF file can appear completely black. If you are lucky the problematic software package has a method to reset the color table and assign a new color table (sometimes called symbology).</li> <li>Keep metadata simple with createopt=&quot;PROFILE=GeoTIFF&quot; or createopt=&quot;PROFILE=BASELINE&quot;. With BASELINE no GDAL or GeoTIFF tags will be written and a World file is required (<i>createopt=&quot;TFW=YES&quot;</i>).</li>
</ul> <h3>Offset/scale parameters</h3>
<p>Offset is only relevant if not zero. Scale is only relevant if not 1.</p> <h2>EXAMPLES</h2> <h3>Export the integer raster basin_50K map to GeoTIFF format</h3>
<p>See also GeoTIFF format description (GDAL): <br/>
</p>
<pre>g.region raster=basin_50K -p
r.out.gdal input=basin_50K output=basin_50K.tif
</pre> <h3>Export the integer raster landclass96 map to Cloud Optimized GeoTIFF format</h3>
<p>See also Cloud Optimized GeoTIFF (COG) format description (GDAL): <br/>
</p>
<pre>g.region -p raster=landclass96
r.out.gdal -fmt input=landclass96 output=landclass96.tif format=COG overviews=4
</pre> <h3>Export a DCELL raster map in GeoTIFF format suitable for ESRI software</h3>
<pre>g.region raster=elevation -p
r.out.gdal in=elevation output=elevation.tif createopt=&quot;PROFILE=GeoTIFF,TFW=YES&quot;
</pre> <h3>Export a raster map in &quot;Deflate&quot; compressed GeoTIFF format</h3>
<pre>g.region raster=elevation -p
r.out.gdal in=elevation output=elevation.tif createopt=&quot;COMPRESS=DEFLATE&quot;
</pre> <h3>Export a large raster map in LZW compressed (Big) GeoTIFF format</h3>
<pre># integer map export
g.region raster=zipcodes -p
# Using PREDICTOR 2 for integer maps can further reduce file size
r.out.gdal in=zipcodes output=zipcodes.tif createopt=&quot;COMPRESS=LZW,PREDICTOR=2,BIGTIFF=YES&quot;
# floating point map export
g.region raster=elevation -p
# Using PREDICTOR 3 for floating point data can further reduce file size
r.out.gdal in=elevation output=elevation.tif createopt=&quot;COMPRESS=LZW,PREDICTOR=3,BIGTIFF=YES&quot;
</pre> <h3>Export a raster map with internal overview in &quot;Deflate&quot; compressed GeoTIFF format</h3>
<pre>g.region raster=elevation -p
# overviews=5 corresponds to ’gdaladdo ... 2 4 8 16 32’
r.out.gdal in=elevation output=elevation.tif createopt=&quot;COMPRESS=DEFLATE&quot; overviews=5
</pre> <h3>Export R,G,B imagery bands in GeoTIFF format suitable for ESRI software</h3>
<pre>i.group group=nc_landsat_rgb input=lsat7_2002_30,lsat7_2002_20,lsat7_2002_10
g.region raster=lsat7_2002_30 -p
r.out.gdal in=nc_landsat_rgb output=nc_landsat_rgb.tif type=Byte \
  createopt=&quot;PROFILE=GeoTIFF,INTERLEAVE=PIXEL,TFW=YES&quot;
</pre> <h3>Export group of image maps as multi-band file</h3>
<pre>g.list group
i.group group=tm7 subgroup=tm7 input=tm7_10,tm7_20,tm7_30,tm7_40,tm7_50,tm7_60,tm7_70
i.group -l tm7
g.region raster=tm7_10 -p
r.out.gdal tm7 output=lsat_multiband.tif
gdalinfo lsat_multiband.tif
</pre> <h3>Export RGB with alpha channel that encodes NULL cells</h3>
<p>When exporting exporting RGB data rather than GIS data for Web applications or generally the scope of visualization, the alpha channel is of use. Here the export type is commonly the Byte data type.</p>
<p>When exporting data with <i>r.out.gdal</i>, assigning a <b>nodata</b> value (specific parameter of the module) means that any band values equal to this nodata value will be interpreted as nodata. Using an additional alpha channel means that all pixels with an alpha value of 0 are transparent. The alpha channel thus represents per-pixel encoding of nodata, just like the GRASS raster mask or per-raster null file. That means when using an alpha channel, you do not need to &quot;free up&quot; any particular value, but you can use any value you like to replace NULL cells, as long as the value can be represented by the Byte data type. It does not matter if that value is already present in any of the input bands.</p>
<p>Hence for &quot;visual-only&quot; RGB data export it is needed to create an additional alpha channel that encodes all NULL cells and in the RGB bands to be exported replace NULL cells with some value in the range 0-255. For example:</p>

<pre># for simplicity variables are used
RMAP=&quot;lsat7_2000_30&quot;
GMAP=&quot;lsat7_2000_20&quot;
BMAP=&quot;lsat7_2000_10&quot;
OUTNAME=&quot;lsat7_2000_RGBA.tif&quot;
# extract alpha
r.mapcalc &quot;out_a = if(isnull($RMAP) || isnull($GMAP) || isnull($BMAP), 0, 255)&quot;
# replace NULL cells with a valid value, extract colors
# exporting 8 bit RGB data, not GIS data, therefore the `#` operator:
r.mapcalc &quot;out_r = if(isnull($RMAP), 0, #$RMAP)&quot;
r.mapcalc &quot;out_g = if(isnull($GMAP), 0, #$GMAP)&quot;
r.mapcalc &quot;out_b = if(isnull($BMAP), 0, #$BMAP)&quot;
# create group for export
i.group group=out_rgba input=out_r,out_g,out_b,out_a
# remove any mask because this works only if there are
# no NULL cells in the bands to be exported
r.mask -r
# export the group:
# add PROFILE=BASELINE to createopt to produce a standard TIFF file
# without any GTiff extensions
r.out.gdal input=out_rgba output=$OUTNAME -cm createopt=&quot;PHOTOMETRIC=RGB,ALPHA=YES&quot;
gdalinfo $OUTNAME
</pre><p>The resulting GeoTIFF file can be used e.g. for Web server applications.</p><h3>Export the floating point raster elevation map to ERDAS/IMG format</h3>
<p>See also Erdas Imagine .img format description (GDAL): <br/>
</p>
<pre>g.region raster=elevation -p
r.out.gdal input=elevation output=elelevation.img format=HFA type=Float32
</pre> <h3>Export raster map with offset/scale assigned</h3>
<p>An offset value can be assigned to output raster data by <b>offset</b> parameter. Similarly a scale value can be assigned by <b>scale</b> parameter. <br/>
</p>
<pre># produce raster map
g.region n=100 s=0 e=100 w=0 res=1
r.random.cells output=random distance=1.0
r.info -r random
# export raster data with offset/scale assigned
r.out.gdal input=random output=random.tif offset=100 scale=0.01
</pre>
<p>Check result by <i>gdalinfo</i> command line tool: <br/>
</p>
<pre>gdalinfo random.tif
...
Band 1 Block=100x40 Type=UInt16, ColorInterp=Palette
  Description = random
    Computed Min/Max=1.000,3661.000
  NoData Value=65535
  Offset: 100,   Scale:0.01
...
</pre> <h2>GDAL RELATED ERROR MESSAGES</h2> <ul> <li>&quot;ERROR 6: SetColorInterpretation() not supported for this dataset.&quot;: This <i>may</i> indicate that the color table was not written properly. But usually it will be correct and the message can be ignored.</li> <li>&quot;ERROR 6: SetNoDataValue() not supported for this dataset.&quot;: The selected output format does not support &quot;no data&quot;. It is recommended to use a different output format if your data contains NULLs.</li> <li>&quot;Warning 1: Lost metadata writing to GeoTIFF ... too large to fit in tag.&quot;: The color table metadata may be too large. It is recommended to simplify or not write the color table, or use a different output format or the flags <b>-c</b> and <b>-m</b>.</li>
</ul> <h2>REFERENCES</h2>
<p>GDAL Pages: https://gdal.org</p> <h2>SEE ALSO</h2>
<p>GDAL supported raster formats and GDAL supported vector formats</p>
<p><i></i> <i>r.out.ascii,</i> <i>r.out.bin,</i> <i>r.out.mat,</i> <i>r.out.png,</i> <i>r.out.ppm,</i> <i>r.pack</i> <i></i></p> <h2>AUTHORS</h2>
<p>Vytautas Vebra (oliver4grass at gmail.com) <br/> Markus Metz (improved nodata logic)</p> <h2>SOURCE CODE</h2>
<p>Available at: r.out.gdal source code (history)</p>
<p>Latest change: Tuesday Dec 23 23:30:51 2025 in commit: 2550be39b3524cf105ce856cb27ac8efaeef1bfb</p>
<p>Main index | Raster index | Topics index | Keywords index | Graphical index | Full index</p>
<p>© 2003-2026 GRASS Development Team, GRASS 8.5.0 Reference Manual</p>
