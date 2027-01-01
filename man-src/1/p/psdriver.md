---

title: "psdriver(1)"
name: "psdriver"
section: "1"
letter: "p"
url: "/docs/linux/man/1-psdriver/"
description: "psdriver – The PS driver generates a PostScript file from GRASS display commands."
---

<h2>PostScript DISPLAY DRIVER</h2>
<p><i>PS display driver</i> to create PostScript files.</p> <h2>DESCRIPTION</h2>
<p>The PS driver generates a PostScript file from GRASS display commands.</p> <h2>USAGE</h2> <h3>Environment variables</h3>
<p>The PS driver can be enabled by setting <b>GRASS_RENDER_IMMEDIATE</b> variable, eg. <br/>
</p>
<pre>export GRASS_RENDER_IMMEDIATE=ps
</pre>
<p>Several environment variables affect the operation of the PS driver:</p> <ul> <li><b>GRASS_RENDER_WIDTH=xxx</b> <br/> the width of the image map (default is 640).</li> <li><b>GRASS_RENDER_HEIGHT=yyy</b> <br/> the height of the image map (default is 480).</li> <li><b>GRASS_RENDER_TRUECOLOR=[TRUE|FALSE]</b> <br/> sets true-color support. Default is FALSE.</li> <li><b>GRASS_RENDER_FILE</b> <br/> name of output file. If it ends with &quot;.eps&quot; an EPS file will be created.</li> <li><b>GRASS_RENDER_PS_PAPER</b> <br/> sets the screen dimensions and margins to fit a standard paper size, see also GRASS_RENDER_WIDTH, GRASS_RENDER_HEIGHT.</li> <li><b>GRASS_RENDER_PS_LANDSCAPE</b> <br/> if TRUE, the screen is rotated 90 degrees counter-clockwise so that a &quot;landscape&quot; screen fits better on &quot;portrait&quot; paper.</li> <li><b>GRASS_RENDER_PS_HEADER</b> <br/> if FALSE, the output is appended to any existing file, and no prolog or setup sections are generated.</li> <li><b>GRASS_RENDER_PS_TRAILER</b> <br/> if FALSE, no trailer section is generated.</li>
</ul> <h3>Example</h3>
<pre>export GRASS_RENDER_IMMEDIATE=ps
export GRASS_RENDER_TRUECOLOR=TRUE
g.region raster=elevation
d.rast elevation
d.vect roadsmajor color=red
</pre>
<p>This writes a file named map.ps in your current directory.</p> <h2>NOTES</h2>
<p>The resolution of the output files is defined by current region extents. Use g.region -p to get the number of rows and cols and use the environment variables to set the image size. If you would like a larger image, multiply both rows and cols by the same whole number to preserve the aspect ratio.</p>
<p>GRASS_RENDER_TRUECOLOR requires either PostScript level 2 or level 1 plus the colorimage and setrgbcolor operators (this is the case for colour printers which pre-date level 2 PostScript).</p>
<p>Masked images (d.rast, d.rgb, d.his -n) require PostScript level 3.</p> <h2>SEE ALSO</h2>
<p><i></i> <i>Cairo driver,</i> <i>PNG driver,</i> <i>HTML driver,</i> <i>variables</i> <i></i> <br/> <i></i> <i>d.rast,</i> <i>d.vect,</i> <i>d.mon,</i> <i>d.erase,</i> <i>d.redraw</i> <i></i></p> <h2>AUTHOR</h2>
<p>Glynn Clements, 2007</p> <h2>SOURCE CODE</h2>
<p>Available at: PostScript DISPLAY DRIVER source code (history)</p>
<p>Accessed: Tuesday Sep 08 11:53:12 2026</p>
<p>Main index | Topics index | Keywords index | Graphical index | Full index</p>
<p>© 2003-2026 GRASS Development Team, GRASS 8.5.0 Reference Manual</p>
