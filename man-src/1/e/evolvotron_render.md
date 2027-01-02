---
title: "evolvotron_render(1)"
name: "evolvotron_render"
section: "1"
letter: "e"
url: "/docs/linux/man/1-evolvotron_render/"
description: "evolvotron_render – Render an evolvotron function tree to an image."
---

<p>evolvotron_render – Render an evolvotron function tree to an image.</p>
 <h2>SYNOPSIS</h2>
<pre><code>evolvotron_render [options] imagefile.[png|ppm]</code></pre><h2>DESCRIPTION</h2>
<p><b>evolvotron_render</b> reads an evolvotron image function from its standard input and renders it to an image in the file specified (suffix determines type, defaults to ppm if not recognised).</p>
<p>Image functions can be obtained by saving them from the evolvotron application, or using evolvotron_mutate.</p>
<p>See the evolvotron manual (accessible from the evolvotron application's Help menu) for more information on image functions.</p>
 <h2>COMMAND-LINE OPTIONS</h2>
<dl> 
<dt><b>-f, --frames</b></dt> 
<dd><i>frames</i> Generates multi-frame animations. .fnnnnnn is inserted into the specified filename (before the filetype suffix, if any). You can use this on functions which weren't evolved in animation mode, but there's no guarantee they have any interesting time/z variation.  </dd> 
<dt><b>-h, --help</b></dt> 
<dd>Display a summary of command-line options and exit.  </dd> 
<dt><b>-j, --jitter</b></dt> 
<dd>Enable sample jittering.  </dd> 
<dt><b>-m, --multisample</b></dt> 
<dd><i>multisample</i> Enables antialiased rendering. This specifies the size of the sub-pixel sampling grid, so 1 provides the default one-sample-per-pixel behaviour, while 4 provides 16 samples per pixel on a 4x4 grid. Unlike the main evolvotron application, there is no upper limit, but of course rendering time increases as the square of this number.  </dd> 
<dt><b>-o, --output</b></dt> 
<dd><i>imagefile.[ppm|png]</i> This option is an alternative to specifying the output filename as a positional argument.  </dd> 
<dt><b>-s, --size</b></dt> 
<dd><i>widthxheight</i> Specify resolution of output image. Defaults to 512x512.  </dd> 
<dt><b>-v, --verbose</b></dt> 
<dd>Verbose mode; useful for monitoring progress of large renders.  </dd>
</dl> <h2>EXAMPLES</h2>
<p>evolvotron_mutate -g | evolvotron_render -s 1024x1024 function.ppm</p>
 <h2>AUTHOR</h2>
<p><b>evolvotron_render</b> was written by Tim Day (www.timday.com) and is released under the conditions of the GNU General Public License. See the file LICENSE supplied with the source code for details.</p>
 <h2>SEE ALSO</h2>
<p>evolvotron(1), evolvotron_mutate(1)</p>
