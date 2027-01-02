---
title: "PDL::Graphics::PGPLOTOptions(3)"
name: "pdl-graphics-pgplotoptions"
section: "3"
letter: "p"
url: "/docs/linux/man/3-pdl-graphics-pgplotoptions/"
description: "PDL::Graphics::PGPLOTOptions – Setting PGPLOT options"
---

<p>PDL::Graphics::PGPLOTOptions – Setting PGPLOT options</p> <h2>SYNOPSIS</h2>
<pre><code>use PGPLOTOptions qw('default_options');</code></pre><h2>DESCRIPTION</h2>
<p>This package contains one function (at present) which returns PDL::Option objects for default settings for plot windows and plot commands. This should be complemented by functions that could affect this such as file reading commands etc.</p> <h2>OPTIONS</h2>
<p>The following is a listing of options that are set in this file and what they do and what their default value is</p> <h3>Window specific options</h3>
<p>These options modify the appearance of windows and can also modify the default settings for creation of plot axes etc.</p>
<dl> 
<dt>Device</dt> 
<dd>The default PGPLOT device to use. The default value is set to the PGPLOT_DEV environment variable if set, otherwise to '?'.</dd> 
<dt>AxisColour</dt> 
<dd>The colour with which to draw axes. Default value=3 (Green)</dd> 
<dt>HardLW, HardCH, HardFont, HardAxisColour, HardColour</dt> 
<dd>The linewidth, character height, font and axis colour to use on hardcopy devices. The default values are HardLW=1, HardCH=1.4, HardFont=2 (Roman), HardAxisColour=1 (Black) and HardColour=1 as well. The latter is the default plot colour to use on hardcopy devices.</dd> 
<dt>Axis</dt> 
<dd>The axis style to use. See the PDL::Graphics::PGPLOT::Window documentation for details. It defaults to 'Normal' which is a labelled box. Valid arguments are 'Empty', 'Box', 'Normal', 'Axes', 'Grid', 'LogX', 'LogY', 'LogXY'.</dd> 
<dt>AspectRatio</dt> 
<dd>The aspect ratio of the output device. The default value is device dependent.</dd> 
<dt>WindowWidth</dt> 
<dd>The width of the output window in inches and defaults to as big as possible.</dd> 
<dt>WindowXSize and WindowYSize</dt> 
<dd>These are alternatives to AspectRatio and WindowWidth.</dd> 
<dt>WindowName</dt> 
<dd>The name of the window - can later be retrieved using <b>name()</b>. It defaults to 'Window'+Window ID.</dd> 
<dt>NXPanel</dt> 
<dd>The number of panels in the X-direction - defaults to 1</dd> 
<dt>NYPanel</dt> 
<dd>The number of panels in the Y-direction - defaults to 1</dd> 
<dt>Justify</dt> 
<dd>A boolean value which, if true, causes both axes to drawn to the same scale; see the PGPLOT pgenv() command for more information.</dd> 
<dt>TightLabels</dt> 
<dd>Boolean value which, if true, causes axis labels to be pulled slightly closer to the main viewport than usual. That's handy for making multi-panel plots. Undef (the default) is equivalent to 0 for panels with NYPanels &lt;= 1 and 1 for panels with NYPanels &gt; 1.</dd> 
<dt>TitleSize</dt> 
<dd>The relative size of a plot or image title, compared to other annotations. Defaults to 1.0 (original behavior) but can be set to, e.g., 1.5 to emphasize graph titles in a multipanel plot.</dd> 
<dt>Border</dt> 
<dd>Adjust the spacing around the plot. See the documentation in PDL::Graphics::PGPLOT::Window for details.</dd> 
<dt>CharSize</dt> 
<dd>The default charsize for the plot - used when annotating the axes for instance. It defaults to 1.</dd> 
<dt>PlotPosition</dt> 
<dd>The position of the plot in normalised coordinates.</dd> 
<dt>Erase</dt> 
<dd>Explicitly erase the plotting surface, normally required when making new plots with PlotPosition.</dd>
</dl> <h3>Plot specific options</h3>
<p>For the moment see the &quot;PDL::Graphics::PGPLOT::Window&quot; documentation for these.</p> <h3>set_pgplot_options</h3>
<p>This function allows the user to set the default PGPLOT options. It is particularly useful in the &quot;.perldlrc&quot; file since one can do</p>

<pre>  use PDL::Graphics::PGPLOTOptions ('set_pgplot_options');
  set_pgplot_options('Device' =&gt; '/xs', 'HardLW' =&gt; 3);
</pre>
<p>for instance to set the default values. The main drawback is that the routine is rather unflexible with no synonyms or case-insensitivity.</p>
