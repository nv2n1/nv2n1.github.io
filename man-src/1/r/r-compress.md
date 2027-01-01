---
title: "r.compress(1)"
name: "r-compress"
section: "1"
letter: "r"
url: "/docs/linux/man/1-r-compress/"
description: "r.compress – Compresses and decompresses raster maps."
---

<p><i></i><b>r.compress</b> - Compresses and decompresses raster maps.</p> <h2>KEYWORDS</h2>
<p>raster, map management, compression</p> <h2>SYNOPSIS</h2>
<p>r.compress r.compress --help r.compress [-upg] map=name[,name,...] [--help] [--verbose] [--quiet] [--ui]</p><h3>Flags:</h3><dl> 
<dt><b>-u</b></dt> 
<dd>Uncompress the map</dd> 
<dt><b>-p</b></dt> 
<dd>Print compression information and data type of input map(s)</dd> 
<dt><b>-g</b></dt> 
<dd>Print compression information in shell script style</dd> 
<dt><b>--help</b></dt> 
<dd>Print usage summary</dd> 
<dt><b>--verbose</b></dt> 
<dd>Verbose module output</dd> 
<dt><b>--quiet</b></dt> 
<dd>Quiet module output</dd> 
<dt><b>--ui</b></dt> 
<dd>Force launching GUI dialog</dd>
</dl><h3>Parameters:</h3><dl> 
<dt><b>map</b>=<i>name[,</i><i>name</i>,...] <b>[required]</b></dt> 
<dd>Name of existing raster map(s)</dd>
</dl><h2>DESCRIPTION</h2>
<p><i>r.compress</i> can be used to compress or decompress raster maps. Additionally, it prints information about the compression method and data type of the input raster map(s).</p>
<p>All raster maps (those imported for the first time and those newly generated) are compressed by default using the ZSTD compression method if available, otherwise ZLIB compression is used (see below). Related no data files (i.e.: NULL files), if present, are compressed by default unless a specific environment variable is set to explicitly disable NULL file compression (GRASS_COMPRESS_NULLS, see below).</p>
<p>During compression or re-compression, <i>r.compress</i> compresses raster maps using the method specified by means of the environment variable GRASS_COMPRESSOR. The default compression method is ZSTD if available, otherwise ZLIB’s &quot;deflate&quot; algorithm (LZ77-based). Raster maps that contain very little information (such as boundary, geology, soils and land use maps) can be greatly reduced in size. Some raster maps are shrunk to roughly 1% of their original sizes. All newly generated raster maps are automatically stored as compressed data with varying methods depending on the raster format (i.e., CELL: integer; FCELL: single precision; DCELL: double precision; see below). All GRASS modules are able to read both compressed and uncompressed raster maps.</p>
<p>Raster maps that are already compressed might be compressed again, either by setting a different method with GRASS_COMPRESSOR (supported methods: RLE, ZLIB, LZ4, BZIP2, ZSTD) or, for the case of ZLIB compression, by changing the compression level with the environment variable GRASS_ZLIB_LEVEL.</p>
<p>Compressed raster maps may be decompressed using <i>r.compress</i> with the <b>-u</b> flag. If a raster map was already decompressed and the <b>-u</b> flag is set, the module simply informs the user that the map is already decompressed and exits.</p>
<p>Information about the compression method and data type of the input raster map(s) can be printed in shell style with the <b>-g</b> flag. In this case, the module prints to stdout one line per input map with the fields &quot;input map name&quot;, &quot;data type&quot;, &quot;name of data compression method&quot;, &quot;NULL file compression&quot; separated by the pipe character. NULL file compression is indicated with &quot;YES&quot; or &quot;NO&quot;.</p> <h3>TERMINOLOGY</h3> <ul> <li>INTEGER map (CELL data type): a raster map of INTEGER type (whole numbers only)</li> <li>FLOAT map (FCELL data type): a raster map of FLOAT type (4 bytes, 7-9 digits precision)</li> <li>DOUBLE map (DCELL data type): a raster map of DOUBLE type (8 bytes, 15-17 digits precision)</li> <li>NULL: represents &quot;no data&quot; in raster maps; to be distinguished from 0 (zero) data value</li>
</ul> <h3>OVERVIEW OF AVAILABLE COMPRESSION ALGORITHMS</h3>
<p>The following compression methods are available (set by export GRASS_COMPRESSOR=<i>method</i>):</p> <ul> <li>NONE (uncompressed)</li> <li>RLE (generic Run-Length Encoding of single bytes; deprecated)</li> <li>ZLIB (DEFLATE, good speed and compression)</li>
</ul> <ul> <li>with zlib compression levels (export GRASS_ZLIB_LEVEL=X): -1..9 (-1 is default which corresponds to ZLIB level 6)</li> <li>note: export GRASS_ZLIB_LEVEL=0 is equal to copying the data as-is from source to destination</li>
</ul> <ul> <li>LZ4 (fastest, low compression)</li> <li>BZIP2 (slowest, high compression)</li> <li>ZSTD (compared to ZLIB, faster and higher compression, much faster decompression - <b>default compression</b>)</li>
</ul><p>Important: the NULL file compression can be turned off with export GRASS_COMPRESS_NULLS=0. Raster maps with NULL file compression can only be opened with GRASS GIS 7.2.0 or later. NULL file compression for a particular raster map can be managed with <b>r.null -z</b>. The NULL file compression is using the LZ4 method as being the best compromise between speed and compression rate.</p><h3>COMPRESSION ALGORITHM DETAILS</h3>
<p>All GRASS raster map types are by default ZSTD compressed if available, otherwise ZLIB compressed. Through the environment variable GRASS_COMPRESSOR the compression method can be set to RLE, ZLIB, LZ4, BZIP2, or ZSTD.</p>
<p>Integer (CELL type) raster maps can be compressed with RLE if the environment variable GRASS_COMPRESSOR exists and is set to RLE. However, this is not recommended.</p>
<p>Floating point (FCELL, DCELL) raster maps never use RLE compression; they are either compressed with ZLIB, LZ4, BZIP2, ZSTD or are uncompressed.</p>
<dl> 
<dt>RLE</dt> 
<dd><b>DEPRECATED</b> Run-Length Encoding, poor compression ratio but fast. It is kept for backwards compatibility to read raster maps created with GRASS 6. It is only used for raster maps of type CELL. FCELL and DCELL maps are never and have never been compressed with RLE.</dd> 
<dt>ZLIB</dt> 
<dd>ZLIB’s deflate is the default compression method for all raster maps, if ZSTD is not available. GRASS 8 uses by default 1 as ZLIB compression level which is the best compromise between speed and compression ratio, also when compared to other available compression methods. Valid levels are in the range [1, 9] and can be set with the environment variable GRASS_ZLIB_LEVEL.</dd> 
<dt>LZ4</dt> 
<dd>LZ4 is a very fast compression method, about as fast as no compression. Decompression is also very fast. The compression ratio is generally higher than for RLE but worse than for ZLIB. LZ4 is recommended if disk space is not a limiting factor.</dd> 
<dt>BZIP2</dt> 
<dd>BZIP2 can provide compression ratios much higher than the other methods, but only for large raster maps (&gt; 10000 columns). For large raster maps, disk space consumption can be reduced by 30 - 50% when using BZIP2 instead of ZLIB’s deflate. BZIP2 is the slowest compression and decompression method. However, if reading from / writing to a storage device is the limiting factor, BZIP2 compression can speed up raster map processing. Be aware that for smaller raster maps, BZIP2 compression ratio can be worse than other compression methods.</dd> 
<dt>ZSTD</dt> 
<dd>ZSTD (Zstandard) provides compression ratios higher than ZLIB but lower than BZIP2 (for large data). ZSTD compresses up to 4x faster than ZLIB, and usually decompresses 6x faster than ZLIB. ZSTD is the default compression method if available.</dd>
</dl> <h2>NOTES</h2> <h3>Compression method number scheme</h3>
<p>The used compression method is encoded with numbers. In the internal cellhd file, the value for &quot;compressed&quot; is 1 for RLE, 2 for ZLIB, 3 for LZ4, 4 for BZIP2, and 5 for ZSTD.</p>
<p>Obviously, decompression is controlled by the raster map’s compression, not by the environment variable.</p> <h3>Formats</h3>
<p>Conceptually, a raster data file consists of rows of cells, with each row containing the same number of cells. A cell consists of one or more bytes. For CELL maps, the number of bytes per cell depends on the category values stored in the cell. Category values in the range 0-255 require 1 byte per cell, while category values in the range 256-65535 require 2 bytes, and category values in the range above 65535 require 3 (or more) bytes per cell.</p>
<p>FCELL maps always have 4 bytes per cell and DCELL maps always have 8 bytes per cell.</p>
<p>Since GRASS GIS 7.0.0, the default compression method for Integer (CELL) raster maps is ZLIB and no longer RLE.</p> <h3>ZLIB compression levels</h3>
<p>If the environment variable GRASS_ZLIB_LEVEL exists and its value can be parsed as an integer, it determines the compression level used when newly generated raster maps are compressed using ZLIB compression. This applies to all raster map types (CELL, FCELL, DCELL).</p>
<p>If the variable does not exist, or the value cannot be parsed as an integer, ZLIB’s compression level 1 will be used.</p> <h2>EXAMPLES</h2> <h3>Printing of current compression state</h3>
<p>Example for an uncompressed raster map: <br/>
</p>
<pre>r.compress compressed_no -p
  &lt;compressed_no&gt; (method 0: NONE). Data type: &lt;CELL&gt;
</pre> <h3>Applying ZLIB compression</h3>
<p>Applying ZLIB compression to a copy of the uncompressed map from above: <br/>
</p>
<pre># compression of map using ZLIB compression
g.copy raster=compressed_no,compressed_ZLIB
export GRASS_COMPRESSOR=ZLIB # ZLIB
r.compress compressed_ZLIB
r.compress compressed_ZLIB -p
  &lt;compressed_ZLIB&gt; is compressed (method 2: ZLIB). Data type: &lt;CELL&gt;
unset GRASS_COMPRESSOR # switch back to default
</pre> <h3>Applying BZIP2 compression</h3>
<p>Applying BZIP2 compression to a copy of the ZLIB-compressed map from above: <br/>
</p>
<pre># compression of map using BZIP2 compression
g.copy raster=compressed_ZLIB,compressed_BZIP2
export GRASS_COMPRESSOR=BZIP2 # BZIP2
r.compress compressed_BZIP2
r.compress compressed_BZIP2 -p
  &lt;compressed_BZIP2&gt; is compressed (method 4: BZIP2). Data type: &lt;CELL&gt;
unset GRASS_COMPRESSOR # switch back to default
</pre> <h3>Applying ZSTD compression</h3>
<p>Applying ZSTD compression to a copy of the BZIP2-compressed map from above: <br/>
</p>
<pre># compression of map using ZSTD compression
g.copy raster=compressed_BZIP2,compressed_ZSTD
export GRASS_COMPRESSOR=ZSTD # ZSTD
r.compress compressed_ZSTD
r.compress compressed_ZSTD -p
  &lt;compressed_ZSTD&gt; is compressed (method 5: ZSTD). Data type: &lt;CELL&gt;
unset GRASS_COMPRESSOR
</pre> <h2>SEE ALSO</h2>
<p><i></i> <i>r.info,</i> <i>r.null,</i> <i>r.support</i> <i></i></p>
<p>Compression algorithms: bzip2, LZ4, zlib, zstd</p> <h2>AUTHORS</h2>
<p>James Westervelt and Michael Shapiro, U.S. Army Construction Engineering Research Laboratory</p>
<p>Markus Metz</p> <h2>SOURCE CODE</h2>
<p>Available at: r.compress source code (history)</p>
<p>Latest change: Saturday Oct 25 22:50:58 2025 in commit: ee87f21833475fd40805f58d1702f7d64478a27b</p>
<p>Main index | Raster index | Topics index | Keywords index | Graphical index | Full index</p>
<p>© 2003-2026 GRASS Development Team, GRASS 8.5.0 Reference Manual</p>
