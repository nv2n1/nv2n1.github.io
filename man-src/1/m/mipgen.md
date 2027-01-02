---
title: "mipgen(1)"
name: "mipgen"
section: "1"
letter: "m"
url: "/docs/linux/man/1-mipgen/"
description: "mipgen – filament material tools"
---

<p>mipgen – filament material tools</p> <h2>DESCRIPTION</h2>
<p>mipgen generates mipmaps for an image down to the 1x1 level.</p>
<p>The &lt;output_pattern&gt; argument is a printf-style pattern. For example, &quot;mip%2d.png&quot; generates mip01.png, mip02.png, etc. Miplevel 0 is not generated since it is the original image.</p>
<p>If the output format is a container format like KTX, then &lt;output_pattern&gt; is simply a filename.</p> <h3>Usage:</h3>
<dl> 
 
<dd>mipgen [options] &lt;input_file&gt; &lt;output_pattern&gt;</dd>
</dl> <h2>OPTIONS</h2>
<p><b>--help</b>, <b>-h</b></p>
<dl> 
 
<dd>print this message</dd>
</dl>
<p><b>--license</b>, <b>-L</b></p>
<dl> 
 
<dd>print copyright and license information</dd>
</dl>
<p><b>--linear</b>, <b>-l</b></p>
<dl> 
 
<dd>assume that image pixels are already linearized</dd>
</dl>
<p><b>--page</b>, <b>-p</b></p>
<dl> 
 
<dd>generate HTML page for review purposes (mipmap.html)</dd>
</dl>
<p><b>--quiet</b>, <b>-q</b></p>
<dl> 
 
<dd>suppress console output from the mipgen tool</dd>
</dl>
<p><b>--grayscale</b>, <b>-g</b></p>
<dl> 
 
<dd>create a single-channel image and do not perform gamma correction</dd>
</dl>
<p><b>--format</b>=<i>[exr</i>|hdr|rgbm|psd|png|dds|ktx], <b>-f</b> [exr|hdr|rgbm|psd|png|dds|ktx]</p>
<dl> 
 
<dd>specify output file format, inferred from output pattern if omitted</dd>
</dl>
<p><b>--kernel</b>=<i>[box</i>|nearest|hermite|gaussian|normals|mitchell|lanczos|min], <b>-k</b> [filter]</p>
<dl> 
 
<dd>specify filter kernel type (defaults to lanczos) the &quot;normals&quot; filter may automatically change the compression scheme</dd>
</dl>
<p><b>--add-alpha</b></p>
<dl> 
 
<dd>if the source image has 3 channels, this adds a fourth channel filled with 1.0</dd>
</dl>
<p><b>--strip-alpha</b></p>
<dl> 
 
<dd>ignore the alpha component of the input image</dd>
</dl>
<p><b>--mip-levels</b>=<i>N</i>, <b>-m</b> N</p>
<dl> 
 
<dd>specifies the number of mip levels to generate if 0 (default), all levels are generated</dd>
</dl>
<p><b>--compression</b>=<i>COMPRESSION</i>, <b>-c</b> COMPRESSION</p>
<dl> 
 
<dd>format specific compression:</dd> 
 
<dd>KTX:</dd> 
 
<dd>astc_[fast|thorough]_[ldr|hdr]_WxH, where WxH is a valid block size s3tc_rgb_dxt1, s3tc_rgba_dxt5 etc_FORMAT_METRIC_EFFORT</dd>
</dl>
<dl> 
<dt>FORMAT is r11, signed_r11, rg11, signed_rg11, rgb8, srgb8, rgb8_alpha</dt> 
<dd>srgb8_alpha, rgba8, or srgb8_alpha8</dd>
<dd>METRIC is rgba, rgbx, rec709, numeric, or normalxyz EFFORT is an integer between 0 and 100</dd> 
 
<dd>PNG: Ignored Radiance: Ignored Photoshop: 16 (default), 32 OpenEXR: RAW, RLE, ZIPS, ZIP, PIZ (default) DDS: 8, 16 (default), 32</dd></dl>
<p><b>--help</b>, <b>-h</b></p>
<dl> 
 
<dd>print this message</dd>
</dl>
<p><b>--license</b>, <b>-L</b></p>
<dl> 
 
<dd>print copyright and license information</dd>
</dl>
<p><b>--linear</b>, <b>-l</b></p>
<dl> 
 
<dd>assume that image pixels are already linearized</dd>
</dl>
<p><b>--page</b>, <b>-p</b></p>
<dl> 
 
<dd>generate HTML page for review purposes (mipmap.html)</dd>
</dl>
<p><b>--quiet</b>, <b>-q</b></p>
<dl> 
 
<dd>suppress console output from the mipgen tool</dd>
</dl>
<p><b>--grayscale</b>, <b>-g</b></p>
<dl> 
 
<dd>create a single-channel image and do not perform gamma correction</dd>
</dl>
<p><b>--format</b>=<i>[exr</i>|hdr|rgbm|psd|png|dds|ktx], <b>-f</b> [exr|hdr|rgbm|psd|png|dds|ktx]</p>
<dl> 
 
<dd>specify output file format, inferred from output pattern if omitted</dd>
</dl>
<p><b>--kernel</b>=<i>[box</i>|nearest|hermite|gaussian|normals|mitchell|lanczos|min], <b>-k</b> [filter]</p>
<dl> 
 
<dd>specify filter kernel type (defaults to lanczos) the &quot;normals&quot; filter may automatically change the compression scheme</dd>
</dl>
<p><b>--add-alpha</b></p>
<dl> 
 
<dd>if the source image has 3 channels, this adds a fourth channel filled with 1.0</dd>
</dl>
<p><b>--strip-alpha</b></p>
<dl> 
 
<dd>ignore the alpha component of the input image</dd>
</dl>
<p><b>--mip-levels</b>=<i>N</i>, <b>-m</b> N</p>
<dl> 
 
<dd>specifies the number of mip levels to generate if 0 (default), all levels are generated</dd>
</dl>
<p><b>--compression</b>=<i>COMPRESSION</i>, <b>-c</b> COMPRESSION</p>
<dl> 
 
<dd>format specific compression:</dd> 
 
<dd>KTX:</dd> 
 
<dd>astc_[fast|thorough]_[ldr|hdr]_WxH, where WxH is a valid block size s3tc_rgb_dxt1, s3tc_rgba_dxt5 etc_FORMAT_METRIC_EFFORT</dd>
</dl>
<dl> 
<dt>FORMAT is r11, signed_r11, rg11, signed_rg11, rgb8, srgb8, rgb8_alpha</dt> 
<dd>srgb8_alpha, rgba8, or srgb8_alpha8</dd>
<dd>METRIC is rgba, rgbx, rec709, numeric, or normalxyz EFFORT is an integer between 0 and 100</dd> 
 
<dd>PNG: Ignored Radiance: Ignored Photoshop: 16 (default), 32 OpenEXR: RAW, RLE, ZIPS, ZIP, PIZ (default) DDS: 8, 16 (default), 32</dd></dl> <h2>EXAMPLES</h2>
<dl> 
 
<dd>mipgen -g --kernel=hermite grassland.png mip_%03d.png mipgen -f ktx --compression=astc_fast_ldr_4x4 grassland.png mips.ktx mipgen -f ktx --compression=etc_rgb_rgba_40 grassland.png mips.ktx</dd>
</dl>
<p>mipgen generates mipmaps for an image down to the 1x1 level.</p>
<p>The &lt;output_pattern&gt; argument is a printf-style pattern. For example, &quot;mip%2d.png&quot; generates mip01.png, mip02.png, etc. Miplevel 0 is not generated since it is the original image.</p>
<p>If the output format is a container format like KTX, then &lt;output_pattern&gt; is simply a filename.</p> <h3>Usage:</h3>
<dl> 
 
<dd>mipgen [options] &lt;input_file&gt; &lt;output_pattern&gt;</dd> 
 
<dd>mipgen -g --kernel=hermite grassland.png mip_%03d.png mipgen -f ktx --compression=astc_fast_ldr_4x4 grassland.png mips.ktx mipgen -f ktx --compression=etc_rgb_rgba_40 grassland.png mips.ktx</dd>
</dl>
