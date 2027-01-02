---
title: "normal-blending(1)"
name: "normal-blending"
section: "1"
letter: "n"
url: "/docs/linux/man/1-normal-blending/"
description: "normal-blending – filament material tools"
---

<p>normal-blending – filament material tools</p> <h2>DESCRIPTION</h2>
<p>normal-blending is a tool for blending normal maps using Reoriented Normal Mapping Usage:</p>
<dl> 
 
<dd>normal-blending [options] &lt;normal-map&gt; &lt;detail-map&gt; &lt;output-map&gt;</dd>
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
<p><b>--format</b>=<i>[exr</i>|hdr|psd|png|dds], <b>-f</b> [exr|hdr|psd|png|dds]</p>
<dl> 
 
<dd>specify output file format, inferred from file name if omitted</dd>
</dl>
<p><b>--compression</b>=<i>COMPRESSION</i>, <b>-c</b> COMPRESSION</p>
<dl> 
 
<dd>format specific compression:</dd> 
 
<dd>PNG: Ignored Radiance: Ignored Photoshop: 16 (default), 32 OpenEXR: RAW, RLE, ZIPS, ZIP, PIZ (default) DDS: 8, 16 (default), 32</dd>
</dl> <h3>Usage:</h3>
<dl> 
 
<dd>normal-blending [options] &lt;normal-map&gt; &lt;detail-map&gt; &lt;output-map&gt;</dd>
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
<p><b>--format</b>=<i>[exr</i>|hdr|psd|png|dds], <b>-f</b> [exr|hdr|psd|png|dds]</p>
<dl> 
 
<dd>specify output file format, inferred from file name if omitted</dd>
</dl>
<p><b>--compression</b>=<i>COMPRESSION</i>, <b>-c</b> COMPRESSION</p>
<dl> 
 
<dd>format specific compression:</dd> 
 
<dd>PNG: Ignored Radiance: Ignored Photoshop: 16 (default), 32 OpenEXR: RAW, RLE, ZIPS, ZIP, PIZ (default) DDS: 8, 16 (default), 32</dd>
</dl>
