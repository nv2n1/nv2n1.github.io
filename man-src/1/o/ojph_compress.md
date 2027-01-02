---
title: "ojph_compress(1)"
name: "ojph_compress"
section: "1"
letter: "o"
url: "/docs/linux/man/1-ojph_compress/"
description: "ojph_compress – This program reads in an image of a certain type and converts it to a HTJ2K (JPH) file. It is part of the OpenJPH library."
---

<p>ojph_compress – This program reads in an image of a certain type and converts it to a HTJ2K (JPH) file. It is part of the OpenJPH library.</p> <h2>DESCRIPTION</h2> <h3>The following arguments are necessary:</h3>
<p><b>-i</b> input file name (either pgm, ppm, pfm, tif(f), or raw(yuv))</p>
<p><b>-o</b> output file name</p> <h3>The following option has a default value (optional):</h3>
<dl> 
<dt><b>-num_decomps</b></dt> 
<dd>(5) number of decompositions</dd> 
<dt><b>-qstep</b></dt> 
<dd>(0.00001...0.5) quantization step size for lossy compression; quantization steps size for all subbands are derived from this value. {The default value for 8bit images is 0.0039}</dd> 
<dt><b>-reversible</b></dt> 
<dd>&lt;true | false&gt; If this is 'false', an irreversible or lossy compression is employed, using the 9/7 wavelet transform; if 'true', a reversible compression is performed, where the 5/3 wavelet is used. Default value is 'false'.</dd>
</dl>
<p><b>-colour_trans</b> &lt;true | false&gt; This option employs a color transform,</p>
<dl> 
 
<dd>to transform RGB color images into the YUV domain. This option should NOT be used with YUV images, because they have already been transformed. If there are three color components that are downsampled by the same amount then this option can be 'true' or 'false'. This option is also available when there are more than three colour components, where it is applied to the first three colour components.</dd>
</dl>
<dl> 
<dt><b>-prog_order</b></dt> 
<dd>(RPCL) is the progression order, and can be one of: LRCP, RLCP, RPCL, PCRL, CPRL.</dd> 
<dt><b>-block_size</b></dt> 
<dd>{x,y} (64,64) where x and y are the height and width of a codeblock. In unix-like environment, { and } must be preceded by a \.</dd> 
<dt><b>-precincts</b></dt> 
<dd>{x,y},{x,y},...,{x,y} where {x,y} is the precinct size starting from the coarsest resolution; the last precinct is repeated for all finer resolutions</dd> 
<dt><b>-tile_offset</b></dt> 
<dd>{x,y} tile offset.</dd> 
<dt><b>-tile_size</b></dt> 
<dd>{x,y} tile width and height.</dd>
</dl>
<p><b>-image_offset</b> {x,y} image offset from origin.</p>
<dl> 
<dt><b>-tileparts</b></dt> 
<dd>(None) employ tilepart divisions at each resolution, indicated by the letter R, and/or component, indicated by the letter C. For both, use &quot;-tileparts RC&quot;.</dd> 
<dt><b>-tlm_marker</b></dt> 
<dd>&lt;true | false&gt; if 'true', a TLM marker is inserted. Default value is false.</dd> 
<dt><b>-profile</b></dt> 
<dd>(None) is the profile, the code will check if the selected options meet the profile. Currently only BROADCAST and IMF are supported. This automatically sets tlm_marker to true and tileparts to C.</dd> 
<dt><b>-com</b></dt> 
<dd>(None) if set, inserts a COM marker with the specified string. If the string has spaces, please use double quotes, as in <b>-com</b> &quot;This is a comment&quot;.</dd>
</dl>
<p>When the input file is a YUV file, these arguments need to be</p>
<dl> 
 
<dd>supplied: <b>-dims</b> {x,y} x is image width, y is height <b>-num_comps</b> number of components <b>-signed</b> a comma-separated list of true or false parameters, one</dd> 
 
<dd>for each component; for example: true,false,false</dd>
</dl>
<p><b>-bit_depth</b> a comma-separated list of bit depth values, one per</p>
<dl> 
 
<dd>component; for example: 12,10,10</dd>
</dl>
<dl> 
<dt><b>-downsamp</b></dt> 
<dd>{x,y},{x,y},...,{x,y} a list of x,y points, one for each component; for example {1,1},{2,2},{2,2}</dd>
</dl>
<p>.pfm files receive special treatment. Currently, lossy compression with these files is not supported, only lossless. When these files are used, the NLT segment marker is automatically inserted into the codestream when needed, as explained shortly. The following arguments can be useful for this file type.</p>
<dl> 
<dt><b>-signed</b></dt> 
<dd>a comma-separated list of true or false parameters, one for each component; for example: true,false,false. If you are sure that all sample values are positive or 0, set the corresponding entry to false; otherwise set it to true. When a component entry is set to true, an NLT segment marker segment is inserted into the codestream. The NLT segment specifies a non-linear transform that changes only negative values, producing better coding efficiency. The NLT segment marker might be less supported in other encoders.</dd>
</dl>
<p><b>-bit_depth</b> a comma-separated list of bit depth values, one per</p>
<dl> 
 
<dd>component; for example: 12,10,10. Floating value numbers are treated as integers, and they are shifted to the right, keeping only the specified number of bits. Up to 32 bits (which is the default) are supported.</dd>
</dl> <h2>AUTHOR</h2>
<p>This manual page was written by Mathieu Malaterre &lt;malat@debian.org&gt; for the Debian GNU/Linux system (but may be used by others).</p>
