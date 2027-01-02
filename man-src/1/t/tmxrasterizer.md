---
title: "tmxrasterizer(1)"
name: "tmxrasterizer"
section: "1"
letter: "t"
url: "/docs/linux/man/1-tmxrasterizer/"
description: "tmxrasterizer – renders a tile map to an image"
---

<p><b>tmxrasterizer</b> - renders a tile map to an image</p> <h2>SYNOPSIS</h2>
<pre><code>tmxrasterizer [OPTIONS] [INPUT FILE] [OUTPUT FILE]</code></pre><h2>DESCRIPTION</h2>
<p>This application can be used to render maps created by the Tiled Map Editor to an image. This is very helpful for creating small-scale previews, such as mini-maps.</p> <h2>OPTIONS</h2>
<dl> 
<dt><b>-h</b> <b>--help</b></dt> 
<dd>Displays the help</dd> 
<dt><b>-v</b> <b>--version</b></dt> 
<dd>Displays the version</dd> 
<dt><b>-s</b> <b>--scale</b> SIZE</dt> 
<dd>The scale of the output image</dd> 
<dt><b>-t</b> <b>--tilesize</b> SIZE</dt> 
<dd>The requested size in pixels at which a tile is rendered. Overrides the --scale option.</dd> 
<dt><b>--size</b> SIZE</dt> 
<dd>The output image fits within a SIZE x SIZE square. Overrides the --scale and --tilesize options.</dd> 
<dt><b>-a</b> <b>--anti-aliasing</b></dt> 
<dd>Smooth the output image using anti-aliasing</dd> 
<dt><b>--ignore-visibility</b></dt> 
<dd>Ignore all layer visibility flags in the map file and render all layers in the output (default is to omit invisible layers).</dd> 
<dt><b>--hide-layer</b></dt> 
<dd>Specifies a layer to omit from the output image. Can be repeated to hide multiple layers. The layername is case insensitive.</dd>
<dd><i>Example</i>:</dd> 
 
<dd><b>tmxrasterizer</b> --hide-layer collision --hide-layer otherlayer [...]</dd></dl> <h2>AUTHOR</h2>
<p>Vincent Petithory &lt;<i>vincent.petithory@gmail.com</i>&gt;</p> <h2>SEE ALSO</h2>
<p>tiled(1), tmxviewer(1), <i>http://www.mapeditor.org/</i></p>
