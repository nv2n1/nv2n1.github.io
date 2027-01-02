---
title: "avifenc(1)"
name: "avifenc"
section: "1"
letter: "a"
url: "/docs/linux/man/1-avifenc/"
description: "avifenc – compress an image file to an AVIF file"
---

<p>avifenc – compress an image file to an AVIF file</p> <h2>SYNOPSIS</h2>
<pre><code>avifenc [options] input.[jpg|jpeg|png|y4m] output.avif</code></pre><h2>DESCRIPTION</h2>
<p><b>avifenc</b> compresses an image file to an AVIF file. Input format can be either JPEG, PNG or YUV4MPEG2 (Y4M).</p> <h2>OPTIONS</h2>
<dl> 
<dt><b>-h</b>, <b>--help</b></dt> 
<dd>Show syntax help.</dd> 
<dt><b>-V</b>, <b>--version</b></dt> 
<dd>Show the version number.</dd>
</dl> <h3>BASIC OPTIONS</h3>
<dl> 
<dt><b>-q</b>, <b>--qcolor</b> <i>Q</i></dt> 
<dd>Quality for color in 0..100 where 100 is lossless.</dd> 
<dt><b>--qalpha</b> <i>Q</i></dt> 
<dd>Quality for alpha in 0..100 where 100 is lossless.</dd> 
<dt><b>-s</b>, <b>--speed</b> <i>S</i></dt> 
<dd>Encoder speed in 0..10 where 0 is the slowest, 10 is the fastest. Or `default' or `d' for codec internal defaults. (Default: 6).</dd>
</dl> <h3>ADVANCED OPTIONS</h3>
<dl> 
<dt><b>-j</b>, <b>--jobs</b> <i>J</i></dt> 
<dd>Number of jobs (worker threads), or `all' to potentially use as many cores as possible. (Default: all).</dd> 
<dt><b>--no-overwrite</b></dt> 
<dd>Never overwrite existing output file.</dd> 
<dt><b>-o</b>, <b>--output</b> <i>FILENAME</i></dt> 
<dd>Instead of using the last filename given as output, use this filename.</dd> 
<dt><b>-l</b>, <b>--lossless</b></dt> 
<dd>Set all defaults to encode losslessly, and emit warnings when settings/input don’t allow for it.</dd> 
<dt><b>-d</b>, <b>--depth</b> <i>D</i>[,<i>EXTENSION</i>]</dt> 
<dd>D is the output bit depth per channel. D must be 8, 10 or 12. (JPEG/PNG only; y4m: D must match the input bit depth, and EXTENSION is unsupported). If specified, EXTENSION adds a hidden encoded image of EXTENSION bit depth in the same file as the primary image to reach 16-bit depth at decoding. See avifSampleTransformRecipe for the supported combinations (8,8 and 12,4 and 12,8).</dd> 
<dt><b>-y</b>, <b>--yuv</b> <i>FORMAT</i></dt> 
<dd>Output format, one of `auto' (default), 444, 422, 420 or 400. Ignored for y4m (y4m format is retained).</dd>
</dl>
<p>For JPEG, auto honors the JPEG’s internal format, if possible. For grayscale PNG, auto defaults to 400.</p><p>For all other cases, auto defaults to 444.</p> <dl> 
<dt><b>-p</b>, <b>--premultiply</b></dt> 
<dd>Premultiply color by the alpha channel and signal this in the AVIF.</dd> 
<dt><b>--sharpyuv</b></dt> 
<dd>Use sharp RGB to YUV420 conversion (if supported). Ignored for y4m or if output is not 420.</dd> 
<dt><b>--stdin</b></dt> 
<dd>Read input from stdin instead of file paths. No other input is allowed. The input format is assumed to be y4m unless –input-format is specified. The output file path must still be provided.</dd> 
<dt><b>--input-format</b></dt> 
<dd>File format of the input data. One of: jpeg/png/y4m/auto. (Default: auto, except for stdin where auto is not supported and the default is y4m).</dd> 
<dt><b>--cicp</b>, <b>--nclx</b> <i>P</i>/<i>T</i>/<i>M</i></dt> 
<dd>Set CICP values (nclx colr box) (3 raw numbers, use <b>-r</b> to set range flag).</dd>
</dl> <ul> <li><i>P</i> = color primaries</li> <li><i>T</i> = transfer characteristics</li> <li><i>M</i> = matrix coefficients Use 2 for any you wish to leave unspecified.</li>
</ul> <dl> 
<dt><b>-r</b>, <b>--range</b> <i>RANGE</i></dt> 
<dd>YUV range, one of `limited' or `l', `full' or `f'. (JPEG/PNG only, default: full; For y4m, range is retained).</dd> 
<dt><b>--target-size</b> <i>S</i></dt> 
<dd>Set target file size in bytes (up to 7 times slower)</dd> 
<dt><b>--progressive</b></dt> 
<dd>Automatically set parameters to encode a simple layered image supporting progressive rendering from a single input frame.</dd> 
<dt><b>--layered</b></dt> 
<dd>Encode a layered AVIF. Each input is encoded as one layer and at most 4 layers can be encoded.</dd> 
<dt><b>-g</b>, <b>--grid</b> <i>MxN</i></dt> 
<dd>Encode a single-image grid AVIF with M cols &amp; N rows. Either supply MxN identical W/H/D images, or a single image that can be evenly split into the MxN grid and follow AVIF grid image restrictions. The grid will adopt the color profile of the first image supplied.</dd> 
<dt><b>-c</b>, <b>--codec</b> <i>C</i></dt> 
<dd>Codec to use.</dd>
</dl>
<p>Possible values depend on the codecs enabled at build time (see <b>--help</b> or <b>--version</b> for the available codecs). Default is auto-selected from the available codecs.</p><dl> 
<dt>Possible values are:</dt> 

</dl>
<ul> <li><b>aom</b></li> <li><b>rav1e</b></li> <li><b>svt</b></li>
</ul> <dl> 
<dt><b>--exif</b> <i>FILENAME</i></dt> 
<dd>Provide an Exif metadata payload to be associated with the primary item (implies --ignore-exif).</dd> 
<dt><b>--xmp</b> <i>FILENAME</i></dt> 
<dd>Provide an XMP metadata payload to be associated with the primary item (implies --ignore-xmp).</dd> 
<dt><b>--icc</b> <i>FILENAME</i></dt> 
<dd>Provide an ICC profile payload to be associated with the primary item (implies --ignore-profile).</dd> 
<dt><b>--timescale</b>, <b>--fps</b> <i>V</i></dt> 
<dd>Timescale for image sequences. If all frames are 1 timescale in length, this is equivalent to frames per second. (Default: 30) If neither duration nor timescale are set, avifenc will attempt to use the framerate stored in a y4m header, if present.</dd> 
<dt><b>-k</b>, <b>--keyframe</b> <i>INTERVAL</i></dt> 
<dd>Maximum keyframe interval for image sequences (any set of <i>INTERVAL</i> consecutive frames will have at least one keyframe). Set to 0 to disable (default).</dd> 
<dt><b>--ignore-exif</b></dt> 
<dd>If the input file contains embedded Exif metadata, ignore it (no-op if absent).</dd> 
<dt><b>--ignore-xmp</b></dt> 
<dd>If the input file contains embedded XMP metadata, ignore it (no-op if absent).</dd> 
<dt><b>--ignore-profile</b>, <b>--ignore-icc</b></dt> 
<dd>If the input file contains an embedded color profile, ignore it (no-op if absent).</dd> 
<dt><b>--ignore-gain-map</b></dt> 
<dd>If the input file contains an embedded gain map, ignore it (no-op if absent).</dd> 
<dt><b>--qgain-map</b> <i>Q</i></dt> 
<dd>Quality for the gain map in 0..100 where 100 is lossless.</dd> 
<dt><b>--pasp</b> <i>H</i>,<i>V</i></dt> 
<dd>Add pasp property (aspect ratio). H=horizontal spacing, V=vertical spacing.</dd> 
<dt><b>--crop</b> <i>CROPX</i>,<i>CROPY</i>,<i>CROPW</i>,<i>CROPH</i></dt> 
<dd>Add clap property (clean aperture), but calculated from a crop rectangle.</dd> 
<dt><b>--clap</b> <i>WN</i>,<i>WD</i>,<i>HN</i>,<i>HD</i>,<i>HON</i>,<i>HOD</i>,<i>VON</i>,<i>VOD</i></dt> 
<dd>Add clap property (clean aperture). Width, Height, HOffset, VOffset (in numerator/denominator pairs).</dd> 
<dt><b>--irot</b> <i>ANGLE</i></dt> 
<dd>Add irot property (rotation) in 0..3. Makes (90 * ANGLE) degree rotation anti-clockwise.</dd> 
<dt><b>--imir</b> <i>AXIS</i></dt> 
<dd>Add imir property (mirroring). 0=top-to-bottom, 1=left-to-right.</dd> 
<dt><b>--clli</b> <i>MaxCLL</i>,<i>MaxPALL</i></dt> 
<dd>Add clli property (content light level information).</dd> 
<dt><b>--repetition-count</b> <i>N</i></dt> 
<dd>Number of times an animated image sequence will be repeated, or `infinite' for infinite repetitions. (Default: infinite).</dd> 
<dt><b>--</b></dt> 
<dd>Signal the end of options. Everything after this is interpreted as file names.</dd>
</dl> <h3>UPDATABLE OPTIONS</h3>
<p>The following options can optionally have a <b>:u</b> (or <b>:update</b>) suffix like <b>-q:u </b><b><i>Q</i></b><b></b>, to apply only to input files appearing after the option:</p>
<dl> 
<dt><b>-q</b>, <b>--qcolor</b> <i>Q</i></dt> 
<dd>Quality for color in 0..100 where 100 is lossless.</dd> 
<dt><b>--qalpha</b> <i>Q</i></dt> 
<dd>Quality for alpha in 0..100 where 100 is lossless.</dd> 
<dt><b>--qgain-map</b> <i>Q</i></dt> 
<dd>Quality for the gain map in 0..100 where 100 is lossless.</dd> 
<dt><b>--tilerowslog2</b> <i>R</i></dt> 
<dd>log2 of number of tile rows in 0..6. (Default: 0). If specified, switch to manual tiling.</dd> 
<dt><b>--tilecolslog2</b> <i>C</i></dt> 
<dd>log2 of number of tile columns in 0..6. (Default: 0). If specified, switch to manual tiling.</dd> 
<dt><b>--autotiling</b></dt> 
<dd>Set --tilerowslog2 and --tilecolslog2 automatically. If specified, switch to automatic tiling. avifenc starts in automatic tiling mode.</dd> 
<dt><b>--scaling-mode</b> <i>N</i>[/<i>D</i>]</dt> 
<dd>Set frame (layer) scaling mode as given fraction. If omitted, the denominator defaults to 1. (Default: 1/1).</dd> 
<dt><b>--duration</b> <i>D</i></dt> 
<dd>Frame durations (in timescales) (default: 1). This option always applies to following inputs with or without the :u suffix.</dd> 
<dt><b>-a</b>, <b>--advanced</b> <i>KEY</i>[=<i>VALUE</i>]</dt> 
<dd>Pass an advanced, codec-specific key/value string pair directly to the codec. avifenc will warn on any not used by the codec.</dd>
</dl> <h3>AOM-SPECIFIC ADVANCED OPTIONS</h3>
<dl> 
<dt>1.</dt> 
<dd><b></b><b><i>&lt;key&gt;</i></b><b>=</b><b><i>&lt;value&gt;</i></b><b></b> applies to both the color (YUV) planes and the alpha plane (if present).</dd> 
<dt>2.</dt> 
<dd><b>color:</b><b><i>&lt;key&gt;</i></b><b>=</b><b><i>&lt;value&gt;</i></b><b></b> or <b>c:</b><b><i>&lt;key&gt;</i></b><b>=</b><b><i>&lt;value&gt;</i></b><b></b> applies only to the color (YUV) planes.</dd> 
<dt>3.</dt> 
<dd><b>alpha:</b><b><i>&lt;key&gt;</i></b><b>=</b><b><i>&lt;value&gt;</i></b><b></b> or <b>a:</b><b><i>&lt;key&gt;</i></b><b>=</b><b><i>&lt;value&gt;</i></b><b></b> applies only to the alpha plane (if present). Since the alpha plane is encoded as a monochrome image, the options that refer to the chroma planes, such as enable-chroma-deltaq=B, should not be used with the alpha plane. In addition, the film grain options are unlikely to make sense for the alpha plane.</dd>
</dl>
<p>When used with libaom 3.0.0 or later, any key-value pairs supported by the aom_codec_set_option() function can be used. When used with libaom 2.0.x or older, the following key-value pairs can be used:</p>
<dl> 
<dt><b>aq-mode=</b><b><i>M</i></b><b></b></dt> 
<dd>Adaptive quantization mode. 0=off (default), 1=variance, 2=complexity, 3=cyclic refresh.</dd> 
<dt><b>cq-level=</b><b><i>Q</i></b><b></b></dt> 
<dd>Constant/Constrained Quality level in 0..63, end-usage must be set to cq or q.</dd> 
<dt><b>enable-chroma-deltaq=</b><b><i>B</i></b><b></b></dt> 
<dd>Enable delta quantization in chroma planes. 0=disable (default), 1=enable.</dd> 
<dt><b>end-usage=</b><b><i>MODE</i></b><b></b></dt> 
<dd>Rate control mode, one of `vbr', `cbr', `cq', or `q'</dd> 
<dt><b>sharpness=</b><b><i>S</i></b><b></b></dt> 
<dd>Bias towards block sharpness in rate-distortion optimization of transform coefficients in 0..7. (Default: 0).</dd> 
<dt><b>tune=</b><b><i>METRIC</i></b><b></b></dt> 
<dd>Tune the encoder for distortion metric, one of `psnr' or `ssim'. (Default: psnr).</dd> 
<dt><b>film-grain-test=</b><b><i>TEST</i></b><b></b></dt> 
<dd>Film grain test vectors in 0..16. 0=none (default), 1=test1, 2=test2, ... 16=test16.</dd> 
<dt><b>film-grain-table=</b><b><i>FILENAME</i></b><b></b></dt> 
<dd>Path to file containing film grain parameters.</dd>
</dl> <h2>EXAMPLES</h2>
<dl> 
<dt>Compress a PNG file to an AVIF file:</dt> 
<dd>$ <b>avifenc input.png output.avif</b></dd>
</dl> <h2>REPORTING BUGS</h2>
<dl> 
<dt>Bugs can be reported on GitHub at:</dt> 
<dd><a href="https://github.com/AOMediaCodec/libavif/issues">https://github.com/AOMediaCodec/libavif/issues</a></dd>
</dl> <h2>SEE ALSO</h2>
<p><b>avifdec</b>(1)</p>
