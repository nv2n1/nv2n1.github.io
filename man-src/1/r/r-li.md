---
title: "r.li(1)"
name: "r-li"
section: "1"
letter: "r"
url: "/docs/linux/man/1-r-li/"
description: "r.li – Landscape structure analysis package overview"
---

<p><i></i><b>r.li</b> - Landscape structure analysis package overview</p> <h2>DESCRIPTION</h2>
<p>The <i>r.li</i> suite is a toolset for multiscale analysis of landscape structure. It aims at implementing metrics as found in external software for quantitative measures of landscape structure like FRAGSTATS (McGarigal and Marks 1995).</p>
<p>The <i>r.li</i> suite offers a set of patch and diversity indices. It supports analysis of landscapes composed of a mosaic of patches, but, more generally, the modules work with any two-dimensional raster map whose cell values are integer (e.g., 1, 2) or floating point (e.g., 1.1, 3.2) values. The <i>g.gui.rlisetup</i> module has options for controlling the shape, size, number, and distribution of sampling areas used to collect information about the landscape structure. Sampling area shapes can be the entire map or a moving window of square, rectangular or circular shape. The size of sampling areas can be changed, so that the landscape can be analyzed at a variety of spatial scales simultaneously. Sampling areas may be distributed across the landscape in a random, systematic, or stratified-random manner, or as a moving window.</p>
<p>The <i>r.li</i> modules can calculate a number of measures that produce single values as output (e.g. mean patch size in the sampling area), as well as measures that produce a distribution of values as output (e.g. frequency distribution of patch sizes in the sampling area). The results are stored as raster maps.</p>
<p>All modules require configuration file which can be created by the <i>g.gui.rlisetup</i> module which is a GUI tool providing a convenient way to set all necessary parameters. This file can be used repetitively saving user from the need to specify all parameters over and over again.</p> <h2>NOTES</h2>
<p>The general procedure to calculate an index from a raster map is two-fold:</p>
<dl> 
<dt><b>1</b></dt> 
<dd>run <i>g.gui.rlisetup</i>: create a configuration file selecting the parts of raster map to be analyzed. This file allows re-running an analysis easily. It is stored on Windows in the directory C:\Users\userxy\AppData\Roaming\GRASS8\r.li\, on GNU/Linux in $HOME/.grass8/r.li/.</dd> 
<dt><b>2</b></dt> 
<dd>run one or more of the <i>r.li.</i><b>[index]</b> modules (e.g., <i>r.li.</i><b>patchdensity</b>) to calculate the selected index using on the areas selected on configuration file.</dd>
</dl> <h2>EXAMPLES</h2>
<p>Calculate a patch density index on the entire ’geology’ raster map in the Spearfish sample dataset, using a 5x5 moving window:</p>
<dl> 
<dt><b>1</b></dt> 
<dd>CREATE A NEW CONFIGURATION FILE</dd> 
<dt><b>1.1</b></dt> 
<dd>run <br/> <pre>g.gui.rlisetup
    </pre> </dd> 
<dt><b>1.2</b></dt> 
<dd>The main <i>g.gui.rlisetup</i> window is displayed, click on &quot;New&quot;</dd> 
<dt><b>1.3</b></dt> 
<dd>The new configuration window is now displayed, enter the <br/> configuration file name (e.g., &quot;my_conf&quot;, do not use absolute paths) <br/> Now the new configuration window is displayed. <br/> Enter the configuration file name (e.g., &quot;my_conf&quot;, do not use absolute paths) <br/> and the name of raster map (e.g., &quot;geology&quot;). <br/> The other fields are not needed for this configuration.</dd> 
<dt><b>1.4</b></dt> 
<dd>Click on &quot;Setup sampling frame&quot;, select &quot;Whole map layer&quot; and click &quot;OK&quot;</dd> 
<dt><b>1.5</b></dt> 
<dd>Click on &quot;Setup sampling areas&quot;, select &quot;Moving window&quot; and click &quot;OK&quot;</dd> 
<dt><b>1.6</b></dt> 
<dd>Click on &quot;Use keyboard to enter moving window dimension&quot;</dd> 
<dt><b>1.7</b></dt> 
<dd>Select &quot;Rectangle&quot; and enter 5 in the &quot;height&quot; and &quot;width&quot; fields</dd> 
<dt><b>1.8</b></dt> 
<dd>Click on &quot;Save settings&quot;</dd> 
<dt><b>1.9</b></dt> 
<dd>Close the <i>g.gui.rlisetup</i> window</dd> 
<dt><b>2</b></dt> 
<dd>CALCULATE PATCHDENSITY INDEX</dd> 
<dt><b>2.1</b></dt> 
<dd>set the region settings to the &quot;geology&quot; raster map: <br/> <pre>g.region raster=geology -p
    </pre> </dd> 
<dt><b>2.2</b></dt> 
<dd>run <i>r.li.patchdensity</i>: <br/> <pre>r.li.patchdensity input=geology conf=my_conf out=patchdens
    </pre> </dd>
</dl>
<p>The resulting patch density is stored in &quot;patchdens&quot; raster map. You can verify the result for example with contour lines: <br/>
</p>
<pre>r.contour in=patchdens out=patchdens step=5
d.rast patchdens
d.vect -c patchdens
</pre><p>Note that if you want to run another index with the same area configuration, you don’t have to create another configuration file. You can also use the same area configuration file on another map. The program rescale it automatically. For instance if you have selected a 5x5 sample area on 100x100 raster map, and you use the same configuration file on a 200x200 raster map, then the sample area is 10x10.</p><h2>SEE ALSO</h2>
<p><b>GUI tools</b>:</p> <dl> 
<dt>•</dt> 
<dd>g.gui.rlisetup: Configuration editor for the r.li.* module where * is name of the index</dd>
</dl><p><b>Patch indices</b>:</p><dl> 
<dt>•</dt> 
<dd>Indices based on patch number:</dd>
</dl> <ul> <li>r.li.patchdensity: Calculates patch density index on a raster map, using a 4 neighbour algorithm</li> <li>r.li.patchnum: Calculates patch number index on a raster map, using a 4 neighbour algorithm</li>
</ul> <dl> 
<dt>•</dt> 
<dd>Indices based on patch dimension:</dd>
</dl> <ul> <li>r.li.mps: Calculates mean patch size index on a raster map, using a 4 neighbour algorithm</li> <li>r.li.padcv: Calculates coefficient of variation of patch area on a raster map</li> <li>r.li.padrange: Calculates range of patch area size on a raster map</li> <li>r.li.padsd: Calculates standard deviation of patch area a raster map</li>
</ul> <dl> 
<dt>•</dt> 
<dd>Indices based on patch shape:</dd>
</dl> <dl> 
<dt>•</dt> 
<dd>r.li.shape: Calculates shape index on a raster map</dd>
</dl> <dl> 
<dt>•</dt> 
<dd>Indices based on patch edge:</dd>
</dl> <dl> 
<dt>•</dt> 
<dd>r.li.edgedensity: Calculates edge density index on a raster map, using a 4 neighbour algorithm</dd>
</dl> <dl> 
<dt>•</dt> 
<dd>Indices based on patch attributes:</dd>
</dl> <ul> <li>r.li.cwed: Calculates contrast Weighted Edge Density index on a raster map</li> <li>r.li.mpa: Calculates mean pixel attribute index on a raster map</li>
</ul><p><b>Diversity indices</b>:</p><ul> <li>r.li.dominance: Calculates dominance diversity index on a raster map</li> <li>r.li.pielou: Calculates Pielou eveness index on a raster map</li> <li>r.li.renyi: Calculates Renyi entropy on a raster map</li> <li>r.li.richness: Calculates richness diversity index on a raster map</li> <li>r.li.shannon: Calculates Shannon diversity index on a raster map</li> <li>r.li.simpson: Calculates Simpson diversity index on a raster map</li>
</ul><p><b>Core library</b>:</p><dl> 
<dt>•</dt> 
<dd>r.li.daemon: library with common functionality (not visible to the user)</dd>
</dl> <h2>ADDING NEW INDICES</h2>
<p>New indices can be defined and implemented by any C programmer, without having to deal with all basic functions (IO etc.). The computing architecture and the functions are clearly separated, thus allowing an easy expandability. Every index is defined separately, placed in a directory along with its Makefile for compiling it and a file &lt;module_name&gt;.html which describes the index including a simple example of use. See r.li.daemon for more information about development.</p> <h2>REFERENCES</h2> <ul> <li>McGarigal, K., and B. J. Marks. 1995. FRAGSTATS: spatial pattern analysis program for quantifying landscape structure. USDA For. Serv. Gen. Tech. Rep. PNW-351 (PDF).</li> <li>Baker, W.L. and Y. Cai. 1992. The r.le programs for multiscale analysis of landscape structure using the GRASS geographical information system. Landscape Ecology 7(4):291-302.</li>
</ul> <h2>AUTHORS</h2>
<p>Claudio Porta and Lucio Davide Spano, students of Computer Science, University of Pisa (Italy). <br/> Commission from Faunalia Pontedera (PI)</p>
<p>Partially rewritten by Markus Metz</p> <h2>SOURCE CODE</h2>
<p>Available at: r.li source code (history)</p>
<p>Latest change: Friday Apr 17 01:04:26 2026 in commit: 32a143358df26b2e518b03c7e0d79541e8d1e5b1</p>
<p>Main index | Raster index | Topics index | Keywords index | Graphical index | Full index</p>
<p>© 2003-2026 GRASS Development Team, GRASS 8.5.0 Reference Manual</p>
