---
title: "mincreshape(1)"
name: "mincreshape"
section: "1"
letter: "m"
url: "/docs/linux/man/1-mincreshape/"
description: "mincreshape – cuts a hyperslab out of a minc file (with dimension re-ordering)"
---

<p>mincreshape – cuts a hyperslab out of a minc file (with dimension re-ordering)</p>
 <h2>SYNOPSIS</h2>
<pre><code>mincreshape [&lt;options&gt;] &lt;infile&gt;.mnc &lt;outfile&gt;.mnc</code></pre><h2>DESCRIPTION</h2>
<p><i>Mincreshape's</i> main job is to chop a hyperslab out of a minc file and put it into a new minc file. &quot;What is a hyperslab?&quot;, you ask. It is simply a multi-dimensional box specified with a starting index (a vector giving a voxel coordinate) and a count vector (a number of voxels along each axis). A single slice out of a volume is a hyperslab (with a count of 1 in the slice direction), a small block pulled out of a large volume is a hyperslab, a single echo volume out of a multi-echo MRI dataset is a hyperslab, one time point out of a dynamic acquisition is a hyperslab - you get the idea. Check out the <b>-start</b>, <b>-count</b> and <b>-dimrange</b> options for more details on how to do this (and look at the examples!). If you are pulling out only one point along a dimension, you have the option of making the dimension disappear, so <i>mincreshape</i> gives you the ability to reduce the dimensionality of a minc file. As well, you aren't constrained to specify a hyperslab that is only within the input file, you can extend beyond the bounds of the dimensions in the input file, and furthermore you can give a count that will flip the data along a dimension.</p>
<p>As if all that is not enough, <i>mincreshape</i> has the ability to re-order dimensions. The most obvious case is converting a transverse image into a coronal image. But you can type a list of dimension names to get an arbitrary order of dimensions.</p>
<p>You want more!?! Okay, okay. <i>Mincreshape</i> makes all of the minc library ICV operations available on the command line. For those who like things defined, an ICV is an image conversion variable (don't ask me why I called it that) which basically lets you tell the data what it's going to look like. In other words, it does a bunch of conversions for you. These conversions include changing type, range and normalization of the voxel values, expanding or contracting images (by voxel duplication or averaging) to give a specified image size, and converting vector images to scalar.</p>
<p>Just so you don't get confused let me tell you clearly here: <i>mincreshape</i> does all of the ICV conversions first and then the hyperslab and dimension re-ordering stuff is applied to the result of that. So if you want to mix them together (like <b>-imgsize</b>, <b>-start</b>, <b>-count</b>), get it clear in your head first.</p>
<p>Okay, hold on to your seat: here's a list of options.</p>
 <h2>OPTIONS</h2>
<p>Note that options can be specified in abbreviated form (as long as they are unique) and can be given anywhere on the command line.</p>
 <h2>General options</h2>
<dl> 
<dt><b>-2</b></dt> 
<dd>Create MINC 2.0 format output files.</dd> 
<dt><b>-clobber</b></dt> 
<dd>Overwrite an existing file.</dd> 
<dt><b>-noclobber</b></dt> 
<dd>Don't overwrite an existing file (default).</dd> 
<dt><b>-verbose</b></dt> 
<dd>Print out progress information for each chunk of data copied (default). A chunk varies in size depending mostly on whether you're re-ordering dimensions or not and how big the internal buffer is allowed to be.</dd> 
<dt><b>-quiet</b></dt> 
<dd>Do not print out progress information.</dd> 
<dt><b>-max_chunk_size_in_kb</b> <i>size</i></dt> 
<dd>Specify the maximum size of the copy buffer (in kbytes). Default is 4096 kbytes (4meg).  </dd>
</dl> <h2>Image conversion options (pixel type and range):</h2>
<p>The default for type, sign and valid range is to use those of the input file. If type is specified, then both sign and valid range are set to the default for that type. If sign is specified, then valid range is set to the default for the type and sign.</p>
<dl> 
<dt><b>-filetype</b></dt> 
<dd>Don't do any type conversion (default).</dd> 
<dt><b>-byte</b></dt> 
<dd>Store output voxels in 8-bit integer format.</dd> 
<dt><b>-short</b></dt> 
<dd>Store output voxels in 16-bit integer format.</dd> 
<dt><b>-int</b></dt> 
<dd>Store output voxels in 32-bit integer format.</dd> 
<dt><b>-long</b></dt> 
<dd>Superseded by <b>-int</b>.</dd> 
<dt><b>-float</b></dt> 
<dd>Store output voxels in 32-bit floating point format.</dd> 
<dt><b>-double</b></dt> 
<dd>Store output voxels in 64-bit floating point format.</dd> 
<dt><b>-signed</b></dt> 
<dd>Write out values as signed integers (default for short and long). Ignored for floating point types.</dd> 
<dt><b>-unsigned</b></dt> 
<dd>Write out values as unsigned integers (default for byte). Ignored for floating point types.</dd> 
<dt><b>-valid_range</b> <i>min max</i></dt> 
<dd>specifies the valid range of output voxel values in their integer representation. Default is the full range for the type and sign. This option is ignored for floating point values.</dd> 
<dt><b>-image_range</b> <i>min max</i></dt> 
<dd>Normalize images to a given minimum and maximum real value (not voxel value).</dd> 
<dt><b>-normalize</b></dt> 
<dd>Normalize images to real minimum and maximum for the entire input file.</dd> 
<dt><b>-nonormalize</b></dt> 
<dd>Do not normalize images (default).</dd> 
<dt><b>-nopixfill</b></dt> 
<dd>Do not convert out-of-range values in input file, just copy them through.</dd> 
<dt><b>-pixfill</b></dt> 
<dd>Replace out-of-range values in input file by the smallest possible value (default).</dd> 
<dt><b>-pixfillvalue</b> <i>value</i></dt> 
<dd>Specify a new pixel value to replace out-of-range values in the input file.  </dd>
</dl> <h2>Image conversion options (dimension direction and size):</h2>
<dl> 
<dt><b>-scalar</b></dt> 
<dd>Convert vector images to scalar images (a vector image is one with <i>vector_dimension</i> as the fastest varying dimension). The vector dimension is removed and values are averaged.</dd> 
<dt><b>-noscalar</b></dt> 
<dd>Do not convert vector images to scalar images (default).</dd> 
<dt><b>+direction</b></dt> 
<dd>Flip images to give positive step value for spatial axes. Note that the flipping of spatial axes only applies to &quot;image dimensions&quot;. These are the two fastest varying (non-vector) dimensions in the file. If you want to flip a non-image dimension, you can convert it to an image dimension with <b>-dimsize</b> <i>dimname</i><b>=-1</b> (the -1 means don't really change the size). Check out the examples.</dd> 
<dt><b>-direction</b></dt> 
<dd>Flip images to give negative step value for spatial axes.</dd> 
<dt><b>-anydirection</b></dt> 
<dd>Don't flip images along spatial axes (default).</dd> 
<dt><b>+xdirection</b></dt> 
<dd>Flip images to give positive xspace:step value (left-to-right).</dd> 
<dt><b>-xdirection</b></dt> 
<dd>Flip images to give negative xspace:step value (right-to-left).</dd> 
<dt><b>-xanydirection</b></dt> 
<dd>Don't flip images along x-axis.</dd> 
<dt><b>+ydirection</b></dt> 
<dd>Flip images to give positive yspace:step value (posterior-to-anterior).</dd> 
<dt><b>-ydirection</b></dt> 
<dd>Flip images to give negative yspace:step value (anterior-to-posterior).</dd> 
<dt><b>-yanydirection</b></dt> 
<dd>Don't flip images along y-axis.</dd> 
<dt><b>+zdirection</b></dt> 
<dd>Flip images to give positive zspace:step value (inferior-to-superior).</dd> 
<dt><b>-zdirection</b></dt> 
<dd>Flip images to give negative zspace:step value (superior-to-inferior).</dd> 
<dt><b>-zanydirection</b></dt> 
<dd>Don't flip images along z-axis.</dd> 
<dt><b>-keepaspect</b></dt> 
<dd>Preserve aspect ratio when resizing images. This means that voxels are replicated (or averaged) the same number of times along each image dimension.</dd> 
<dt><b>-nokeepaspect</b></dt> 
<dd>Do not force preservation of aspect ratio when resizing images (default).</dd> 
<dt><b>-imgsize</b> <i>size</i></dt> 
<dd>Specify the desired image size (used if <b>-rowsize</b> or <b>-colsize</b> not given).</dd> 
<dt><b>-rowsize</b> <i>size</i></dt> 
<dd>Specify the desired number of rows in the image.</dd> 
<dt><b>-colsize</b> <i>size</i></dt> 
<dd>Specify the desired number of columns in the image.</dd> 
<dt><b>-dimsize</b> <i>dimension</i>=<i>size</i></dt> 
<dd>Specify the size of a named dimension (<i>dimension</i>=<i>size</i>). Note that the resizing only applies to &quot;image dimensions&quot; - usually the two fastest-varying (non-vector) dimensions. To do dimension resizing, all fastest-varying dimensions up to the named dimension are turned into image dimensions, and these are then affected by the direction options. The dimension name and size must be in one command-line argument, so if you use spaces (which is okay), remember to use quotes to hide them from the shell.  </dd>
</dl> <h2>Reshaping options:</h2>
<dl> 
<dt><b>-transverse</b></dt> 
<dd>Write out transverse slices.</dd> 
<dt><b>-sagittal</b></dt> 
<dd>Write out sagittal slices.</dd> 
<dt><b>-coronal</b></dt> 
<dd>Write out coronal slices.</dd> 
<dt><b>-dimorder</b> <i>dim1</i>,<i>dim2</i>,<i>dim3</i>,...</dt> 
<dd>Specify dimension order, where <i>dim?</i> are the names of the dimensions. You can give fewer dimensions than exist in the file: they are assumed to be the fastest varying dimensions in the output file (so <b>-transverse</b> is exactly equivalent to <b>-dimorder zspace,yspace,xspace</b>). Again, spaces are allowed between names, but remember to hide them from the shell with quotes.</dd> 
<dt><b>-dimrange</b> <i>dim</i>=<i>start</i>[,<i>count</i>]</dt> 
<dd>Specify the range of dimension subscripts for dimension <i>dim</i>. If <i>count</i> is missing or 0, then it is taken to mean 1, but remove the dimension from the output file (a count of 1 will keep a dimension of size 1). A negative <i>count</i> means flip the data along that dimension - in this case <i>start</i> specifies the highest voxel coordinate for the dimension (<b>-dimrange xspace=3,-3</b> gives a flipped version of <b>-dimrange xspace=1,3</b>). The options <b>-start</b> and <b>-count</b> provide an alternative way to specify the same information.</dd> 
<dt><b>-start</b> <i>coord0</i>,<i>coord1</i>,<i>coord2</i>,...</dt> 
<dd> <p>Specifies the starting corner of the hyperslab (coordinates go from slowest varying dimension to fastest). If fewer coordinates are given than dimensions exist in the file, then they are assumed to apply to the slowest varying dimensions and the remaining coordinates are set to 0. See <b>-dimrange</b> for more details. Both <b>-start</b> and <b>-count</b> give vectors that correspond to input file dimensions after the image conversion (ICV) options have been applied.</p>  </dd> 
<dt><b>-count</b> <i>size0</i>,<i>size1</i>,<i>size2</i>,...</dt> 
<dd>Specifies edge lengths of hyperslab to read (coordinates go from slowest varying dimension to fastest). If fewer sizes are given than dimensions exist in the file, then they are assumed to apply to the slowest varying dimensions and the remaining sizes are set to the full size of the dimension. See <b>-dimrange</b> for more details. Both <b>-start</b> and <b>-count</b> give vectors that correspond to input file dimensions after the image conversion (ICV) options have been applied.  </dd>
</dl> <h2>Missing data options:</h2>
<dl> 
<dt><b>-nofill</b></dt> 
<dd>Use value zero for points outside of the input volume (default).</dd> 
<dt><b>-fill</b></dt> 
<dd>Use a fill value for points outside of input volume (minimum possible value).</dd> 
<dt><b>-fillvalue</b> <i>value</i></dt> 
<dd>Specify a fill value for points outside of the input volume (this is a real value, not a pixel value).  </dd>
</dl> <h2>Generic options for all commands:</h2>
<dl> 
<dt><b>-help</b></dt> 
<dd>Print summary of command-line options and exit.</dd> 
<dt><b>-version</b></dt> 
<dd>Print the program's version number and exit.  </dd>
</dl> <h2>EXAMPLES:</h2>
<p>Assume that we have a volume with dimensions zspace, yspace, xspace (that's transverse) and sizes 128, 256, 256. If we want to get slice 40 out of it (keeping the coordinate information for the zspace dimension), then we can use</p>
<p> <br/> mincreshape original.mnc new.mnc -dimrange zspace=40,1</p>
<p>Alternatively, we could use</p>
<p> <br/> mincreshape original.mnc new.mnc -start 40,0,0 -count 1,256,256</p>
<p>Or simply</p>
<p> <br/> mincreshape original.mnc new.mnc -start 40 -count 1</p>
<p>If we wanted to get rid of the zspace dimension, we could use</p>
<p> <br/> mincreshape original.mnc new.mnc -dimrange zspace=40,0</p>
<p>Let's get a block out of the middle and flip it along xspace:</p>
<p> <br/> mincreshape original.mnc new.mnc \ <br/> -start 40,10,240 -count 1,200,-200</p>
<p>But why restrain outselves? Let's go out of bounds:</p>
<p> <br/> mincreshape original.mnc new.mnc \ <br/> -start 40,-100,340 -count 1,200,-200</p>
<p>If you want a sagittal volume, use this:</p>
<p> <br/> mincreshape original.mnc new.mnc -sagittal</p>
<p>How about some sideways heads - flip x and y. And convert to byte to save space while we're at it:</p>
<p> <br/> mincreshape original.mnc new.mnc -dimorder xspace,yspace -byte</p>
<p>You like to store volumes in x,y,z order (that's z varying fastest! I know some people who do it!)? Okay.</p>
<p> <br/> mincreshape original.mnc new.mnc -dimorder xspace,yspace,zspace</p>
<p>But you're a minimalist (and don't mind taking a chance). Here's the same thing (but it might break for another file):</p>
<p> <br/> mincreshape original.mnc new.mnc -dimorder zspace</p>
<p>Let's make sure that all dimensions have a negative step attribute (see option +direction for some details):</p>
<p> <br/> mincreshape original.mnc new.mnc -direction -dimsize zspace=-1</p>
 <h2>AUTHOR</h2>
<p>Peter Neelin</p>
 <h2>COPYRIGHTS</h2>
<p>Copyright © 1994 by Peter Neelin</p>
 <h2>SEE ALSO</h2>
<p><b>mincresample</b>(1)</p>
