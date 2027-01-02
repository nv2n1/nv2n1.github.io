---
title: "PTtiff2psd(1)"
name: "pttiff2psd"
section: "1"
letter: "p"
url: "/docs/linux/man/1-pttiff2psd/"
description: "PTtiff2psd – Convert a set of TIFF files into a Photoshop PSD file"
---

<p>PTtiff2psd – Convert a set of TIFF files into a Photoshop PSD file</p> <h2>SYNOPSIS</h2>
<pre><code>PTtiff2psd [options] tiff_file(s)</code></pre><h2>DESCRIPTION</h2>
<p><b>PTtiff2psd</b> is a command-line tool that crops a TIFF image to its bounding rectangle, preserving its original dimensions.</p> <h2>OPTIONS</h2>
<dl> 
<dt><b>-o</b> <i>filename</i></dt> 
<dd>Output filename (defaults to <i>merged.psd</i>).</dd> 
<dt><b>-b</b> <i>blendingmode</i></dt> 
<dd>Specify blending mode for layers (use <b>-h</b> to display them).</dd> 
<dt><b>-s</b></dt> 
<dd>Stack them.</dd> 
<dt><b>-r</b></dt> 
<dd>Reverse layers.</dd> 
<dt><b>-f</b></dt> 
<dd>Force processing (do no stop on warning).</dd> 
<dt><b>-q</b></dt> 
<dd>Quiet run</dd> 
<dt><b>-h</b></dt> 
<dd>Output help summary.</dd>
</dl>
<p>Valid blending modes:</p>
<dl> 
<dt><b>0</b></dt> 
<dd>Normal</dd> 
<dt><b>1</b></dt> 
<dd>Color</dd> 
<dt><b>2</b></dt> 
<dd>Darken</dd> 
<dt><b>3</b></dt> 
<dd>Difference</dd> 
<dt><b>4</b></dt> 
<dd>Dissolve</dd> 
<dt><b>5</b></dt> 
<dd>Hard</dd> 
<dt><b>6</b></dt> 
<dd>Hue</dd> 
<dt><b>7</b></dt> 
<dd>Lighten</dd> 
<dt><b>8</b></dt> 
<dd>Luminosity</dd> 
<dt><b>9</b></dt> 
<dd>Multiply</dd> 
<dt><b>10</b></dt> 
<dd>Overlay</dd> 
<dt><b>11</b></dt> 
<dd>Sof</dd> 
<dt><b>12</b></dt> 
<dd>Saturation</dd> 
<dt><b>13</b></dt> 
<dd>Screen</dd>
</dl> <h2>AUTHORS</h2>
<p>Panorama Tools was originally created by Professor Helmut Dersch, it's now maintained by Bruno Postle &lt;bruno@postle.net&gt;.</p>
<p>PTtiff2psd was written by Daniel M German &lt;dmgerman@uvic.ca&gt;.</p>
<p>This manpage was written by Cyril Brulebois &lt;cyril.brulebois@enst-bretagne.fr&gt; and is licensed under the same terms as the libpano13 package itself.</p>
