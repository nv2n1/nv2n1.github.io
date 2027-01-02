---
title: "gifclrmp(1)"
name: "gifclrmp"
section: "1"
letter: "g"
url: "/docs/linux/man/1-gifclrmp/"
description: "gifclrmp – extract colormaps from GIF images"
---

<p>gifclrmp – extract colormaps from GIF images</p> <h2>SYNOPSIS</h2>
<pre><code>gifclrmp [-v] [-s] [-l mapfile] [-t trans] [-g gamma] [-i image] [-h] [gif-file]</code></pre><h2>DESCRIPTION</h2>
<p>A program to modify GIF image colormaps. Any local colormap in a GIF file can be modified at a time, or the global screen one.</p> <h2>OPTIONS</h2>
<p>-v</p>
<p>Verbose mode (show progress). Enables printout of running scan lines.</p>
<p>-s</p>
<p>Select the global screen color map.</p>
<p>-l mapfile</p>
<p>Load color map from this file instead of selected color map.</p>
<p>-t trans</p>
<p>Change color index values. The change is made to both the selected color table and the raster bits of the selected image. A translation file is a list of pairs of `before' and `after' index values. At present, the `before' index values must be in ascending order starting from 0.</p>
<p>-g gamma</p>
<p>Apply gamma correction to selected color map.</p>
<p>-i image</p>
<p>Select the color map of the numbered image.</p>
<p>-h</p>
<p>Print one command line help, similar to Usage above.</p>
<p>If no GIF file is given, gifclip will try to read a GIF file from stdin.</p> <h2>NOTES</h2>
<p>•The default operation is to dump out the selected color map in text format.</p>

<p>•The file to load/dump is simply one color map entry per line. Each such entry line has four integers: &quot;ColorIndex Red Green Blue&quot;, where color index is in ascending order starting from 1.</p> <h2>AUTHOR</h2>
<p>Gershon Elber.</p>
