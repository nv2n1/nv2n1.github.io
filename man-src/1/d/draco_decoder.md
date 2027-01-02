---
title: "draco_decoder(1)"
name: "draco_decoder"
section: "1"
letter: "d"
url: "/docs/linux/man/1-draco_decoder/"
description: "draco_decoder – decompress 3D geometric meshes and point clouds"
---

<p>draco_decoder – decompress 3D geometric meshes and point clouds</p> <h2>SYNOPSIS</h2>
<table> <tr> <td><code>draco_decoder</code></td> <td><b>-i</b> <b><i>input</i></b> [<b>-o</b> <i>output</i>]</td> </tr>
</table><h2>DESCRIPTION</h2>
<p>Draco is a format for efficient compression of 3D graphics data such as geometric meshes or point clouds. <b>draco_decoder</b> is the decompression tool.</p>
<p>The following options are available:</p>
<dl> 
<dt><b>-i</b> <b><i>input</i></b></dt> 
<dd>input file name in <b>.drc</b> format</dd> 
<dt><b>-o</b> <b><i>output</i></b></dt> 
<dd>output file name</dd>
</dl>
<p>The output format is inferred from the output file extension, and can be either <b>.ply</b> or <b>.obj</b>.</p> <h2>SEE ALSO</h2>
<p><b>draco_encoder</b>(1), <b>draco_transcoder</b>(1)</p>
