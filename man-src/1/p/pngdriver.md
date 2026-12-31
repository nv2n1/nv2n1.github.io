---

title: "pngdriver(1)"
name: "pngdriver"
section: "1"
letter: "p"
url: "/docs/linux/man/1-pngdriver/"
description: "pngdriver – The PNG driver generates PNG, PPM, or BMP images from GRASS display commands."
---

<h2>PNG DISPLAY DRIVER</h2>
<p><i>PNG display driver</i> to create PNG, PPM, or BMP images.</p> <h2>DESCRIPTION</h2>
<p>The PNG driver generates PNG, PPM, or BMP images from GRASS display commands. Per default PNG files are written with this driver. This driver is used by default if <i>Cairo</i> <i>driver</i> is not available.</p> <h2>USAGE</h2> <h3>Environment variables</h3>
<p>The PNG driver can be enabled by setting <b>GRASS_RENDER_IMMEDIATE</b> variable, eg. <br/>
</p>
<pre>export GRASS_RENDER_IMMEDIATE=png
</pre>
<p>Several environment variables affect the operation of the PNG driver:</p> <ul> <li><b>GRASS_RENDER_WIDTH=xxx</b> <br/> the width of the image map (default is 640).</li> <li><b>GRASS_RENDER_HEIGHT=yyy</b> <br/> the height of the image map (default is 480).</li> <li><b>GRASS_RENDER_BACKGROUNDCOLOR=RRGGBB</b> <br/> specifies the background color to use in RGB notation (hex or R:G:B values). Named colors are also supported. Default is <b>FFFFFF</b> (white).</li> <li><b>GRASS_RENDER_TRANSPARENT=[TRUE|FALSE]</b> <br/> sets transparent background on (TRUE) or off (FALSE, default).</li> <li><b>GRASS_RENDER_TRUECOLOR=[TRUE|FALSE]</b> <br/> sets true-color support. Default is TRUE.</li> <li><b>GRASS_RENDER_FILE=filename</b> <br/> the filename to put the resulting image in, default is map.png. If you set GRASS_RENDER_FILE to a filename which ends in &quot;.ppm&quot;, a PPM file will be created (with alpha channel stored in a PGM image, if applicable). If you set GRASS_RENDER_FILE to a filename which ends in &quot;.bmp&quot;, a 32-bpp BMP file will be created (these are not readable by some older viewers).</li> <li><b>GRASS_RENDER_FILE_COMPRESSION=[0|1|9]</b> <br/> compression level of PNG files (0 = none, 1 = fastest, 9 = best, default is 6)</li> <li><b>GRASS_RENDER_FILE_READ</b> <br/> if TRUE, the PNG driver will initialize the image from the contents of GRASS_RENDER_FILE.</li> <li><b>GRASS_RENDER_FILE_MAPPED</b> <br/> if TRUE, the PNG driver will map GRASS_RENDER_FILE as its framebuffer, rather than using memory. This only works with BMP files.</li>
</ul> <h3>Example</h3>
<pre>export GRASS_RENDER_IMMEDIATE=png
export GRASS_RENDER_TRUECOLOR=TRUE
g.region raster=elevation
d.rast elevation
d.vect roadsmajor color=red
</pre>
<p>This writes a file named map.png in your current directory.</p> <h2>NOTES</h2>
<p>The PNG driver uses the libpng (see the libpng home page) and zlib (see the zlib home page), all which needs to be installed for the PNG driver to work (it’s worth it).</p>
<p>The resolution of the output images is defined by current region extents. Use g.region -p to get the number of rows and cols and use the environment variables to set the image size. If you would like a larger image, multiply both rows and cols by the same whole number to preserve the aspect ratio.</p>
<p>Further PNG file processing (e.g. quantization to 1 bit for monochrome images) can be done with pnmquant of the netpbm tools.</p> <h2>SEE ALSO</h2>
<p><i></i> <i>Cairo driver,</i> <i>PS driver,</i> <i>HTML driver,</i> <i>variables</i> <i></i> <br/> <i></i> <i>d.rast,</i> <i>d.vect,</i> <i>d.mon,</i> <i>d.erase,</i> <i>d.redraw</i> <i></i></p> <h2>AUTHORS</h2>
<p>Original version: Per Henrik Johansen &lt;<i>phj (at)</i> <i>norgit.no</i>&gt; <br/> Rewritten by: Glynn Clements, 2003</p> <h2>SOURCE CODE</h2>
<p>Available at: PNG DISPLAY DRIVER source code (history)</p>
<p>Accessed: Tuesday Sep 08 11:53:11 2026</p>
<p>Main index | Topics index | Keywords index | Graphical index | Full index</p>
<p>© 2003-2026 GRASS Development Team, GRASS 8.5.0 Reference Manual</p>
