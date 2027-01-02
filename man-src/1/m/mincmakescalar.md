---
title: "mincmakescalar(1)"
name: "mincmakescalar"
section: "1"
letter: "m"
url: "/docs/linux/man/1-mincmakescalar/"
description: "mincmakescalar – convert vector minc files to scalar"
---

<p>mincmakescalar – convert vector minc files to scalar</p>
 <h2>SYNOPSIS</h2>
<pre><code>mincmakescalar [&lt;options&gt;] &lt;in&gt;.mnc &lt;out&gt;.mnc</code></pre><h2>DESCRIPTION</h2>
<p><i>Mincmakescalar</i> converts vector minc files to scalar minc files. A vector minc file is one that contains the dimension <i>vector_dimension</i> as the fastest varying dimension of the image data and represents vector data at each voxel such as RGB images or gradient volumes. A scalar minc file does not contain the vector dimension and represents grayscale or intensity data.</p>
<p>A variety of conversion schemes are possible. The simplest is an average of the components of the vector. The magnitude of the vector at each voxel can also be computed. RGB volumes can be converted to greyscale by a standard linear combination. Finally, the user can supply a list of coefficients for a linear combination of vector components.</p>
<p>Some options will require a specific number of components on the input vectors (RGB data should have 3 components and the number of coefficients supplied for the linear combination should match the number of components on the input vectors), but the program will also accept input scalar data and will copy it through without modification.</p>
 <h2>OPTIONS</h2>
<p>Note that options can be specified in abbreviated form (as long as they are unique) and can be given anywhere on the command line.</p>
 <h2>General options</h2>
<dl> 
<dt><b>-2</b></dt> 
<dd>Create a MINC 2.0 format output file.</dd> 
<dt><b>-clobber</b></dt> 
<dd>Overwrite an existing file.</dd> 
<dt><b>-noclobber</b></dt> 
<dd>Don't overwrite an existing file (default).</dd> 
<dt><b>-no_clobber</b></dt> 
<dd>Synonym for <b>-noclobber</b>.</dd> 
<dt><b>-verbose</b></dt> 
<dd>Print out progress information for each chunk of data copied (default).</dd> 
<dt><b>-quiet</b></dt> 
<dd>Do not print out progress information.</dd> 
<dt><b>-buffer_size</b> <i>size</i></dt> 
<dd>Specify the maximum size of the internal buffers (in kbytes). Default is 10 MB.</dd> 
<dt><b>-filetype</b></dt> 
<dd>Create an output file with the same type as the first input file (default).</dd> 
<dt><b>-byte</b></dt> 
<dd>Store output voxels as 8-bit integers.</dd> 
<dt><b>-short</b></dt> 
<dd>Store output voxels as 16-bit integers.</dd> 
<dt><b>-int</b></dt> 
<dd>Store output voxels as 32-bit integers</dd> 
<dt><b>-long</b></dt> 
<dd>Superseded by <b>-int</b>.</dd> 
<dt><b>-float</b></dt> 
<dd>Store output voxels as 32-bit floating point numbers.</dd> 
<dt><b>-double</b></dt> 
<dd>Store output voxels as 64-bit floating point numbers.</dd> 
<dt><b>-signed</b></dt> 
<dd>Create an output file with data stored in a signed type. This only has an effect if the one of the <b>-byte</b>, <b>-short</b> or <b>-int</b> options is specified.</dd> 
<dt><b>-unsigned</b></dt> 
<dd>Create an output file with data stored in an unsigned type. This only has an effect if the one of the <b>-byte</b>, <b>-short</b> or <b>-int</b> options is specified.</dd> 
<dt><b>-valid_range</b> <i>min max</i></dt> 
<dd>Create an output file with integer data stored in the specified restricted range. This only has an effect if the one of the <b>-byte</b>, <b>-short</b> or <b>-int</b> options is specified.  </dd>
</dl> <h2>Conversion options</h2>
<dl> 
<dt><b>-magnitude</b></dt> 
<dd>Compute the magnitude of each vector (default).</dd> 
<dt><b>-average</b></dt> 
<dd>Compute the average of the components of each vector.</dd> 
<dt><b>-rgbtogrey</b></dt> 
<dd>Convert RGB (3-component) files to greyscale using a linear combination with standard set of weighting coefficients.</dd> 
<dt><b>-rgbtogray</b></dt> 
<dd>Synonym for <b>-rgbtogrey</b>.</dd> 
<dt><b>-linear</b> <i>c1,c2,c3,...</i></dt> 
<dd>Compute a linear combination of the components of each vector using the specified coefficients (these weights must be given as a comma or space-separated list of numbers in a single command-line argument). The number of coefficients must match the number of components on the input vectors.  </dd>
</dl> <h2>Generic options for all commands:</h2>
<dl> 
<dt><b>-help</b></dt> 
<dd>Print summary of command-line options and exit.</dd> 
<dt><b>-version</b></dt> 
<dd>Print the program's version number and exit.  </dd>
</dl> <h2>EXAMPLES</h2>
<p>To convert an RGB file to an grayscale file:</p>
<p> <br/> mincmakescalar -rgbtogrey rgb.mnc gray.mnc</p>
<p>To compute the gradient magnitude from a gradient volume</p>
<p> <br/> mincmakescalar -magnitude gradient.mnc magnitude.mnc</p>
<p>To convert an RGB file to a grayscale file using a different set of weighting factors for red, green and blue:</p>
<p> <br/> mincmakescalar -linear '0.2,0.5,0.3' rgb.mnc gray.mnc</p>
 <h2>AUTHOR</h2>
<p>Peter Neelin</p>
 <h2>COPYRIGHTS</h2>
<p>Copyright © 1997 by Peter Neelin</p>
