---
title: "g.gui.rlisetup(1)"
name: "g-gui-rlisetup"
section: "1"
letter: "g"
url: "/docs/linux/man/1-g-gui-rlisetup/"
description: "g.gui.rlisetup – Configuration tool for r.li modules."
---

<p><i></i><b>g.gui.rlisetup</b> - Configuration tool for r.li modules.</p> <h2>KEYWORDS</h2>
<p>general, GUI, raster, landscape structure analysis</p> <h2>SYNOPSIS</h2>
<p>g.gui.rlisetup g.gui.rlisetup --help g.gui.rlisetup [--help] [--verbose] [--quiet] [--ui]</p><h3>Flags:</h3><dl> 
<dt><b>--help</b></dt> 
<dd>Print usage summary</dd> 
<dt><b>--verbose</b></dt> 
<dd>Verbose module output</dd> 
<dt><b>--quiet</b></dt> 
<dd>Quiet module output</dd> 
<dt><b>--ui</b></dt> 
<dd>Force launching GUI dialog</dd>
</dl><h2>DESCRIPTION</h2>
<p>The <b>g.gui.rlisetup</b> is a <i>wxGUI</i> component which allows the user to create a configuration file for the analytical <i>r.li</i> modules. For a general introduction, see the r.li overview. <br/> The configurations are raster map independent, it means that you can use a file created on a raster map for analyze any other you have. <br/> The program is completely interactive and uses a GUI to help you in your choices.</p> <h3>Analysis methods</h3>
<p>Definition of creation of sampling area:</p> <ul> <li>Whole map layer: use entire area selected above,</li> <li>Regions: select one to many subareas via mouse,</li> <li>Sample units: automated selection of sampling area (for details see below)</li>
</ul> <ul> <li>Random nonoverlapping,</li> <li>Systematic contiguous,</li> <li>Systematic noncontiguous,</li> <li>Stratified random,</li> <li>Centered over sites (vector points).</li>
</ul> <dl> 
<dt>•</dt> 
<dd>Moving window: rectangular or circular with size</dd>
</dl> <p>Definition of region for analysis:</p> <ul> <li>Whole map layer: entire map (current region),</li> <li>Keyboard setting: based on keyboard selection for region definition,</li> <li>Draw the sampling frame: based on interactive region selection via mouse.</li>
</ul> <h3>Usage details</h3>
<p>The startup window shows your configuration files, you can:</p>
<p><b>TODO: description below needs further updates</b></p>
<dl> 
<dt><b>1</b></dt> 
<dd><i></i><b>View/Edit</b> (Load a file) from the shown list: the configuration is shown in a small text editor window. Configuration files are saved in the folder C:\Users\userxy\AppData\Roaming\GRASS8\r.li\ (MS-Windows) or $HOME/.r.li/ (GNU/Linux) (the file name can be defined by the user). The output or an analysis can either be a new raster map (in case of using a &quot;moving window&quot; analysis) or be an ASCII text file (when not performing a &quot;moving window&quot; analysis) containing the result. Such text file will be saved in the folder C:\Users\userxy\AppData\Roaming\GRASS8\r.li\output\ (MS-Windows) or $HOME/.grass8/r.li/output/ (GNU/Linux). <br/> All dimensions are percentages of raster rows or columns.</dd> 
<dt><b>2</b></dt> 
<dd><i></i><b>Create</b> a new configuration file: used for creating a new configuration file in an interactive way, in three steps:</dd> 
<dt><b>2.1</b></dt> 
<dd>Choose file name and maps to use for setting:</dd>
</dl> <ul> <li><i>Name for new configuration file</i>(required): the name of new configuration file</li> <li><i>Raster map name to use to select areas</i> (required): the name of raster map used for selecting sampling areas</li> <li><i>Vector map to overlay</i> (optional): name of a vector map used for selecting sampling areas</li>
</ul> <dl> 
<dt><b>2.2</b></dt> 
<dd>Set the sampling frame. The sample frame is a rectangular area which contains all the areas to analyze. It can be defined in three ways:</dd>
</dl> <ul> <li><i>Whole map layer</i>: the sample frame is the whole map</li> <li><i>Keyboard setting</i>: the user enters the coordinates in cells of upper left corner of sampling frame and its length in rows and columns.</li> <li><i>Draw the sample frame</i>: the user draws the sample frame on map using mouse.</li>
</ul> <dl> 
<dt><b>2.3</b></dt> 
<dd>Set the sample areas. The sample areas are simply the areas to analyze. They can be defined in five ways (see the picture below):</dd>
</dl> <ul> <li><i>Whole map layer</i>: the sample area is the whole sample frame</li> <li><i>Regions</i>: the user enters the number of areas and then draws them using mouse.</li> <li><i>Sample units</i>: they are areas of rectangular or circular shape. The user can define them using keyboard or mouse.</li>
</ul> <dl> 
<dt>•</dt> 
<dd>keyboard: the user define the shape of sample unists and their disposition:</dd>
</dl> <ul> <li><i>Random non overlapping</i>: the user specifies the number of sample units and they are placed in a random way at runtime. It is guaranteed that the areas do not intersect themselves.</li> <li><i>Systematic contiguous</i>: the defined sample is placed covering the sample frame, side by side across rows.</li> <li><i>Systematic non contiguous</i>: the same as above, but here ever rectangle is spaced from another by a specified number of cells.</li> <li><i>Stratified random</i>: the sample frame is divided in <i>n</i> strats of rows and <i>m</i> strats of columns (<i>n</i> and <i>m</i> are given by user), then the specified number of sample areas are placed in a random way, one for every <i>m*n</i> areas defined by strats.</li> <li><i>Centered over sites</i>: the sample areas are placed into sample frame centering them on points in site file.</li>
</ul> <dl> 
<dt>•</dt> 
<dd>mouse: the user chooses the shape and then draws the specified number of sample areas on map.</dd>
</dl> <ul> <li><i>Moving Window:</i> the user defines a rectangular or circular area, it is moved over all the raster increasing only of a cell for every move(in columns if possible, if not in rows). It produces a new raster containing the result of all analysis.</li> <li><i>Select areas from the overlaid vector map</i>: the sample areas are defined by the vector map selected above. For every cat in vector map, the procedure prompts the user if they want to include it as sample area. The resulting configuration file can be used only with the specified raster map, and the procedure can be used only if whole map layer is selected as sampling frame.</li>
</ul> <dl> 
<dt><b>3</b></dt> 
<dd><i></i><b>Remove a file</b> the selected file is deleted from the available configuration files.</dd> 
<dt><b>4</b></dt> 
<dd><i></i><b>Help</b>: open this help text.</dd> 
<dt><b>5</b></dt> 
<dd><i></i><b>Close</b> module window.</dd>
</dl> <h2>NOTES</h2>
<p>Configuration files are raster map independent because areas are saved using relative coordinates.</p>
<p>Screenshots of the wizard window frames:</p>
<table> <tr> <td>  <i>g.gui.rlisetup: First frame of wizard for selecting existing configuration files or creating a new one</i></td> <td> </td> <td>  <i>g.gui.rlisetup: Frame for selecting maps</i></td> </tr> <tr> <td>  <i>g.gui.rlisetup: Frame for inserting sampling areas</i></td> <td> </td> <td>  <i>g.gui.rlisetup: Frame for defining rectangular moving window</i></td> </tr> <tr> <td>  <i>g.gui.rlisetup: Frame for defining circular moving window</i></td> <td> </td> <td>  <i>g.gui.rlisetup: Frame for choosing the sampling frame with keyboard</i></td> </tr> <tr> <td>  <i>g.gui.rlisetup: Frame for drawing the sampling frame</i></td> <td> </td> <td>  <i>g.gui.rlisetup: Summary frame before saving</i></td> </tr>
</table> <h2>EXAMPLES</h2> <h3>Moving window analysis on full region</h3>
<p><i>TODO: update examples to new g.gui.rlisetup dialog:</i></p>
<p>Example for a 7x7 moving window analysis on full region, the output is a raster map:</p>
<p>Click on &quot;New&quot;, then:</p> <ul> <li>Configuration file name: &quot;movwindow7&quot;</li> <li>Raster map name to use to select areas: &quot;forests&quot;</li>
</ul><p>1. Setup sampling frame:</p><dl> 
<dt>•</dt> 
<dd>Define a sampling frame (region for analysis): &quot;Whole map layer&quot;, then &quot;OK&quot;</dd>
</dl><p>2. Setup sampling frame</p><ul> <li>Define sampling areas: &quot;Moving window&quot;, then &quot;OK&quot;</li> <li>Then click on &quot;Use keyboard to define moving window dimension&quot;</li>
</ul><p>Select type of shape:</p><ul> <li>[x] Rectangular</li> <li>Width size (in cells)?: &quot;7&quot;</li> <li>Height size (in cells)?: &quot;7&quot;</li> <li>Then &quot;Save settings&quot;</li>
</ul><p>3. Save settings: click on button
<br/>
(4.) Close</p><p>Now an analysis can be performed using one of the analytical modules, e.g. <br/>
</p>
<pre>g.region raster=forests -p
r.li.patchdensity input=forests conf=movwindow7 output=forests_p_dens7
r.univar forests_p_dens7
</pre><p>The result is the new raster map &quot;forests_p_dens7&quot; which shows (in this example) the patch density of the forest areas.
<br/>
See the respective modules for further examples.</p><h3>Whole region analysis</h3>
<p>Example for a whole region analysis, the output is a text file: Click on &quot;New&quot;, then:</p> <ul> <li>Configuration file name: &quot;whole_region&quot;</li> <li>Raster map name to use to select areas: &quot;lsat7_2000_40&quot;</li>
</ul><p>1. Setup sampling frame:</p><dl> 
<dt>•</dt> 
<dd>Define a sampling frame (region for analysis): &quot;Whole map layer&quot;, then &quot;OK&quot;</dd>
</dl><p>2. Setup sampling frame</p><dl> 
<dt>•</dt> 
<dd>Define sampling areas: &quot;Whole map layer&quot;, then &quot;OK&quot;</dd>
</dl><p>3. Save settings: click on button
<br/>
(4.) Close</p><p>Now an analysis can be performed using one of the analytical modules, e.g. <br/>
</p>
<pre>g.region raster=lsat7_2002_40 -p
r.li.shannon input=lsat7_2000_40 conf=whole_region output=lsat7_2000_40_shannon
</pre><p>The result is the new text file &quot;forests_p_dens7&quot; (stored in folder $HOME/.r.li/output/.
<br/>
See the respective modules for further examples.</p><h2>REFERENCES</h2>
<p>McGarigal, K., and B. J. Marks. 1995. FRAGSTATS: spatial pattern analysis program for quantifying landscape structure. USDA For. Serv. Gen. Tech. Rep. PNW-351. (PDF)</p> <h2>SEE ALSO</h2>
<p><i></i> <i>r.li (package overview),</i> <i>r.li.daemon</i> <i></i></p>
<p><i></i> <i>Old r.le suite manual (1992)</i> <i></i></p>
<p><i></i> <i>wxGUI,</i> <i>wxGUI components</i> <i></i></p> <h2>AUTHORS</h2>
<p>Luca Delucchi <br/> Rewritten from <i>r.li.setup</i> by Claudio Porta and Lucio Davide Spano</p> <h2>SOURCE CODE</h2>
<p>Available at: wxGUI RLi Setup source code (history)</p>
<p>Accessed: Tuesday Sep 08 11:56:21 2026</p>
<p>Main index | GUI index | Topics index | Keywords index | Graphical index | Full index</p>
<p>© 2003-2026 GRASS Development Team, GRASS 8.5.0 Reference Manual</p>
