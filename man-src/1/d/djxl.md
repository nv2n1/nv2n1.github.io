---
title: "djxl(1)"
name: "djxl"
section: "1"
letter: "d"
url: "/docs/linux/man/1-djxl/"
description: "djxl – manual page for djxl 0.11.2"
---

<p>djxl – decompress JPEG XL images</p> <h2>SYNOPSIS</h2>
<pre><code>djxl [options...] input.jxl [output]</code></pre><h2>DESCRIPTION</h2>
<p>djxl decompresses a JPEG XL image or animation. The output format is determined by the extension of the output file, which can be .png, .jpg, .ppm, .pfm. If the JPEG XL input file contains an animation, multiple output files will be produced, with names of the form &quot;<i>output</i>-<b>framenumber</b>.ext&quot;.</p> <h2>OPTIONS</h2>
<p>-h, --help</p>
<p>Displays the options that djxl supports.</p>
<p>-j, --pixels_to_jpeg</p>
<p>By default, if the input JPEG XL contains a recompressed JPEG file, djxl reconstructs the exact original JPEG file if the output file has the .jpg (or .jpeg) filename extension. This flag causes the decoder to instead decode the image to pixels and encode a new (lossy) JPEG in this case.</p>
<p>-q <i>quality</i>, --jpeg_quality=<i>quality</i></p>
<p>When decoding to .jpg, use this output quality. This option implicitly enables the --pixels_to_jpeg option.</p> <h2>EXAMPLES</h2> <pre># Decompress a JPEG XL file to PNG
$ djxl input.jxl output.png
# Reconstruct a losslessly-recompressed JPEG file
$ djxl lossless-jpeg.jxl reconstructed.jpeg</pre> <h2>SEE ALSO</h2>
<p><b>cjxl</b>(1)</p> <h2>Debian manual</h2>
<p>The following additional man page generate from help2man --help-option=&quot;--quiet --help -v -v&quot; djxl</p> <h2>NAME</h2>
<p>djxl - manual page for djxl 0.11.2</p> <h2>SYNOPSIS</h2>
<p><b>djxl</b> <i>INPUT OUTPUT </i>[<i>OPTIONS</i>...]</p> <h2>DESCRIPTION</h2>
<dl> 
 
<dd>INPUT</dd> 
 
<dd>The compressed input file (JXL). Use '-' for input from stdin.</dd> 
 
<dd>OUTPUT</dd> 
 
<dd>The output format can be PPM, PNM, PFM, PAM, PGX, PNG, APNG, JPEG To extract metadata, use output format EXIF, XMP, or JUMBF. The format is selected based on extension ('filename.png') or can be overwritten by using <b>--output_format</b>. Use '-' for output to stdout (e.g. '- <b>--output_format</b> ppm')</dd>
</dl> <h3>Basic options:</h3>
<p><b>--output_format</b>=<i>OUTPUT_FORMAT_DESC</i></p>
<dl> 
 
<dd>Set the output format. This overrides the output format detected from a potential file extension in the OUTPUT filename.</dd>
</dl>
<p>Must be one of png, apng, jpg, jpeg, npy, pgx, pam, pgm, ppm, pnm, pfm, exr, exif, xmp, xml, jumb, jumbf when converted to lower case.</p>
<p><b>-V</b>, <b>--version</b></p>
<dl> 
 
<dd>Print version number and exit.</dd>
</dl>
<p><b>--quiet</b></p>
<dl> 
 
<dd>Silence output (except for errors).</dd>
</dl>
<p><b>-v</b>, <b>--verbose</b></p>
<dl> 
 
<dd>Verbose output; can be repeated and also applies to help (!).</dd>
</dl> <h3>Advanced options:</h3>
<p><b>--num_threads</b>=<i>N</i></p>
<dl> 
 
<dd>Number of worker threads (<b>-1</b> == use machine default, 0 == do not use multithreading).</dd>
</dl>
<p><b>--bits_per_sample</b>=<i>N</i></p>
<dl> 
 
<dd>Sets the output bit depth. The value 0 (default for PNM) means the original (input) bit depth. The value <b>-1</b> (default for other codecs) means it depends on the output format capabilities and the input bit depth (e.g. decoding a 12-bit image to PNG will produce a 16-bit PNG).</dd>
</dl>
<p><b>--display_nits</b>=<i>N</i></p>
<dl> 
 
<dd>If set to a non-zero value, tone maps the image the given peak display luminance.</dd>
</dl>
<p><b>--color_space</b>=<i>COLORSPACE_DESC</i></p>
<dl> 
 
<dd>Sets the desired output color space of the image. For example:</dd>
</dl>
<p><b>--color_space</b>=<i>RGB_D65_SRG_Per_SRG</i> is sRGB with perceptual rendering intent</p>
<p><b>--color_space</b>=<i>RGB_D65_202_Rel_PeQ</i> is Rec.2100 PQ with relative rendering intent</p>
<p><b>-s</b> 1|2|4|8, <b>--downsampling</b>=<i>1</i>|2|4|8</p>
<dl> 
 
<dd>If the input JXL stream contains hints for target downsampling ratios, only decode what is needed to produce an image intended for this downsampling ratio.</dd>
</dl>
<p><b>--allow_partial_files</b></p>
<dl> 
 
<dd>Allow decoding of truncated files.</dd>
</dl>
<p><b>-j</b>, <b>--pixels_to_jpeg</b></p>
<dl> 
 
<dd>By default, if the input JXL is a recompressed JPEG file, djxl reconstructs that JPEG file. This flag causes the decoder to instead decode to pixels and encode a new (lossy) JPEG.</dd>
</dl>
<p><b>-q</b> N, <b>--jpeg_quality</b>=<i>N</i></p>
<dl> 
 
<dd>Sets the JPEG output quality, default is 95. Setting this option implies <b>--pixels_to_jpeg</b>.</dd>
</dl> <h3>Options for experimentation / benchmarking:</h3>
<p><b>--num_reps</b>=<i>N</i></p>
<dl> 
 
<dd>Sets the number of times to decompress the image. Useful for benchmarking. Default is 1.</dd>
</dl>
<p><b>--disable_output</b></p>
<dl> 
 
<dd>No output file will be written (for benchmarking)</dd>
</dl>
<p><b>--output_extra_channels</b></p>
<dl> 
 
<dd>If set, all extra channels will be written either as part of the main output file (e.g. alpha channel in png) or as separate output files with suffix <b>-ecN</b> in their names. If not set, the (first) alpha channel will only be written when the output format supports alpha channels and all other extra channels won't be decoded. Files are concatenated when outputting to stdout. Only has an effect when decoding to (A)PNG or PPM/PNM/PFM/PAM</dd>
</dl>
<p><b>--output_frames</b></p>
<dl> 
 
<dd>If set, all frames will be written either as part of the main output file if that supports animation, or as separate output files with suffix <b>-N</b> in their names. Files are concatenated when outputting to stdout.</dd>
</dl>
<p><b>--use_sjpeg</b></p>
<dl> 
 
<dd>Use sjpeg instead of libjpeg for JPEG output.</dd>
</dl>
<p><b>--norender_spotcolors</b></p>
<dl> 
 
<dd>Disables rendering of spot colors.</dd>
</dl>
<p><b>--preview_out</b>=<i>FILENAME</i></p>
<dl> 
 
<dd>If specified, writes the preview image to this file.</dd>
</dl>
<p><b>--icc_out</b>=<i>FILENAME</i></p>
<dl> 
 
<dd>If specified, writes the ICC profile of the decoded image to this file.</dd>
</dl>
<p><b>--orig_icc_out</b>=<i>FILENAME</i></p>
<dl> 
 
<dd>If specified, writes the ICC profile of the original image to this file This can be different from the ICC profile of the decoded image if <b>--color_space</b> was specified.</dd>
</dl>
<p><b>--metadata_out</b>=<i>FILENAME</i></p>
<dl> 
 
<dd>If specified, writes metadata info to a JSON file. Used by the conformance test script</dd>
</dl>
<p><b>--background=</b>#NNNNNN</p>
<dl> 
 
<dd>Specifies the background color for the <b>--alpha_blend</b> option. Recognized values are 'black', 'white' (default), or '#NNNNNN'</dd>
</dl>
<p><b>--alpha_blend</b></p>
<dl> 
 
<dd>Blends alpha channel with the color image using background color specified by <b>--background</b> (default is white).</dd>
</dl>
<p><b>--print_read_bytes</b></p>
<dl> 
 
<dd>Print total number of decoded bytes.</dd>
</dl>
<p><b>-h</b>, <b>--help</b></p>
<dl> 
 
<dd>Prints this help message. All options are shown above.</dd>
</dl>
