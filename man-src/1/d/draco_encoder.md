---
title: "draco_encoder(1)"
name: "draco_encoder"
section: "1"
letter: "d"
url: "/docs/linux/man/1-draco_encoder/"
description: "draco_encoder – compress 3D geometric meshes and point clouds"
---

<p>draco_encoder – compress 3D geometric meshes and point clouds</p> <h2>SYNOPSIS</h2>
<table> <tr> <td><code>draco_encoder</code></td> <td><b>-i</b> <b><i>input</i></b> [<b>-o</b> <i>output</i>] [<i>options</i>]</td> </tr>
</table><h2>DESCRIPTION</h2>
<p>Draco is a format for efficient compression of 3D graphics data such as geometric meshes or point clouds. <b>draco_encoder</b> is the compression tool.</p>
<p>The following options are available:</p>
<dl> 
<dt><b>-i</b> <b><i>input</i></b></dt> 
<dd>input file name in <b>.ply</b> or <b>.obj</b> format</dd> 
<dt><b>-o</b> <b><i>output</i></b></dt> 
<dd>output file name</dd> 
<dt><b>-qp</b> <b><i>value</i></b></dt> 
<dd>quantization bits for the position (default: 11)</dd> 
<dt><b>-qt</b> <b><i>value</i></b></dt> 
<dd>quantization bits for the texture coordinates (default: 10)</dd> 
<dt><b>-qn</b> <b><i>value</i></b></dt> 
<dd>quantization bits for the normal vector (default: 8)</dd> 
<dt><b>-qg</b> <b><i>value</i></b></dt> 
<dd>quantization bits for any generic attribute (default: 8)</dd> 
<dt><b>-cl</b> <b><i>value</i></b></dt> 
<dd>compression level from 0 to 10 (default: 7)</dd> 
<dt><b>--skip</b> <b><i>attribute</i></b></dt> 
<dd>skip a given attribute (NORMAL, TEX_COORD, GENERIC)</dd> 
<dt><b>--metadata</b></dt> 
<dd>use metadata to encode extra information in mesh files</dd> 
<dt><b>-point_cloud</b></dt> 
<dd>force the input to be encoded as a point cloud</dd>
</dl>
<p>Negative quantization values will skip the specified attribute</p> <h2>SEE ALSO</h2>
<p><b>draco_decoder</b>(1), <b>draco_transcoder</b>(1)</p>
