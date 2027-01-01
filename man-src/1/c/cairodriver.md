---
title: "cairodriver(1)"
name: "cairodriver"
section: "1"
letter: "c"
url: "/docs/linux/man/1-cairodriver/"
description: "cairodriver – The Cairo driver generates PNG, BMP, PPM, PS, PDF or SVG images by GRASS display commands, using the Cairo graphics library."
---

<h2>Cairo DISPLAY DRIVER</h2>
<p><i>Cairo display driver</i> for bitmap or vector output using the Cairo graphics library.</p> <h2>DESCRIPTION</h2>
<p>The Cairo driver generates PNG, BMP, PPM, PS, PDF or SVG images by GRASS display commands, using the Cairo graphics library. The image format is selected from the extension of the output file. The Cairo driver is used for GRASS display commands by default if available, otherwise <i>PNG driver</i> is used.</p> <h2>USAGE</h2> <h3>Environment variables</h3>
<p>The Cairo driver can be enabled by setting <b>GRASS_RENDER_IMMEDIATE</b> variable, eg. <br/>
</p>
<pre>export GRASS_RENDER_IMMEDIATE=cairo
</pre>
<p>Several environment variables affect the operation of the Cairo driver:</p> <ul> <li><b>GRASS_RENDER_WIDTH=xxx</b> <br/> the width of the image map (default is 640).</li> <li><b>GRASS_RENDER_HEIGHT=yyy</b> <br/> the height of the image map (default is 480).</li> <li><b>GRASS_RENDER_BACKGROUNDCOLOR=RRGGBB</b> <br/> specifies the background color to use in RGB notation (hex or R:G:B values). Named colors are also supported. Default is <b>FFFFFF</b> (white).</li> <li><b>GRASS_RENDER_TRANSPARENT=[TRUE|FALSE]</b> <br/> sets transparent background on (TRUE) or off (FALSE, default).</li> <li><b>GRASS_RENDER_ANTIALIAS</b> <br/> can be <i>default</i>, <i>none</i>, <i>gray</i>, or <i>subpixel</i>, corresponding to cairo_antialias_t</li> <li><b>GRASS_RENDER_FILE=filename</b> <br/> the name and format of the resulting image file, default is map.png. <br/> The image format is determined from the file extension. <br/> Supported bitmap formats:</li>
</ul> <ul> <li><b>.png</b> - Portable Network Graphics (PNG)</li> <li><b>.bmp</b> - Windows Bitmap (BMP, 32-bpp) (these are not readable by some older viewers)</li> <li><b>.ppm</b> - Portable Pixmap (PPM + PGM for alpha channel)</li>
</ul>
<p>Supported vector formats:</p>
<ul> <li><b>.pdf</b> - Portable Document Format (PDF)</li> <li><b>.ps</b> - PostScript (PS)</li> <li><b>.svg</b> - Scalable Vector Graphics (SVG)</li>
</ul>
<p>(Note: Some formats may not be available, depending on your platform and the Cairo library that GRASS was built with.)</p><ul> <li><b>GRASS_RENDER_FILE_READ</b> <br/> if TRUE, the Cairo driver will initialize the image from the contents of GRASS_RENDER_FILE. <br/> (<i>Note: This is only supported for bitmap formats</i>)</li> <li><b>GRASS_RENDER_FILE_MAPPED</b> <br/> if TRUE, the Cairo driver will map GRASS_RENDER_FILE as its framebuffer, rather than using memory. <br/> (<i>Note: This only works with BMP files.</i>)</li> <li><b>GRASS_RENDER_CAIRO_SCREEN</b> <br/> defines Cairo screen</li> <li><b>GRASS_RENDER_CAIRO_VISUAL</b> <br/> defines Cairo visual</li>
</ul> <h2>EXAMPLES</h2> <h3>PNG Example</h3>
<p>Example: using the driver to generate a PNG file (bash-syntax): <br/>
</p>
<pre>export GRASS_RENDER_IMMEDIATE=cairo
export GRASS_RENDER_FILE=nc_spm.png
export GRASS_RENDER_WIDTH=800
export GRASS_RENDER_HEIGHT=800
export GRASS_RENDER_FILE_READ=TRUE
g.region raster=elevation
d.rast map=elevation
d.vect map=streams width=1 color=blue fcolor=aqua type=area,line
d.vect map=roadsmajor width=2
</pre> <h3>PDF Examples</h3>
<p>Example: using the driver to generate a PDF vector file with a vector map (bash-syntax): <br/>
</p>
<pre>export GRASS_RENDER_IMMEDIATE=cairo
export GRASS_RENDER_FILE=nc_spm.pdf
export GRASS_RENDER_WIDTH=800
export GRASS_RENDER_HEIGHT=800
g.region vector=roadsmajor
# activate vector font
d.font Vera
d.vect map=roadsmajor layer=1 display=shape attrcolumn=ROAD_NAME lcolor=0:90:255
</pre>
<p>Example: using the driver to generate a PDF raster file with a raster map (bash-syntax): <br/>
</p>
<pre>export GRASS_RENDER_IMMEDIATE=cairo
export GRASS_RENDER_FILE=nc_spm.pdf
export GRASS_RENDER_WIDTH=800
export GRASS_RENDER_HEIGHT=800
g.region raster=elevation
d.rast map=elevation
</pre> <h3>SVG Example</h3>
<p>Example: using the driver to generate a SVG vector file with a vector map (bash-syntax): <br/>
</p>
<pre>export GRASS_RENDER_IMMEDIATE=cairo
export GRASS_RENDER_FILE=vectormap.svg
g.region vector=roadsmajor
d.vect map=roadsmajor -c
</pre> <h2>NOTES</h2>
<p>The driver is still in development. Enable it by specifying --with-cairo when configuring GRASS. This requires a reasonably recent version of the Cairo libraries and a working pkg-config.</p>
<p>Antialiasing is enabled by default for bitmap formats. There is currently no way of disabling this.</p>
<p>The resolution of the output images is defined by current region extents. Use g.region -p to get the number of rows and cols and use the environment variables to set the image size. If you would like a larger image, multiply both rows and cols by the same whole number to preserve the aspect ratio.</p>
<p>Cairo supports true vector format output whenever possible. However, if the selected format doesn’t support a necessary feature, Cairo may fall back on rendering a bitmap representation of the image wrapped in the selected vector format.</p> <h2>SEE ALSO</h2>
<p><i></i> <i>PNG driver,</i> <i>PS driver,</i> <i>HTML driver,</i> <i>variables</i> <i></i></p>
<p><i></i> <i>d.rast,</i> <i>d.vect,</i> <i>d.mon,</i> <i>d.erase,</i> <i>d.redraw</i> <i></i></p> <h2>AUTHOR</h2>
<p>Lars Ahlzen &lt;<i>lars (at) ahlzen.com</i>&gt; <br/> and the GRASS Development Team.</p> <h2>SOURCE CODE</h2>
<p>Available at: Cairo DISPLAY DRIVER source code (history)</p>
<p>Accessed: Tuesday Sep 08 11:53:13 2026</p>
<p>Main index | Topics index | Keywords index | Graphical index | Full index</p>
<p>© 2003-2026 GRASS Development Team, GRASS 8.5.0 Reference Manual</p>
