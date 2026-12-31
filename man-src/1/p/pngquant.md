---

title: "pngquant(1)"
name: "pngquant"
section: "1"
letter: "p"
url: "/docs/linux/man/1-pngquant/"
description: "pngquant – PNG converter and lossy image compressor"
---

<p><code>pngquant</code> – PNG converter and lossy image compressor</p> <h2>SYNOPSIS</h2>
<table> <tr> <td><code>pngquant</code></td> <td>⟨options⟩ [ncolors] file [<var>file ...</var>]</td> </tr>
</table><table> <tr> <td><code>pngquant</code></td> <td>⟨options⟩ [ncolors] <code>-</code> <code>&lt;</code>file <code>&gt;</code>file</td> </tr>
</table><h2>DESCRIPTION</h2>
<p><code>pngquant</code> converts 32-bit RGBA PNGs to 8-bit (or smaller) RGBA-palette PNGs, optionally using Floyd-Steinberg dithering. The output filename is the same as the input name except that it ends in ‘<code>-fs8.png</code>’ or ‘<code>-or8.png</code>’ (unless the input is stdin, in which case the quantized image will go to stdout). The default behavior if the output file exists is to skip the conversion; use <code>--force</code> to overwrite.</p> <h2>OPTIONS</h2>
<dl> 
<dt><code>-o</code> <var>out.png</var>, <code>--output</code> <var>out.png</var></dt> 
<dd>Writes converted file to the given path. When this option is used only single input file is allowed.</dd> 
<dt><code>--ext</code> <var>new.png</var></dt> 
<dd>File extension (suffix) to use for output files instead of the default ‘<code>-fs8.png</code>’ or ‘<code>-or8.png</code>’.</dd> 
<dt><code>-f</code>, <code>--force</code></dt> 
<dd>Overwrite existing output files. “<code>--ext</code> <var>.png</var> <code>--force</code>” can be used to convert files in place (which is unsafe).</dd> 
<dt><code>--nofs</code>, <code>--ordered</code></dt> 
<dd>Disable Floyd-Steinberg dithering.</dd> 
<dt><code>--floyd</code> [<var>=N</var>]</dt> 
<dd>Set dithering level using fractional number between <code>0</code> (none) and <code>1</code> (full, the default).</dd> 
<dt><code>-s</code> <var>N</var>, <code>--speed</code> <var>N</var></dt> 
<dd><code>1</code> (brute-force) to <code>11</code> (fastest). The default is <code>3</code>. Speed <code>10</code> has 5% lower quality, but is about 8 times faster than the default. Speed 11 disables dithering and lowers compression level.</dd> 
<dt><code>-Q</code> <var>min-max</var>, <code>--quality</code> <var>min-max</var></dt> 
<dd><var>min</var> and <var>max</var> are numbers in range <code>0</code> (worst) to <code>100</code> (perfect), similar to JPEG. <code>pngquant</code> will use the least amount of colors required to meet or exceed the <var>max</var> quality. If conversion results in quality below the <var>min</var> quality the image won't be saved (or if outputting to stdin, 24-bit original will be output) and pngquant will exit with status code <code>99</code>.</dd> 
<dt><code>--skip-if-larger</code></dt> 
<dd>If conversion results in a file larger than the original, the image won't be saved and pngquant will exit with status code <code>98</code>. Additionally, file size gain must be greater than the amount of quality lost. If quality drops by 50%, it will expect 50% file size reduction to consider it worthwhile.</dd> 
<dt><code>--posterize</code> <var>bits</var></dt> 
<dd>Truncate number of least significant bits of color (per channel). Use this when image will be output on low-depth displays (e.g. 16-bit RGB). <code>pngquant</code> will make almost-opaque pixels fully opaque and will reduce amount of semi-transparent colors. When this option is enabled the default filename suffix is ‘<code>-ie-fs8.png</code>’ / ‘<code>-ie-or8.png</code>’.</dd> 
<dt><code>--strip</code></dt> 
<dd>Remove optional chunks (metadata) from PNG files.</dd> 
<dt><code>--transbug</code></dt> 
<dd>Workaround for readers that expect fully transparent color to be the last entry in the palette.</dd> 
<dt><code>-v</code>, <code>--verbose</code></dt> 
<dd>Enable verbose messages showing progress and information about input/output. Opposite is <code>--quiet</code>. Errors are output to stderr regardless of this option.</dd> 
<dt><code>-V</code>, <code>--version</code></dt> 
<dd>Display version on stdout and exit.</dd> 
<dt><code>-h</code>, <code>--help</code></dt> 
<dd>Display help and exit.</dd>
</dl> <h2>EXAMPLE</h2>
<p>Creating a new image with the number of colors reduced to 64:</p>
<p><code>pngquant</code> <code>64 image.png</code></p>
<p>The resulting image will have 64 colors and will be saved as image-fs8.png.</p>
<p>Overwriting image in-place if it can be reduced without too much quality loss:</p>
<p><code>pngquant</code> <code>-f --ext .png --quality 70-95 image.png</code></p> <h2>AUTHOR</h2>
<p><code>pngquant</code> is developed by Kornel Lesinski &lt;<a href="mailto:kornel@pngquant.org">kornel@pngquant.org</a>&gt; based on code by Greg Roelofs &lt;<a href="mailto:newt@pobox.com">newt@pobox.com</a>&gt;.</p>
<p><a href="https://pngquant.org">pngquant homepage</a>.</p>
