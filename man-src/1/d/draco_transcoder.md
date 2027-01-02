---
title: "draco_transcoder(1)"
name: "draco_transcoder"
section: "1"
letter: "d"
url: "/docs/linux/man/1-draco_transcoder/"
description: "draco_transcoder – transcode compressed 3D geometric meshes and point clouds"
---

<p>draco_transcoder – transcode compressed 3D geometric meshes and point clouds</p> <h2>SYNOPSIS</h2>
<table> <tr> <td><code>draco_transcoder</code></td> <td>[<i>options</i>] <b>-i</b> <b><i>input</i></b> <b>-o</b> <b><i>output</i></b></td> </tr>
</table><h2>DESCRIPTION</h2>
<p>Draco is a format for efficient compression of 3D graphics data such as geometric meshes or point clouds. <b>draco_transcoder</b> is the transcoding tool.</p>
<p>The following options are available:</p>
<dl> 
<dt><b>-i</b> <b><i>input</i></b></dt> 
<dd>input file name</dd> 
<dt><b>-o</b> <b><i>output</i></b></dt> 
<dd>output file name</dd> 
<dt><b>-qp</b> <b><i>value</i></b></dt> 
<dd>quantization bits for the position (default: 11)</dd> 
<dt><b>-qt</b> <b><i>value</i></b></dt> 
<dd>quantization bits for the texture coordinates (default: 10)</dd> 
<dt><b>-qn</b> <b><i>value</i></b></dt> 
<dd>quantization bits for the normal vector (default: 8)</dd> 
<dt><b>-qc</b> <b><i>value</i></b></dt> 
<dd>quantization bits for the color attribute (default: 8)</dd> 
<dt><b>-qtg</b> <b><i>value</i></b></dt> 
<dd>quantization bits for the tangent attribute (default: 8)</dd> 
<dt><b>-qw</b> <b><i>value</i></b></dt> 
<dd>quantization bits for the weight attribute (default: 8)</dd> 
<dt><b>-qg</b> <b><i>value</i></b></dt> 
<dd>quantization bits for any generic attribute (default: 8)</dd>
</dl> <h2>SEE ALSO</h2>
<p><b>draco_decoder</b>(1), <b>draco_encoder</b>(1)</p>
