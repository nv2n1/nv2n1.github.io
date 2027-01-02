---
title: "hsetroot(1)"
name: "hsetroot"
section: "1"
letter: "h"
url: "/docs/linux/man/1-hsetroot/"
description: "hsetroot – yet another wallpaper application"
---

<p>hsetroot – yet another wallpaper application</p> <h2>SYNOPSIS</h2>
<pre><code>hsetroot [ command1 [ args... ] ] [ command2 [ args... ] ]</code></pre><h2>DESCRIPTION</h2>
<p>hsetroot is a tool which allows you to compose wallpapers (&quot;root pixmaps&quot;) for X. It has a lot of options like rendering gradients, solids, images but it also allows you to perform manipulations on those things, or chain them together.</p> <h2>OPTIONS</h2> <h3>Generic Options:</h3>
<dl> 
<dt><b>-root</b></dt> 
<dd>Treat multiple displays as one big screen (ignore xrandr outputs)</dd> 
<dt><b>-screens</b> &lt;int&gt;</dt> 
<dd>Set a screenmask to use</dd>
</dl> <h3>Gradients:</h3>
<dl> 
<dt><b>-add</b> &lt;color&gt;</dt> 
<dd>Add color to range using distance 1</dd> 
<dt><b>-addd</b> &lt;color&gt; &lt;distance&gt;</dt> 
<dd>Add color to range using custom distance</dd> 
<dt><b>-gradient</b> &lt;angle&gt;</dt> 
<dd>Render gradient using specified angle</dd> 
<dt><b>-clear</b></dt> 
<dd>Clear the color range</dd>
</dl> <h3>Solid:</h3>
<dl> 
<dt><b>-solid</b> &lt;color&gt;</dt> 
<dd>Render a solid using the specified color</dd>
</dl> <h3>Image files:</h3>
<dl> 
<dt><b>-center</b> &lt;image&gt;</dt> 
<dd>Render an image centered on screen</dd> 
<dt><b>-cover</b> &lt;image&gt;</dt> 
<dd>Render an image centered on screen scaled so that all of screen is covered.</dd> 
<dt><b>-tile</b> &lt;image&gt;</dt> 
<dd>Render an image tiled</dd> 
<dt><b>-full</b> &lt;image&gt;</dt> 
<dd>Render an image maximum aspect</dd> 
<dt><b>-extend</b> &lt;image&gt;</dt> 
<dd>Render an image maximum aspect, and copy 1px border taken from the image over the remaining area so that no black borders are shown.</dd> 
<dt><b>-fill</b> &lt;image&gt;</dt> 
<dd>Render an image strechted</dd>
</dl> <h3>Manipulations:</h3>
<dl> 
<dt><b>-tint</b> &lt;color&gt;</dt> 
<dd>Tint the current image</dd> 
<dt><b>-blur</b> &lt;radius&gt;</dt> 
<dd>Blur the current image</dd> 
<dt><b>-sharpen</b> &lt;radius&gt;</dt> 
<dd>Sharpen the current image</dd> 
<dt><b>-contrast</b> &lt;amount&gt;</dt> 
<dd>Adjust contrast of current image</dd> 
<dt><b>-brightness</b> &lt;amount&gt;</dt> 
<dd>Adjust brightness of current image</dd> 
<dt><b>-gamma</b> &lt;amount&gt;</dt> 
<dd>Adjust gamma level of current image</dd> 
<dt><b>-flipv</b></dt> 
<dd>Flip the current image vertically</dd> 
<dt><b>-fliph</b></dt> 
<dd>Flip the current image horizontally</dd> 
<dt><b>-flipd</b></dt> 
<dd>Flip the current image diagonally</dd>
</dl> <h3>Misc:</h3>
<dl> 
<dt><b>-alpha</b> &lt;amount&gt;</dt> 
<dd>Adjust alpha level for colors and images</dd> 
<dt><b>-write</b> &lt;filename&gt;</dt> 
<dd>Write current image to file</dd>
</dl> <h2>AUTHORS</h2>
<p>Hyriand &lt;hyriand@thegraveyard.org</p>
