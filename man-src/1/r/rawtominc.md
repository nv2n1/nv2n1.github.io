---
title: "rawtominc(1)"
name: "rawtominc"
section: "1"
letter: "r"
url: "/docs/linux/man/1-rawtominc/"
description: "rawtominc – converts a stream of binary image data to a minc format file"
---

<p>rawtominc – converts a stream of binary image data to a minc format file</p>
 <h2>SYNOPSIS</h2>
<pre><code>rawtominc [options] output.mnc [[sz4] sz3] sz2 sz1</code></pre><h2>DESCRIPTION</h2>
<p><i>Rawtominc</i> reads a stream of binary data (byte, short, long, float or double) from standard input (unless the <b>-input</b> option is used) and writes it into the minc format file <i>output.mnc</i>. The user specifies the dimension sizes from slowest varying to fastest varying. At least two dimensions must be given (an image) but there can be up to four. Options give the user control over dimension names, data types and voxel to world coordinate conversion. Vector type data (such as RGB pixel data) can be read in as well.</p>
 <h2>PIXEL VALUE SPECIFICATION</h2>
<p>Pixel values are specified by a type and a sign (e.g. signed short integer). They are also characterized by a range of legal values. For example, many scanners produce images stored with short integer pixel values. Some have values in the range 0 to 4095, others 0 to 32000, others -32768 to 32767. This range is the valid range, specified by the <b>-range</b> option (for floating point values, the valid range is the maximum and minimum of the whole dataset). <i>Rawtominc</i> allows the user to specify both the input type, sign and range as well as the output type, sign and range (read short values, store byte values, for example).</p>
<p>There is a further twist. Integer pixel values are generally taken to be simply scaled pixel representations of real (meaningful) physical values. Floating point values are taken to be the real value itself. Thus floating point values are scanned for the maximum and minimum, since they could be anything (they are stored in the MINC variables <b>image-max</b> and <b>image-min</b>). Integer values, however, are not scanned by default, since their range can be given by an option. To force scanning of integer values when the maximum and minimum are not known (some scanners produce files with variable ranges), use the option <b>-scan_range</b>.</p>
 <h2>WORLD COORDINATES</h2>
<p>World coordinates refer to millimetric coordinates relative to some physical origin (either the scanner or some anatomical structure). Voxel coordinates are simply the indices into the image volume of a given voxel. It is worth describing briefly how MINC coordinate conversions work since this will affect how successful the new MINC file will be.</p>
<p>Each dimension of MINC image is specified by name - the spatial dimensions are <i>xspace</i>, <i>yspace</i> and <i>zspace</i>. The convention is that positive <i>xspace</i> coordinates run from the patient's left side to right side, positive <i>yspace</i> coordinates run from patient posterior to anterior and positive <i>zspace</i> coordinates run from inferior to superior. For each of these spatial dimensions, the world coordinate conversion is specified by a pair of attributes: <i>step</i> and <i>start</i>. The <i>xspace</i> world coordinate, for example, is calculated using x = v*step + start, where x is the x world coordinate and v is the voxel count (starting at zero). Thus the magnitude of the <i>step</i> attribute specifies the distance between voxels and the sign of the <i>step</i> attribute specifies the orientation of the axis. Programs will use this information to display images with the correct aspect ratio and orientation, so make sure that you get it right. Many scanners store transverse images with the first pixel at the patient's anterior/right side, so it would be necessary to give negative x and y step values. Other conventions have the opposite: first pixel at patient's posterior/left, so step values are positive. Sometimes the first slice is inferior, so the z step should be positive. Other times it is superior, so z step is negative.</p>
<p>The image axes do not have to be aligned with the world coordinate axes. The axis directions are recorded in the file as direction cosines - unit vectors - one for each spatial axis. In this case, the <i>step</i> and <i>start</i> attributes described in the previous paragraph refer to distances along the axis, not to coordinates of the first voxel. This makes them invariant under a change of axis direction (the whole coordinate system can in fact be rotated just by changing the direction cosines). If the coordinate of the first voxel is known, then it can be converted (projected) to a set of start values by using the <b>-origin</b> option.</p>
  <h2>Dimension ordering</h2>
<dl> 
<dt><b>-transverse</b></dt> 
<dd>Transverse images : [[time] z] y x (Default)</dd> 
<dt><b>-sagittal</b></dt> 
<dd>Sagittal images : [[time] x] z y</dd> 
<dt><b>-coronal</b></dt> 
<dd>Coronal images : [[time] y] z x</dd> 
<dt><b>-time</b></dt> 
<dd>Time ordered images : [[z] time] y x</dd> 
<dt><b>-xyz</b></dt> 
<dd>Dimension order : [[time] x] y z</dd> 
<dt><b>-xzy</b></dt> 
<dd>Dimension order : [[time] x] z y</dd> 
<dt><b>-yxz</b></dt> 
<dd>Dimension order : [[time] y] x z</dd> 
<dt><b>-yzx</b></dt> 
<dd>Dimension order : [[time] y] z x</dd> 
<dt><b>-zxy</b></dt> 
<dd>Dimension order : [[time] z] x y</dd> 
<dt><b>-zyx</b></dt> 
<dd>Dimension order : [[time] z] y x</dd> 
<dt><b>-dimorder</b> <i>dim1</i>,<i>dim2</i>[,<i>dim3</i>[,<i>dim4</i>]]</dt> 
<dd>Specify an arbitrary dimension order, given by an comma-separated list of between 2 and 4 dimension names.</dd> 
<dt><b>-vector</b> <i>size</i></dt> 
<dd>Gives the size of a vector dimension (always the fastest varying dimension). Default is no vector dimension.  </dd>
</dl> <h2>Input data type and range</h2>
<dl> 
<dt><b>-byte</b></dt> 
<dd>8-bit integer values (default).</dd> 
<dt><b>-short</b></dt> 
<dd>16-bit integer values.</dd> 
<dt><b>-int</b></dt> 
<dd>32-bit integer values.</dd> 
<dt><b>-long</b></dt> 
<dd>Superseded by <b>-int</b>.</dd> 
<dt><b>-float</b></dt> 
<dd>Single-precision floating point values.</dd> 
<dt><b>-double</b></dt> 
<dd>Double-precision floating point values.</dd> 
<dt><b>-signed</b></dt> 
<dd>Values are signed integers (default for short and long). Ignored for floating point types.</dd> 
<dt><b>-unsigned</b></dt> 
<dd>Values are unsigned integers (default for byte). Ignored for floating point types.</dd> 
<dt><b>-range</b> <i>min</i> <i>max</i></dt> 
<dd>specifies the valid range of pixel values. Default is the full range for the type and sign. This option is ignored for floating point values.</dd> 
<dt><b>-real_range</b> <i>min</i> <i>max</i></dt> 
<dd>specifies the real range of image values that corresponds to the pixel values of option <b>-range</b>. Default is to not store the real image minimum and maximum. If <b>-scan_range</b> is used, then the image minimum and maximum corresponding to the scanned pixel minimum and maximum are calculated and stored. This option is ignored for floating point values.</dd> 
<dt><b>-swap_bytes</b></dt> 
<dd>Input values (either <b>-short</b> or <b>-int</b>) need to be converted between Motorola (big-endian) and Intel (little-endian) data format. If &quot;short&quot; input is specified, adjacent bytes are swapped. If &quot;int&quot; input is specified, inner and outer byte pairs are swapped. This option has no effect with other input types.  </dd>
</dl> <h2>Output data type and range</h2>
<dl> 
<dt><b>-obyte</b></dt> 
<dd>Store 8-bit integer values (default is input type).</dd> 
<dt><b>-oshort</b></dt> 
<dd>Store 16-bit integer values (default is input type).</dd> 
<dt><b>-oint</b></dt> 
<dd>Store 32-bit integer values (default is input type).</dd> 
<dt><b>-olong</b></dt> 
<dd>Superseded by <b>-oint</b>.</dd> 
<dt><b>-ofloat</b></dt> 
<dd>Single-precision floating point values (default is input type).</dd> 
<dt><b>-odouble</b></dt> 
<dd>Double-precision floating point values (default is input type).</dd> 
<dt><b>-osigned</b></dt> 
<dd>Values are signed integers (default for short and long). Ignored for floating point types. If output type is not specified, then default is input sign type.</dd> 
<dt><b>-ounsigned</b></dt> 
<dd>Values are unsigned integers (default for byte). Ignored for floating point types. If output type is not specified, then default is input sign type.</dd> 
<dt><b>-orange</b> <i>min</i> <i>max</i></dt> 
<dd>specifies the valid range of pixel values. Default is the full range for the type and sign. This option is ignored for floating point values. If output type and sign are not specified, then the default is the input range.  </dd>
</dl> <h2>Scanning integers for range</h2>
<dl> 
<dt><b>-noscan_range</b></dt> 
<dd>Do not scan integer values for their minimum and maximum - assume that the -range option gives the appropriate range of pixel values (default). No rescaling of pixel values is done (unless the output type differs from the input type) and the created images are assumed to have a real (not pixel value) minimum and maximum of zero and one.</dd> 
<dt><b>-scan_range</b></dt> 
<dd>Integer values are scanned for their minimum and maximum. Pixel values are rescaled to give the full range of pixel values and the real minimum and maximum are set to the pixel minimum and maximum (unless -real_range is used). This should be equivalent to converting the input to a floating point type and reading it in with -float -oshort (for example) assuming that -real_range is not used.  </dd>
</dl> <h2>Writing output file</h2>
<dl> 
<dt><b>-2</b></dt> 
<dd>Create MINC 2.0 format output files.</dd> 
<dt><b>-clobber</b></dt> 
<dd>Overwrite existing minc file (default).</dd> 
<dt><b>-noclobber</b></dt> 
<dd>Don't overwrite existing minc file.  </dd>
</dl> <h2>Reading from input file</h2>
<dl> 
<dt><b>-input</b> <i>inputfile</i></dt> 
<dd>Read input data from <i>inputfile</i> instead of standard input.</dd> 
<dt><b>-skip</b> <i>length</i></dt> 
<dd>Skip the first <i>length</i> bytes of the input.  </dd>
</dl> <h2>World coordinate conversion</h2>
<dl> 
<dt><b>-xstep</b> <i>xstep</i></dt> 
<dd>Step size for x dimension (default = none).</dd> 
<dt><b>-ystep</b> <i>ystep</i></dt> 
<dd>Step size for y dimension (default = none).</dd> 
<dt><b>-zstep</b> <i>zstep</i></dt> 
<dd>Step size for z dimension (default = none).</dd> 
<dt><b>-xstart</b> <i>xstart</i></dt> 
<dd>Starting coordinate for x dimension (default = none). This is a distance parallel to the axis.</dd> 
<dt><b>-ystart</b> <i>ystart</i></dt> 
<dd>Starting coordinate for y dimension (default = none). This is a distance parallel to the axis.</dd> 
<dt><b>-zstart</b> <i>zstart</i></dt> 
<dd>Starting coordinate for z dimension (default = none). This is a distance parallel to the axis.</dd> 
<dt><b>-xdircos</b> <i>x1</i> <i>x2</i> <i>x3</i></dt> 
<dd>Direction cosines for x dimension (default = none).</dd> 
<dt><b>-ydircos</b> <i>y1</i> <i>y2</i> <i>y3</i></dt> 
<dd>Direction cosines for y dimension (default = none).</dd> 
<dt><b>-zdircos</b> <i>z1</i> <i>z2</i> <i>z3</i></dt> 
<dd>Direction cosines for z dimension (default = none).</dd> 
<dt><b>-origin</b> <i>o1</i> <i>o2</i> <i>o3</i></dt> 
<dd>Specify the spatial coordinates of the first voxel. If the direction cosines are not given or are the default ones, this option will give the same results as using the -start options. Otherwise, the coordinate is projected parallel to the axes to determine the appropriate start values.  </dd>
</dl> <h2>Frame time and length specification</h2>
<dl> 
<dt><b>-frame_times</b> <i>t1</i>,<i>t2</i>,<i>t3</i>,...</dt> 
<dd>Specify the start of each time frame. The number of values given must be equal to the length of the time dimension specified on the command line. All of the values given must be in one argument (no spaces between them, or the string must be quoted). Separation by spaces instead of commas is permitted.</dd> 
<dt><b>-frame_widths</b> <i>w1</i>,<i>w2</i>,<i>w3</i>,...</dt> 
<dd>Specify the length of each time frame. The comments for <i>-frame_times</i> apply here as well.  </dd>
</dl>
<p>To set the start and step values for a functional file with a constant frame times, use the <i>-dattribute</i> flag described below as follows:</p>
<p> <br/> -dattribute time:step=1 -dattribute time:start=0</p>
 <h2>Imaging modality</h2>
<dl> 
<dt><b>-nomodality</b></dt> 
<dd>Do not store modality type in file (default).</dd> 
<dt><b>-pet</b></dt> 
<dd>PET data.</dd> 
<dt><b>-mri</b></dt> 
<dd>MRI data.</dd> 
<dt><b>-spect</b></dt> 
<dd>SPECT data.</dd> 
<dt><b>-gamma</b></dt> 
<dd>Data from a gamma camera.</dd> 
<dt><b>-mrs</b></dt> 
<dd>MR spectroscopy data.</dd> 
<dt><b>-mra</b></dt> 
<dd>MR angiography data.</dd> 
<dt><b>-ct</b></dt> 
<dd>CT data.</dd> 
<dt><b>-dsa</b></dt> 
<dd>DSA data</dd> 
<dt><b>-dr</b></dt> 
<dd>Digital radiography data.  </dd>
</dl> <h2>Attribute specification</h2>
<dl> 
<dt><b>-sattribute</b> <i>variable</i>:<i>attribute</i>=<i>value</i></dt> 
<dd>Specify that <i>variable</i> should be created with string <i>attribute</i> set to <i>value</i>. The complete specification, including <i>variable</i>, <i>attribute</i> and <i>value</i>, should be contained in only one argument to the program - quoting may be needed for strings containing blanks.</dd> 
<dt><b>-dattribute</b> <i>variable</i>:<i>attribute</i>=<i>value</i> :</dt> 
<dd>Like <b>-sattribute</b>, but for specifying double-precision attribute values.</dd> 
<dt><b>-attribute</b> <i>variable</i>:<i>attribute</i>=<i>value</i></dt> 
<dd>Like <b>-sattribute</b> or <b>-dattribute</b>, except that the type is chosen by first trying to interpret the value as double precision - if that fails, then the value is assumed to be a string.  </dd>
</dl> <h2>Generic options</h2>
<dl> 
<dt><b>-help</b></dt> 
<dd>Print summary of command-line options and exit.</dd> 
<dt><b>-version</b></dt> 
<dd>Print the program's version number and exit.  </dd>
</dl> <h2>AUTHOR</h2>
<p>Peter Neelin</p>
 <h2>COPYRIGHTS</h2>
<p>Copyright © 1993 by Peter Neelin</p>
