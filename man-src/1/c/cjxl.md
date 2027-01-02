---
title: "cjxl(1)"
name: "cjxl"
section: "1"
letter: "c"
url: "/docs/linux/man/1-cjxl/"
description: "cjxl – manual page for cjxl 0.11.2"
---

<p>cjxl – compress images to JPEG XL</p> <h2>SYNOPSIS</h2>
<pre><code>cjxl [options...] input [output.jxl]</code></pre><h2>DESCRIPTION</h2>
<p>cjxl compresses an image or animation to the JPEG XL format. It is intended to spare users the trouble of determining a set of optimal parameters for each individual image. Instead, for a given target quality, it should provide consistent visual results across various kinds of images. The defaults have been chosen to be sensible, so that the following commands should give satisfactory results in most cases:</p>
 <pre>cjxl input.png output.jxl
cjxl input.jpg output.jxl
cjxl input.gif output.jxl</pre> <h2>OPTIONS</h2>
<p>-h, --help</p>
<p>Displays the options that cjxl supports. On its own, it will only show basic options. It can be combined with -v or -v -v to show increasingly advanced options as well.</p>
<p>-v, --verbose</p>
<p>Increases verbosity. Can be repeated to increase it further, and also applies to --help.</p>
<p>-d <i>distance</i>, --distance=<i>distance</i></p>
<p>The preferred way to specify quality. It is specified in multiples of a just-noticeable difference. That is, -d 0 is mathematically lossless, -d 1 should be visually lossless, and higher distances yield denser and denser files with lower and lower fidelity. Lossy sources such as JPEG and GIF files are compressed losslessly by default, and in the case of JPEG files specifically, the original JPEG can then be reconstructed bit-for-bit. For lossless sources, -d 1 is the default.</p>
<p>-q <i>quality</i>, --quality=<i>quality</i></p>
<p>Alternative way to indicate the desired quality. 100 is lossless and lower values yield smaller files. There is no lower bound to this quality parameter, but positive values should approximately match the quality setting of libjpeg.</p>
<p>-e <i>effort</i>, --effort=<i>effort</i></p>
<p>Controls the amount of effort that goes into producing an “optimal” file in terms of quality/size. That is to say, all other parameters being equal, a higher effort should yield a file that is at least as dense and possibly denser, and with at least as high and possibly higher quality.</p><p>Recognized effort settings, from fastest to slowest, are:</p>

<p>•1 or “lightning”</p>

<p>•2 or “thunder”</p>

<p>•3 or “falcon”</p>

<p>•4 or “cheetah”</p>

<p>•5 or “hare”</p>

<p>•6 or “wombat”</p>

<p>•7 or “squirrel” (default)</p>

<p>•8 or “kitten”</p>

<p>•9 or “tortoise”</p> <h2>EXAMPLES</h2> <pre># Compress a PNG file to a high-quality JPEG XL version.
$ cjxl input.png output.jxl
# Compress it at a slightly lower quality, appropriate for web use.
$ cjxl -d 2 input.png output.jxl
# Compress it losslessly. These are equivalent.
$ cjxl -d 0   input.png lossless.jxl
$ cjxl -q 100 input.png lossless.jxl
# Compress a JPEG file losslessly.
$ cjxl input.jpeg lossless-jpeg.jxl</pre> <h2>SEE ALSO</h2>
<p><b>djxl</b>(1)</p> <h2>Debian manual</h2>
<p>The following additional man page generate from help2man --help-option=&quot;--help --quiet -v -v -v -v&quot; cjxl</p> <h2>NAME</h2>
<p>cjxl - manual page for cjxl 0.11.2</p> <h2>SYNOPSIS</h2>
<p><b>cjxl</b> <i>INPUT OUTPUT </i>[<i>OPTIONS</i>...]</p> <h2>DESCRIPTION</h2>
<dl> 
 
<dd>INPUT</dd> 
 
<dd>the input can be JXL, PPM, PNM, PFM, PAM, PGX, PNG, APNG, GIF, JPEG</dd> 
 
<dd>OUTPUT</dd> 
 
<dd>the compressed JXL output file</dd>
</dl> <h3>Basic options:</h3>
<p><b>-d</b> DISTANCE, <b>--distance</b>=<i>DISTANCE</i></p>
<dl> 
 
<dd>Target visual distance in JND units, lower = higher quality. 0.0 = mathematically lossless. Default for already-lossy input (JPEG/GIF). 1.0 = visually lossless. Default for other input. Recommended range: 0.5 .. 3.0. Allowed range: 0.0 ... 25.0. Mutually exclusive with <b>--quality</b>.</dd>
</dl>
<p><b>-q</b> QUALITY, <b>--quality</b>=<i>QUALITY</i></p>
<dl> 
 
<dd>Quality setting, higher value = higher quality. This is internally mapped to <b>--distance</b>. 100 = mathematically lossless. 90 = visually lossless. Quality values roughly match libjpeg quality. Recommended range: 68 .. 96. Allowed range: 0 .. 100. Mutually exclusive with <b>--distance</b>.</dd>
</dl>
<p><b>-e</b> EFFORT, <b>--effort</b>=<i>EFFORT</i></p>
<dl> 
 
<dd>Encoder effort setting. Range: 1 .. 10. Default: 7. Higher numbers allow more computation at the expense of time. For lossless, generally it will produce smaller files. For lossy, higher effort should more accurately reach the target quality.</dd>
</dl>
<p><b>-V</b>, <b>--version</b></p>
<dl> 
 
<dd>Print encoder library version number and exit.</dd>
</dl>
<p><b>--quiet</b></p>
<dl> 
 
<dd>Be more silent</dd>
</dl>
<p><b>-v</b>, <b>--verbose</b></p>
<dl> 
 
<dd>Verbose output; can be repeated and also applies to help (!).</dd>
</dl> <h3>Advanced options:</h3>
<p><b>-a</b> A_DISTANCE, <b>--alpha_distance</b>=<i>A_DISTANCE</i></p>
<dl> 
 
<dd>Target visual distance for the alpha channel, lower = higher quality. 0.0 = mathematically lossless. 1.0 = visually lossless. Default is 0. Recommended range: 0.5 .. 3.0. Allowed range: 0.0 ... 25.0.</dd>
</dl>
<p><b>-p</b>, <b>--progressive</b></p>
<dl> 
 
<dd>Enable (more) progressive/responsive decoding.</dd>
</dl>
<p><b>--group_order</b>=<i>0</i>|1</p>
<dl> 
 
<dd>Order in which 256x256 groups are stored in the codestream for progressive rendering. 0 = scanline order, 1 = center-first order. Default: 0.</dd>
</dl>
<p><b>--container</b>=<i>0</i>|1</p>
<dl> 
 
<dd>0 = Avoid the container format unless it is needed (default) 1 = Force using the container format even if it is not needed.</dd>
</dl>
<p><b>--compress_boxes</b>=<i>0</i>|1</p>
<dl> 
 
<dd>Disable/enable Brotli compression for metadata boxes. Default is 1 (enabled).</dd>
</dl>
<p><b>--brotli_effort</b>=<i>B_EFFORT</i></p>
<dl> 
 
<dd>Brotli effort setting. Range: 0 .. 11. Default: 9. Higher number is more effort (slower).</dd>
</dl>
<p><b>-m</b> 0|1, <b>--modular</b>=<i>0</i>|1</p>
<dl> 
 
<dd>Use modular mode (default = encoder chooses, 0 = enforce VarDCT, 1 = enforce modular mode).</dd>
</dl>
<p><b>-j</b> 0|1, <b>--lossless_jpeg</b>=<i>0</i>|1</p>
<dl> 
 
<dd>If the input is JPEG, losslessly transcode JPEG, rather than using reencode pixels. Default is 1 (losslessly transcode)</dd>
</dl>
<p><b>--num_threads</b>=<i>N</i></p>
<dl> 
 
<dd>Number of worker threads (<b>-1</b> == use machine default, 0 == do not use multithreading).</dd>
</dl>
<p><b>--photon_noise_iso</b>=<i>ISO_FILM_SPEED</i></p>
<dl> 
 
<dd>Adds noise to the image emulating photographic film or sensor noise. Higher number = grainier image, e.g. 100 gives a low amount of noise, 3200 gives a lot of noise. Default is 0.</dd>
</dl>
<p><b>--intensity_target</b>=<i>N</i></p>
<dl> 
 
<dd>Upper bound on the intensity level present in the image, in nits. Default is 0, which means 'choose a sensible default value based on the color encoding.</dd>
</dl>
<p><b>-x</b> key=value, <b>--dec-hints</b>=<i>key=value</i></p>
<dl> 
 
<dd>This is useful for 'raw' formats like PPM that cannot store colorspace information and metadata, or to strip or modify metadata in formats that do. The key 'color_space' indicates an enumerated ColorEncoding, for example:</dd>
</dl>
<p><b>-x</b> color_space=RGB_D65_SRG_Per_SRG is sRGB with perceptual rendering intent</p>
<p><b>-x</b> color_space=RGB_D65_202_Rel_PeQ is Rec.2100 PQ with relative rendering intent</p>
<dl> 
 
<dd>Shorthands: sRGB, DisplayP3, Rec2100PQ, Rec2100HLG The key 'icc_pathname' refers to a binary file containing an ICC profile. The keys 'exif', 'xmp', and 'jumbf' refer to a binary file containing metadata; existing metadata of the same type will be overwritten. Specific metadata can be stripped using e.g. <b>-x</b> strip=exif. Stripping metadata when losslessly recompression JPEGs only works without reconstruction, hence `--allow_jpeg_reconstruction=0` must be passed in this case.</dd>
</dl> <h3>Expert options:</h3>
<p><b>--allow_jpeg_reconstruction</b>=<i>0</i>|1</p>
<dl> 
 
<dd>If <b>--lossless_jpeg</b>=<i>1</i>, store JPEG reconstruction metadata in the JPEG XL container. This allows reconstruction of the JPEG codestream. Default: 1.</dd>
</dl>
<p><b>--codestream_level</b>=<i>K</i></p>
<dl> 
 
<dd>The codestream level. Either `-1`, `5` or `10`.</dd>
</dl>
<p><b>--faster_decoding</b>=<i>0</i>|1|2|3|4</p>
<dl> 
 
<dd>0 = default, higher values improve decode speed at the expense of quality or density.</dd>
</dl>
<p><b>--premultiply</b>=<i>-1</i>|0|1</p>
<dl> 
 
<dd>Force premultiplied (associated) alpha.</dd>
</dl>
<p><b>--keep_invisible</b>=<i>0</i>|1</p>
<dl> 
 
<dd>disable/enable preserving color of invisible pixels (default: 1 if lossless, 0 if lossy).</dd>
</dl>
<p><b>--center_x</b>=<i>-1</i>..XSIZE</p>
<dl> 
 
<dd>Determines the horizontal position of center for the center-first group order. Default <b>-1</b> means 'middle of the image', values [0..xsize) set this to a particular coordinate.</dd>
</dl>
<p><b>--center_y</b>=<i>-1</i>..YSIZE</p>
<dl> 
 
<dd>Determines the vertical position of center for the center-first group order. Default <b>-1</b> means 'middle of the image', values [0..ysize) set this to a particular coordinate.</dd>
</dl>
<p><b>--progressive_ac</b></p>
<dl> 
 
<dd>Use the progressive mode for AC.</dd>
</dl>
<p><b>--qprogressive_ac</b></p>
<dl> 
 
<dd>Use the progressive mode for AC with shift quantization.</dd>
</dl>
<p><b>--progressive_dc</b>=<i>num_dc_frames</i></p>
<dl> 
 
<dd>Progressive-DC setting. Valid values are: <b>-1</b>, 0, 1, 2.</dd>
</dl>
<p><b>--resampling</b>=<i>-1</i>|1|2|4|8</p>
<dl> 
 
<dd>Resampling for color channels. Default of <b>-1</b> applies resampling only for very low quality. 1 = downsampling (1x1), 2 = 2x2 downsampling, 4 = 4x4 downsampling, 8 = 8x8 downsampling.</dd>
</dl>
<p><b>--ec_resampling</b>=<i>-1</i>|1|2|4|8</p>
<dl> 
 
<dd>Resampling for extra channels. Same as <b>--resampling</b> but for extra channels like alpha.</dd>
</dl>
<p><b>--already_downsampled</b></p>
<dl> 
 
<dd>Do not downsample before encoding, but still signal that the decoder should upsample.</dd>
</dl>
<p><b>--upsampling_mode</b>=<i>-1</i>|0|1</p>
<dl> 
 
<dd>Upsampling mode the decoder should use. Mostly useful in combination with <b>--already_downsampled</b>. Value <b>-1</b> means default (non-separable upsampling), 0 means nearest neighbor (useful for pixel art)</dd>
</dl>
<p><b>--epf</b>=<i>-1</i>|0|1|2|3</p>
<dl> 
 
<dd>Edge preserving filter level, 0-3. Default <b>-1</b> means encoder chooses, 0-3 set a strength.</dd>
</dl>
<p><b>--gaborish</b>=<i>0</i>|1</p>
<dl> 
 
<dd>Force disable/enable the gaborish filter. Default is 'encoder chooses'</dd>
</dl>
<p><b>--override_bitdepth</b>=<i>BITDEPTH</i></p>
<dl> 
 
<dd>Default is zero (use the input image bit depth); if nonzero, override the bit depth</dd>
</dl> <h3>Options for experimentation / benchmarking:</h3>
<p><b>--noise</b>=<i>0</i>|1</p>
<dl> 
 
<dd>Force disable/enable adaptive noise generation (experimental). Default is 'encoder chooses'</dd>
</dl>
<p><b>--jpeg_reconstruction_cfl</b>=<i>0</i>|1</p>
<dl> 
 
<dd>Enable/disable chroma-from-luma (CFL) for lossless JPEG reconstruction.</dd>
</dl>
<p><b>--num_reps</b>=<i>N</i></p>
<dl> 
 
<dd>How many times to compress. (For benchmarking).</dd>
</dl>
<p><b>--streaming_input</b></p>
<dl> 
 
<dd>Enable streaming processing of the input file (works only for PPM and PGM input files).</dd>
</dl>
<p><b>--streaming_output</b></p>
<dl> 
 
<dd>Enable incremental writing of the output file.</dd>
</dl>
<p><b>--disable_output</b></p>
<dl> 
 
<dd>No output file will be written (for benchmarking)</dd>
</dl>
<p><b>--dots</b>=<i>0</i>|1</p>
<dl> 
 
<dd>Force disable/enable dots generation. (not provided = default, 0 = disable, 1 = enable).</dd>
</dl>
<p><b>--patches</b>=<i>0</i>|1</p>
<dl> 
 
<dd>Force disable/enable patches generation. (not provided = default, 0 = disable, 1 = enable).</dd>
</dl>
<p><b>--frame_indexing</b>=<i>INDICES</i></p>
<dl> 
 
<dd>INDICES is of the form '^(0*|1[01]*)'. The i-th position indicates whether the i-th frame will be indexed in the frame index box.</dd>
</dl>
<p><b>--allow_expert_options</b></p>
<dl> 
 
<dd>Allow specifying advanced options; this allows setting effort to 11, for somewhat better lossless compression at the cost of a massive speed hit.</dd>
</dl>
<p><b>--disable_perceptual_optimizations</b></p>
<dl> 
 
<dd>Disable perceptual optimizations</dd>
</dl> <h3>Modular mode options:</h3>
<p><b>-I</b> PERCENT, <b>--iterations</b>=<i>PERCENT</i></p>
<dl> 
 
<dd>Percentage of pixels used to learn MA trees. Higher values use more encoder memory and can result in better compression. Default of <b>-1</b> means the encoder chooses. Zero means no MA trees are used.</dd>
</dl>
<p><b>-C</b> K, <b>--modular_colorspace</b>=<i>K</i></p>
<dl> 
 
<dd>Color transform: <b>-1</b> = default (try several per group, depending on effort), 0 = RGB (none), 1-41 = fixed RCT (6 = YCoCg).</dd>
</dl>
<p><b>-g</b> K, <b>--modular_group_size</b>=<i>K</i></p>
<dl> 
 
<dd>Group size: <b>-1</b> = default (let the encoder choose), 0 = 128x128, 1 = 256x256, 2 = 512x512, 3 = 1024x1024.</dd>
</dl>
<p><b>-P</b> K, <b>--modular_predictor</b>=<i>K</i></p>
<dl> 
 
<dd>Predictor(s) to use: 0=zero, 1=left, 2=top, 3=avg0, 4=select, 5=gradient, 6=weighted, 7=topright, 8=topleft, 9=leftleft, 10=avg1, 11=avg2, 12=avg3, 13=toptop predictive average, 14=mix 5 and 6, 15=mix everything. Default is 14 at effort &lt; 9 and 15 at effort 9-10.</dd>
</dl>
<p><b>-E</b> K, <b>--modular_nb_prev_channels</b>=<i>K</i></p>
<dl> 
 
<dd>Number of extra (previous-channel) MA tree properties to use.</dd>
</dl>
<p><b>--modular_palette_colors</b>=<i>K</i></p>
<dl> 
 
<dd>Use palette if number of colors is smaller than or equal to this.</dd>
</dl>
<p><b>--modular_lossy_palette</b></p>
<dl> 
 
<dd>Use delta palette in a lossy way; it is recommended to also set <b>--modular_palette_colors</b>=<i>0</i> with this option to use the default palette only.</dd>
</dl>
<p><b>-X</b> PERCENT, <b>--pre-compact</b>=<i>PERCENT</i></p>
<dl> 
 
<dd>Use global channel palette if the number of sample values is smaller than this percentage of the nominal range.</dd>
</dl>
<p><b>-Y</b> PERCENT, <b>--post-compact</b>=<i>PERCENT</i></p>
<dl> 
 
<dd>Use local (per-group) channel palette if the number of sample values is smaller than this percentage of the nominal range.</dd>
</dl>
<p><b>-R</b> K, <b>--responsive</b>=<i>K</i></p>
<dl> 
 
<dd>Do the Squeeze transform, 0=false, 1=true (default: 1 if lossy, 0 if lossless)</dd>
</dl>
<p><b>-h</b>, <b>--help</b></p>
<dl> 
 
<dd>Prints this help message. All options are shown above.</dd>
</dl>
