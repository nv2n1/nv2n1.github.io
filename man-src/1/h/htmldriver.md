---
title: "htmldriver(1)"
name: "htmldriver"
section: "1"
letter: "h"
url: "/docs/linux/man/1-htmldriver/"
description: "htmldriver – The HTML driver allows the generation of HTML image maps for area vector data."
---

<h2>HTML DISPLAY DRIVER</h2>
<p><i>HTML display driver</i> to create HTML image maps.</p> <h2>DESCRIPTION</h2>
<p>The HTML driver allows the generation of HTML image maps for area vector data. HTML image maps are used in conjunction with images to provide unique URL targets for different portions of an image. The HTML driver can create both client-side image maps embedded into HTML files, or server-side image maps used by web server software.</p>
<p>Polygons can at most have 100 vertices (this limit imposed by HTML image map formats, see <b>GRASS_RENDER_HTMLMAXPOINTS</b> below.) The driver will attempt to trim polygons that have more that 100 vertices by removing vertices with the least amount of angle to the next vertice. Also, any polygon that is entirely bounded by another polygon will be discarded.</p>
<p>Text written to the driver before polygons are used as the HREF tag for all subsequent polygons written. All polygons that exist in a vector map will have the same HREF tag.</p>
<p>The only GRASS display commands that should be used with this driver are:</p> <ul> <li><i>d.text</i> - pass href information for resulting image maps.</li> <li><i>d.vect</i> - draw polygons from a vector map.</li>
</ul> <h2>USAGE</h2> <h3>Environment variables</h3>
<p>The HTML driver can be enabled by setting <b>GRASS_RENDER_IMMEDIATE</b> variable, eg. <br/>
</p>
<pre>export GRASS_RENDER_IMMEDIATE=html
</pre>
<p>Several environment variables affect the operation of the HTML driver:</p> <ul> <li><b>GRASS_RENDER_WIDTH=xxx</b> <br/> the width of the image map (default is 640).</li> <li><b>GRASS_RENDER_HEIGHT=yyy</b> <br/> the height of the image map (default is 480).</li> <li><b>GRASS_RENDER_HTMLTYPE=type</b> <br/> type of image map to create (default is CLIENT): <br/> <b>CLIENT</b>    Netscape/IE client-side image map (NAME=&quot;map&quot;). <br/> <b>APACHE</b>    Apache/NCSA server-side image map. <br/> <b>RAW</b>         Raw url and polygon vertices (<i>url  x1  y1  x2  y2 </i> <i>.....</i>), suitable for conversion to CERN server format, or any other format with user supplied conversion program.</li> <li><b>GRASS_RENDER_FILE=filename</b> <br/> specifies the resulting file to store the html image map, default is htmlmap. Files without absolute path names are written in the current directory where the driver was started. <br/> <i>Any existing file of the same name is overwritten without</i> <i>warning.</i></li> <li><b>GRASS_RENDER_HTMLMINDIST=n</b> <br/> specifies the minimum distance in pixels that a point must change from the previous point to keep in the list of vertices for a polygon. The default is 2, which means that a point’s x and y difference from the previous point must change by a number of pixels greater than this value. This parameter helps to eliminate closely spaced points.</li> <li><b>GRASS_RENDER_HTMLMINBBOX=n</b> <br/> specifies the minimum bounding box dimensions to record a polygon as a clickable area. The default is 2, which means that a polygon with a bounding box of less than this value is not included. This parameter helps to eliminate polygons than are a point or line.</li> <li><b>GRASS_RENDER_HTMLMAXPOINTS=n</b> <br/> specifies the maximum number of vertices included in a polygon’s clickable area. The default is 99. Some browsers can only accommodate polygons of 100 vertices or less. The HTMLMAP driver automatically ensures that a polygon is closed by making the last point the same as the first point.</li>
</ul> <h3>Example</h3>
<p>Start up the driver <br/>
</p>
<pre>g.region vector=zipcodes_wake
d.mon start=html
</pre>
<p>Display text strings (HREF’s) and polygons <br/>
</p>
<pre>echo &quot;https://en.wikipedia.org/wiki/Raleigh,_North_Carolina&quot; | d.text
d.vect map=zipcodes_wake where=&quot;ZIPNAME = ’RALEIGH’&quot;
echo &quot;https://en.wikipedia.org/wiki/Cary,_North_Carolina&quot; | d.text
d.vect map=zipcodes_wake where=&quot;ZIPNAME = ’CARY’&quot; fill_color=180:200:210
</pre>
<p>Stop the driver once all polygon have been displayed. This will create a file named ’htmlmap’ in your current directory: <br/>
</p>
<pre>d.mon stop=html
</pre>
<p>You will also want to create an image for your image map. Use the PNG driver and other utilities to create .gif or .jpg files. <i>The following example is somewhat out of date and refers to options</i> <i>available in GRASS 5.</i> <br/>
</p>
<pre># using previous GRASS_RENDER_WIDTH &amp; GRASS_RENDER_HEIGHT
d.mon start=png
d.rast map=terrain
d.vect map=area51  fillcolor=white  linecolor=blue
d.vect map=roswell fillcolor=yellow linecolor=blue
d.vect map=states  color=green
d.vect map=roads   color=black
d.mon stop=png
# make the region the same as the newly created cell for ppm export
g.region save=saved.reg
g.region raster=D_cell
r.out.ppm -q input=D_cell output=alien.ppm
# use the netpbm utilities to create a gif (quantize if needed)
ppmquant 128 &lt;alien.ppm |  ppmtogif &gt;alien.gif
# assemble some html with the image and the image map
echo ’&lt;html&gt;&lt;body&gt;&lt;img src=&quot;alien.gif&quot; usemap=&quot;#map&quot;&gt;’ &gt;alien.html
cat htmlmap                                           &gt;&gt;alien.html
echo ’&lt;/body&gt;&lt;/html&gt;’                                 &gt;&gt;alien.html
# don’t forget to reset your region
g.region region=saved.reg
# take a look and test it out
netscape file:`pwd`/alien.html &amp;
</pre> <h2>NOTES</h2>
<p>HTML was adapted from the CELL driver in GRASS 4.3. Point-in-polygon test code was lifted from Randolph Franklin’s web page, see</p> <ul> <li>http://www.ecse.rpi.edu/Homepages/wrf/</li> <li>http://www.ecse.rpi.edu/Homepages/wrf/research/geom/pnpoly.html</li>
</ul> <p>If you create an HTML file with two or more images and image maps, you will need to edit the map names. The HTML driver creates its map with the name map. A small sed script can easily change the map name: <br/>
</p>
<pre>sed -e ’s/NAME=&quot;map&quot;/NAME=&quot;foomap&quot;/’ &lt; htmlmap &gt; foomap.html
</pre> <h2>SEE ALSO</h2>
<p><i></i> <i>Cairo driver,</i> <i>PNG driver,</i> <i>HTML driver,</i> <i>variables</i> <i></i> <br/> <i></i> <i>d.rast,</i> <i>d.vect,</i> <i>d.mon,</i> <i>d.erase,</i> <i>d.redraw</i> <i></i></p> <h2>AUTHOR</h2>
<p>Glynn Clements</p> <h2>SOURCE CODE</h2>
<p>Available at: HTML DISPLAY DRIVER source code (history)</p>
<p>Accessed: Tuesday Sep 08 11:53:12 2026</p>
<p>Main index | Topics index | Keywords index | Graphical index | Full index</p>
<p>© 2003-2026 GRASS Development Team, GRASS 8.5.0 Reference Manual</p>
