---
title: "g.gui.animation(1)"
name: "g-gui-animation"
section: "1"
letter: "g"
url: "/docs/linux/man/1-g-gui-animation/"
description: "g.gui.animation – Tool for animating a series of raster and vector maps or a space time raster or vector dataset."
---

<p><i></i><b>g.gui.animation</b> - Tool for animating a series of raster and vector maps or a space time raster or vector dataset.</p> <h2>KEYWORDS</h2>
<p>general, GUI, display, animation</p> <h2>SYNOPSIS</h2>
<p>g.gui.animation g.gui.animation --help g.gui.animation [raster=name[,name,...]] [vector=name[,name,...]] [strds=name] [stvds=name] [--help] [--verbose] [--quiet] [--ui]</p><h3>Flags:</h3><dl> 
<dt><b>--help</b></dt> 
<dd>Print usage summary</dd> 
<dt><b>--verbose</b></dt> 
<dd>Verbose module output</dd> 
<dt><b>--quiet</b></dt> 
<dd>Quiet module output</dd> 
<dt><b>--ui</b></dt> 
<dd>Force launching GUI dialog</dd>
</dl><h3>Parameters:</h3><dl> 
<dt><b>raster</b>=<i>name[,</i><i>name</i>,...]</dt> 
<dd>Raster maps to animate</dd> 
<dt><b>vector</b>=<i>name[,</i><i>name</i>,...]</dt> 
<dd>Vector maps to animate <br/> Or data source(s) for direct OGR access</dd> 
<dt><b>strds</b>=<i>name</i></dt> 
<dd>Space time raster dataset to animate</dd> 
<dt><b>stvds</b>=<i>name</i></dt> 
<dd>Space time vector dataset to animate</dd>
</dl><h2>DESCRIPTION</h2>
<p>The <b>Animation Tool</b> is a <i>wxGUI</i> component for animating series of GRASS raster or vector maps or space time datasets (created by t.* modules).</p>
<p>Animation Tool allows you to:</p> <ul> <li>display up to 4 synchronized animations</li> <li>each animation can consist of base map layer(s) and (multiple) series in arbitrary order (for example, raising water level with elevation)</li> <li>control the animation speed</li> <li>interactively change active frame using a slider</li> <li>visualize space time datasets with unequally spaced intervals</li> <li>animate 3d view (partially implemented, not supported on Windows)</li> <li>export animation as a series of images, animated GIF, AVI or SWF</li> <li>choose format of time labels in case of animating maps with absolute time</li> <li>choose background color</li> <li>set starting and ending region in order to change region during animation (alternatively you can set N-S/E-W values instead of the ending region; these are used for making the region smaller or larger for each step)</li>
</ul> <p>3D view animation enables to animate raster (as an elevation map or a color map) or vector map (points, lines). Internally, module <i>m.nviz.image</i> is used. To display 3D view animation follow these steps:</p> <ul> <li>open GRASS GUI, load maps and start 3D view</li> <li>set view, light and other parameters as you like</li> <li>save workspace file</li> <li>add new animation in Animation Tool, choose 3D view mode</li> <li>choose data (series of maps or space time dataset) used for animation</li> <li>set workspace file</li> <li>choose parameter (parameter of <i>m.nviz.image</i>) to animate (e.g. color_map)</li>
</ul> <h2>NOTE</h2>
<p>The Animation Tool follows the computational region settings, so please be sure your computational region is set to the geographic extent of maps you are animating. You can change the computational region (using <i>g.region</i>) and then reload the maps to update the animation.</p> <h2>EXAMPLES</h2>
<pre>g.gui.animation raster=rmap1,rmap2,rmap3
g.gui.animation vector=vmap1,vmap2,vmap3
g.gui.animation strds=precipitation_2000_2010
</pre>
<p>The loading of a series of maps into the Animation Tool can be simplified with <i>g.list</i> (back ticks syntax works for Linux and Mac only): <br/>
</p>
<pre>g.gui.animation raster=`g.list type=raster mapset=. separator=comma pattern=&quot;precip*&quot;`
</pre>
<p>Using extended regular expressions, the list of a series of raster maps can be subset by e.g., numeric range (here: precipitation for the years 1997-2012): <br/>
</p>
<pre>g.gui.animation raster=`g.list -e type=raster mapset=. separator=comma pattern=&quot;precip_total.(199[7-9]|200[0-9]|201[0-2]).sum&quot;`
</pre> <h2>SEE ALSO</h2>
<p><i></i> <i>wxGUI,</i> <i>wxGUI components</i> <i></i></p>
<p><i></i> <i>g.gui.timeline,</i> <i>g.list,</i> <i>m.nviz.image</i> <i></i></p>
<p>See also related wiki page.</p> <h2>AUTHOR</h2>
<p>Anna Kratochvilova, Czech Technical University in Prague, Czech Republic</p> <h2>SOURCE CODE</h2>
<p>Available at: wxGUI Animation tool source code (history)</p>
<p>Accessed: Tuesday Sep 08 11:56:21 2026</p>
<p>Main index | GUI index | Topics index | Keywords index | Graphical index | Full index</p>
<p>© 2003-2026 GRASS Development Team, GRASS 8.5.0 Reference Manual</p>
