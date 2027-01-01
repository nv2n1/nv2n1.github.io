---
title: "g.gui.mapswipe(1)"
name: "g-gui-mapswipe"
section: "1"
letter: "g"
url: "/docs/linux/man/1-g-gui-mapswipe/"
description: "g.gui.mapswipe – Interactively compares two maps by swiping a visibility bar."
---

<p><i></i><b>g.gui.mapswipe</b> - Interactively compares two maps by swiping a visibility bar.</p> <h2>KEYWORDS</h2>
<p>general, GUI, display</p> <h2>SYNOPSIS</h2>
<p>g.gui.mapswipe g.gui.mapswipe --help g.gui.mapswipe [first=name] [second=name] [mode=string] [--help] [--verbose] [--quiet] [--ui]</p><h3>Flags:</h3><dl> 
<dt><b>--help</b></dt> 
<dd>Print usage summary</dd> 
<dt><b>--verbose</b></dt> 
<dd>Verbose module output</dd> 
<dt><b>--quiet</b></dt> 
<dd>Quiet module output</dd> 
<dt><b>--ui</b></dt> 
<dd>Force launching GUI dialog</dd>
</dl><h3>Parameters:</h3><dl> 
<dt><b>first</b>=<i>name</i></dt> 
<dd>First (top/right) raster map</dd> 
<dt><b>second</b>=<i>name</i></dt> 
<dd>Second (bottom/left) raster map</dd> 
<dt><b>mode</b>=<i>string</i></dt> 
<dd>View mode <br/> Options: <i>swipe, mirror</i> <br/> Default: <i>swipe</i> <br/> <b>swipe</b>: swiping the upper map layer to show the map layer below <br/> <b>mirror</b>: synchronized maps side by side</dd>
</dl><h2>DESCRIPTION</h2>
<p>The <b>Map Swipe</b> is a <i>wxGUI</i> component which allows the user to interactively compare two raster maps of the same area by revealing different parts of the raster maps. It is useful e.g. for comparing raster maps from different time periods. Map Swipe can be launched from the menu File -&gt; Map Swipe.</p>
<p>Map Swipe allows you to:</p> <ul> <li>switch orientation of the swipe line (horizontal or vertical)</li> <li>zooming, panning</li> <li>automatically load maps when opening Map Swipe with two selected raster maps in Layer Manager</li> <li>compare 2 raster maps or load different combinations of raster and vector maps and set transparency (advanced mode)</li> <li>save display to graphics file</li> <li>display text labels with map names</li> <li>choose between ’swipe’ mode (default) and ’mirror’ mode (synchronized maps displayed side by side)</li> <li>change the appearance of cursor in ’mirror’ mode (available in Map Swipe settings)</li>
</ul><p><br/>
Pre and post disaster images of the tsunami in Japan in 2011. The upper MODIS image taken on February 26, 2011, shows the coastline under normal conditions while the lower MODIS image on March 13, 2011, shows a clear view of tsunami flooding along the coastline. Water, black and dark blue in these false-color images, still covers the ground as much as five kilometers (three miles) from the coast. Source: Earth Observatory/NASA</p><h2>SEE ALSO</h2>
<p><i></i> <i>wxGUI,</i> <i>wxGUI components</i> <i></i></p>
<p>See also the user wiki page.</p> <h2>AUTHOR</h2>
<p>Anna Kratochvilova, Czech Technical University in Prague, Czech Republic</p> <h2>SOURCE CODE</h2>
<p>Available at: wxGUI Map Swipe source code (history)</p>
<p>Accessed: Tuesday Sep 08 11:56:21 2026</p>
<p>Main index | GUI index | Topics index | Keywords index | Graphical index | Full index</p>
<p>© 2003-2026 GRASS Development Team, GRASS 8.5.0 Reference Manual</p>
