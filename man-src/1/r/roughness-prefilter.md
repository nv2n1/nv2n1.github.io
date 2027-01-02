---
title: "roughness-prefilter(1)"
name: "roughness-prefilter"
section: "1"
letter: "r"
url: "/docs/linux/man/1-roughness-prefilter/"
description: "roughness-prefilter – filament material tools"
---

<p>roughness-prefilter – filament material tools</p> <h2>DESCRIPTION</h2>
<p>roughness-prefilter generates pre-filtered roughness maps from normal maps to help mitigate specular aliasing. Usage:</p>
<dl> 
 
<dd>roughness-prefilter [options] &lt;normal-map&gt; &lt;output-roughness-map&gt;</dd>
</dl> <h3>Output note:</h3>
<dl> 
 
<dd>One file will be generated per mip-level. The size of the first level will be the greater of the input normal map and input roughness map.</dd>
</dl> <h3>Supported input formats:</h3>
<dl> 
 
<dd>PNG, 8 and 16 bits Radiance (.hdr) Photoshop (.psd), 16 and 32 bits OpenEXR (.exr)</dd>
</dl> <h2>OPTIONS</h2>
<p><b>--help</b>, <b>-h</b></p>
<dl> 
 
<dd>print this message</dd>
</dl>
<p><b>--license</b></p>
<dl> 
 
<dd>Print copyright and license information</dd>
</dl>
<p><b>--roughness</b>=<i>[0</i>..1], <b>-r</b> [0..1]</p>
<dl> 
 
<dd>desired constant roughness, ignored if <b>--roughness-map</b> is specified</dd>
</dl>
<p><b>--roughness-map=</b>&lt;input-roughness-map&gt;, <b>-m</b> &lt;input-roughness-map&gt;</p>
<dl> 
 
<dd>input roughness map</dd>
</dl>
<p><b>--format</b>=<i>[exr</i>|hdr|psd|png|dds|ktx], <b>-f</b> [exr|hdr|psd|png|dds|ktx]</p>
<dl> 
 
<dd>specify output file format, inferred from file name if omitted</dd>
</dl>
<p><b>--compression</b>=<i>COMPRESSION</i>, <b>-c</b> COMPRESSION</p>
<dl> 
 
<dd>format specific compression:</dd> 
 
<dd>PNG: Ignored Radiance: Ignored Photoshop: 16 (default), 32 OpenEXR: RAW, RLE, ZIPS, ZIP, PIZ (default) DDS: 8, 16 (default), 32</dd>
</dl>
<p><b>--linear</b>, <b>-l</b></p>
<dl> 
 
<dd>force linear output when the PNG format is selected</dd>
</dl>
<p>to help mitigate specular aliasing. Usage:</p>
<dl> 
 
<dd>roughness-prefilter [options] &lt;normal-map&gt; &lt;output-roughness-map&gt;</dd>
</dl> <h3>Output note:</h3>
<dl> 
 
<dd>One file will be generated per mip-level. The size of the first level will be the greater of the input normal map and input roughness map.</dd>
</dl> <h3>Supported input formats:</h3>
<dl> 
 
<dd>PNG, 8 and 16 bits Radiance (.hdr) Photoshop (.psd), 16 and 32 bits OpenEXR (.exr)</dd>
</dl>
<p><b>--help</b>, <b>-h</b></p>
<dl> 
 
<dd>print this message</dd>
</dl>
<p><b>--license</b></p>
<dl> 
 
<dd>Print copyright and license information</dd>
</dl>
<p><b>--roughness</b>=<i>[0</i>..1], <b>-r</b> [0..1]</p>
<dl> 
 
<dd>desired constant roughness, ignored if <b>--roughness-map</b> is specified</dd>
</dl>
<p><b>--roughness-map=</b>&lt;input-roughness-map&gt;, <b>-m</b> &lt;input-roughness-map&gt;</p>
<dl> 
 
<dd>input roughness map</dd>
</dl>
<p><b>--format</b>=<i>[exr</i>|hdr|psd|png|dds|ktx], <b>-f</b> [exr|hdr|psd|png|dds|ktx]</p>
<dl> 
 
<dd>specify output file format, inferred from file name if omitted</dd>
</dl>
<p><b>--compression</b>=<i>COMPRESSION</i>, <b>-c</b> COMPRESSION</p>
<dl> 
 
<dd>format specific compression:</dd> 
 
<dd>PNG: Ignored Radiance: Ignored Photoshop: 16 (default), 32 OpenEXR: RAW, RLE, ZIPS, ZIP, PIZ (default) DDS: 8, 16 (default), 32</dd>
</dl>
<p><b>--linear</b>, <b>-l</b></p>
<dl> 
 
<dd>force linear output when the PNG format is selected</dd>
</dl>
