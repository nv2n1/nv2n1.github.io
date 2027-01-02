---
title: "cmgen(1)"
name: "cmgen"
section: "1"
letter: "c"
url: "/docs/linux/man/1-cmgen/"
description: "cmgen – filament material tools"
---

<p>cmgen – filament material tools</p> <h2>DESCRIPTION</h2>
<p>cmgen is a command-line tool for generating SH and mipmap levels from an env map. Cubemaps and equirectangular formats are both supported, automatically detected according to the aspect ratio of the source image.</p> <h3>Usages:</h3>
<dl> 
 
<dd>cmgen [options] &lt;input-file&gt; cmgen [options] &lt;uv[N]&gt;</dd>
</dl> <h3>Supported input formats:</h3>
<dl> 
 
<dd>PNG, 8 and 16 bits Radiance (.hdr) Photoshop (.psd), 16 and 32 bits OpenEXR (.exr)</dd>
</dl> <h2>OPTIONS</h2>
<p><b>--help</b>, <b>-h</b></p>
<dl> 
 
<dd>Print this message</dd>
</dl>
<p><b>--license</b></p>
<dl> 
 
<dd>Print copyright and license information</dd>
</dl>
<p><b>--quiet</b>, <b>-q</b></p>
<dl> 
 
<dd>Quiet mode. Suppress all non-error output</dd>
</dl>
<p><b>--type</b>=<i>[cubemap</i>|equirect|octahedron|ktx], <b>-t</b> [cubemap|equirect|octahedron|ktx]</p>
<dl> 
 
<dd>Specify output type (default: cubemap)</dd>
</dl>
<p><b>--format</b>=<i>[exr</i>|hdr|psd|rgbm|rgb32f|png|dds|ktx], <b>-f</b> [exr|hdr|psd|rgbm|rgb32f|png|dds|ktx]</p>
<dl> 
 
<dd>Specify output file format. ktx implies <b>-type</b>=<i>ktx</i>. KTX files are always encoded with 3-channel RGB_10_11_11_REV data</dd>
</dl>
<p><b>--compression</b>=<i>COMPRESSION</i>, <b>-c</b> COMPRESSION</p>
<dl> 
 
<dd>Format specific compression:</dd> 
 
<dd>KTX:</dd> 
 
<dd>astc_[fast|thorough]_[ldr|hdr]_WxH, where WxH is a valid block size s3tc_rgba_dxt5 etc_FORMAT_METRIC_EFFORT</dd> 
 
<dd>FORMAT is rgb8_alpha, srgb8_alpha, rgba8, or srgb8_alpha8 METRIC is rgba, rgbx, rec709, numeric, or normalxyz EFFORT is an integer between 0 and 100</dd> 
 
<dd>PNG: Ignored PNG RGBM: Ignored Radiance: Ignored Photoshop: 16 (default), 32 OpenEXR: RAW, RLE, ZIPS, ZIP, PIZ (default) DDS: 8, 16 (default), 32</dd>
</dl>
<p><b>--size</b>=<i>power-of-two</i>, <b>-s</b> power-of-two</p>
<dl> 
 
<dd>Size of the output cubemaps (base level), 256 by default Also applies to DFG LUT</dd>
</dl>
<p><b>--deploy</b>=<i>dir</i>, <b>-x</b> dir</p>
<dl> 
 
<dd>Generate everything needed for deployment into &lt;dir&gt;</dd>
</dl>
<p><b>--extract</b>=<i>dir</i></p>
<dl> 
 
<dd>Extract faces of the cubemap into &lt;dir&gt;</dd>
</dl>
<p><b>--extract-blur</b>=<i>roughness</i></p>
<dl> 
 
<dd>Blurs the cubemap before saving the faces using the roughness blur</dd>
</dl>
<p><b>--clamp</b></p>
<dl> 
 
<dd>Clamp environment before processing</dd>
</dl>
<p><b>--no-mirror</b></p>
<dl> 
 
<dd>Skip mirroring of generated cubemaps (for assets with mirroring already backed in)</dd>
</dl>
<p><b>--ibl-samples</b>=<i>numSamples</i></p>
<dl> 
 
<dd>Number of samples to use for IBL integrations (default 1024)</dd>
</dl>
<p><b>--ibl-ld</b>=<i>dir</i></p>
<dl> 
 
<dd>Roughness pre-filter into &lt;dir&gt;</dd>
</dl>
<p><b>--sh-shader</b></p>
<dl> 
 
<dd>Generate irradiance SH for shader code</dd>
</dl> <h3>Private use only:</h3>
<p><b>--ibl-dfg</b>=<i>filename</i>.[exr|hdr|psd|png|rgbm|rgb32f|dds|h|hpp|c|cpp|inc|txt]</p>
<dl> 
 
<dd>Compute the IBL DFG LUT</dd>
</dl>
<p><b>--ibl-dfg-multiscatter</b></p>
<dl> 
 
<dd>If <b>--ibl-dfg</b> is set, computes the DFG for multi-scattering GGX</dd>
</dl>
<p><b>--ibl-dfg-cloth</b></p>
<dl> 
 
<dd>If <b>--ibl-dfg</b> is set, adds a 3rd channel to the DFG for cloth shading</dd>
</dl>
<p><b>--ibl-is-mipmap</b>=<i>dir</i></p>
<dl> 
 
<dd>Generate mipmap for pre-filtered importance sampling</dd>
</dl>
<p><b>--ibl-irradiance</b>=<i>dir</i></p>
<dl> 
 
<dd>Diffuse irradiance into &lt;dir&gt;</dd>
</dl>
<p><b>--ibl-no-prefilter</b></p>
<dl> 
 
<dd>Use importance sampling instead of prefiltered importance sampling</dd>
</dl>
<p><b>--ibl-min-lod-size</b></p>
<dl> 
 
<dd>Minimum LOD size [default: 16]</dd>
</dl>
<p><b>--sh</b>=<i>bands</i></p>
<dl> 
 
<dd>SH decomposition of input cubemap</dd>
</dl>
<p><b>--sh-output</b>=<i>filename</i>.[exr|hdr|psd|rgbm|rgb32f|png|dds|txt]</p>
<dl> 
 
<dd>SH output format. The filename extension determines the output format</dd>
</dl>
<p><b>--sh-irradiance</b>, <b>-i</b></p>
<dl> 
 
<dd>Irradiance SH coefficients</dd>
</dl>
<p><b>--sh-window</b>=<i>cutoff</i>|no|auto (default), <b>-w</b> cutoff|no|auto (default)</p>
<dl> 
 
<dd>SH windowing to reduce ringing</dd>
</dl>
<p><b>--debug</b>, <b>-d</b></p>
<dl> 
 
<dd>Generate extra data for debugging</dd>
</dl>
<p>Cubemaps and equirectangular formats are both supported, automatically detected according to the aspect ratio of the source image.</p> <h3>Usages:</h3>
<dl> 
 
<dd>cmgen [options] &lt;input-file&gt; cmgen [options] &lt;uv[N]&gt;</dd>
</dl> <h3>Supported input formats:</h3>
<dl> 
 
<dd>PNG, 8 and 16 bits Radiance (.hdr) Photoshop (.psd), 16 and 32 bits OpenEXR (.exr)</dd>
</dl>
<p><b>--help</b>, <b>-h</b></p>
<dl> 
 
<dd>Print this message</dd>
</dl>
<p><b>--license</b></p>
<dl> 
 
<dd>Print copyright and license information</dd>
</dl>
<p><b>--quiet</b>, <b>-q</b></p>
<dl> 
 
<dd>Quiet mode. Suppress all non-error output</dd>
</dl>
<p><b>--type</b>=<i>[cubemap</i>|equirect|octahedron|ktx], <b>-t</b> [cubemap|equirect|octahedron|ktx]</p>
<dl> 
 
<dd>Specify output type (default: cubemap)</dd>
</dl>
<p><b>--format</b>=<i>[exr</i>|hdr|psd|rgbm|rgb32f|png|dds|ktx], <b>-f</b> [exr|hdr|psd|rgbm|rgb32f|png|dds|ktx]</p>
<dl> 
 
<dd>Specify output file format. ktx implies <b>-type</b>=<i>ktx</i>. KTX files are always encoded with 3-channel RGB_10_11_11_REV data</dd>
</dl>
<p><b>--compression</b>=<i>COMPRESSION</i>, <b>-c</b> COMPRESSION</p>
<dl> 
 
<dd>Format specific compression:</dd> 
 
<dd>KTX:</dd> 
 
<dd>astc_[fast|thorough]_[ldr|hdr]_WxH, where WxH is a valid block size s3tc_rgba_dxt5 etc_FORMAT_METRIC_EFFORT</dd> 
 
<dd>FORMAT is rgb8_alpha, srgb8_alpha, rgba8, or srgb8_alpha8 METRIC is rgba, rgbx, rec709, numeric, or normalxyz EFFORT is an integer between 0 and 100</dd> 
 
<dd>PNG: Ignored PNG RGBM: Ignored Radiance: Ignored Photoshop: 16 (default), 32 OpenEXR: RAW, RLE, ZIPS, ZIP, PIZ (default) DDS: 8, 16 (default), 32</dd>
</dl>
<p><b>--size</b>=<i>power-of-two</i>, <b>-s</b> power-of-two</p>
<dl> 
 
<dd>Size of the output cubemaps (base level), 256 by default Also applies to DFG LUT</dd>
</dl>
<p><b>--deploy</b>=<i>dir</i>, <b>-x</b> dir</p>
<dl> 
 
<dd>Generate everything needed for deployment into &lt;dir&gt;</dd>
</dl>
<p><b>--extract</b>=<i>dir</i></p>
<dl> 
 
<dd>Extract faces of the cubemap into &lt;dir&gt;</dd>
</dl>
<p><b>--extract-blur</b>=<i>roughness</i></p>
<dl> 
 
<dd>Blurs the cubemap before saving the faces using the roughness blur</dd>
</dl>
<p><b>--clamp</b></p>
<dl> 
 
<dd>Clamp environment before processing</dd>
</dl>
<p><b>--no-mirror</b></p>
<dl> 
 
<dd>Skip mirroring of generated cubemaps (for assets with mirroring already backed in)</dd>
</dl>
<p><b>--ibl-samples</b>=<i>numSamples</i></p>
<dl> 
 
<dd>Number of samples to use for IBL integrations (default 1024)</dd>
</dl>
<p><b>--ibl-ld</b>=<i>dir</i></p>
<dl> 
 
<dd>Roughness pre-filter into &lt;dir&gt;</dd>
</dl>
<p><b>--sh-shader</b></p>
<dl> 
 
<dd>Generate irradiance SH for shader code</dd>
</dl> <h3>Private use only:</h3>
<p><b>--ibl-dfg</b>=<i>filename</i>.[exr|hdr|psd|png|rgbm|rgb32f|dds|h|hpp|c|cpp|inc|txt]</p>
<dl> 
 
<dd>Compute the IBL DFG LUT</dd>
</dl>
<p><b>--ibl-dfg-multiscatter</b></p>
<dl> 
 
<dd>If <b>--ibl-dfg</b> is set, computes the DFG for multi-scattering GGX</dd>
</dl>
<p><b>--ibl-dfg-cloth</b></p>
<dl> 
 
<dd>If <b>--ibl-dfg</b> is set, adds a 3rd channel to the DFG for cloth shading</dd>
</dl>
<p><b>--ibl-is-mipmap</b>=<i>dir</i></p>
<dl> 
 
<dd>Generate mipmap for pre-filtered importance sampling</dd>
</dl>
<p><b>--ibl-irradiance</b>=<i>dir</i></p>
<dl> 
 
<dd>Diffuse irradiance into &lt;dir&gt;</dd>
</dl>
<p><b>--ibl-no-prefilter</b></p>
<dl> 
 
<dd>Use importance sampling instead of prefiltered importance sampling</dd>
</dl>
<p><b>--ibl-min-lod-size</b></p>
<dl> 
 
<dd>Minimum LOD size [default: 16]</dd>
</dl>
<p><b>--sh</b>=<i>bands</i></p>
<dl> 
 
<dd>SH decomposition of input cubemap</dd>
</dl>
<p><b>--sh-output</b>=<i>filename</i>.[exr|hdr|psd|rgbm|rgb32f|png|dds|txt]</p>
<dl> 
 
<dd>SH output format. The filename extension determines the output format</dd>
</dl>
<p><b>--sh-irradiance</b>, <b>-i</b></p>
<dl> 
 
<dd>Irradiance SH coefficients</dd>
</dl>
<p><b>--sh-window</b>=<i>cutoff</i>|no|auto (default), <b>-w</b> cutoff|no|auto (default)</p>
<dl> 
 
<dd>SH windowing to reduce ringing</dd>
</dl>
<p><b>--debug</b>, <b>-d</b></p>
<dl> 
 
<dd>Generate extra data for debugging</dd>
</dl>
