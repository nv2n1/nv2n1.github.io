---
title: "mdro(1)"
name: "mdro"
section: "1"
letter: "m"
url: "/docs/linux/man/1-mdro/"
description: "mdro – manual only Digital Read Out (DRO)"
---

<p>mdro – manual only Digital Read Out (DRO)</p> <h2>SYNOPSIS</h2>
<pre><code>mdro [-v] [-p point_size] [-m] [-l file.var] [axes]</code></pre><h2>DESCRIPTION</h2>
<p><b>mdro</b> is a manual only DRO providing functionality similar to a traditional manual DRO. It is most useful for manual machines converted to CNC. It allows the user to manually control the machine while continuing to use the DRO scales on the axes. The GUI can be sized to match the user's screen. It is mouse-only and touchscreen friendly.</p> <h2>OPTIONS</h2>
<p>These command line options are normally used when <b>mdro</b> is started in a HAL file. See below for the corresponding .ini file options.</p>
<dl> 
<dt><b>v</b></dt> 
<dd>Turn on verbose debug prints. <b>-vv</b> is even more verbose.</dd> 
<dt><b>p</b> <i>point_size</i></dt> 
<dd>Set the point size for the text in the application. This option controls the overall size of the window on the screen. Default is 20. Typical values range from 20 to 30.</dd> 
<dt><b>m</b></dt> 
<dd>Set this if the DRO scales provide data scaled in millimeters.</dd> 
<dt><b>l</b> <i>file.var</i></dt> 
<dd>Load G54 through G57 coordinates from <i>file.var</i>.</dd> 
<dt><i>axes</i></dt> 
<dd>This option is used to specify the names of the axes handled by the program. The default is &quot;XYZ&quot;. A four axis mill would use &quot;XYZA&quot;, and a lathe with a two axis DRO might use &quot;XZ&quot;.  </dd>
</dl> <h2>SCREEN CONFIGURATION</h2>
<p>The top of the screen includes a row for each axis specified in <i>axes</i>. Data in these rows are derived from signals on the <i>mdro.axis.n</i> pins that are instantiated when <b>mdro</b> is started. Each row includes buttons that allow the value to be be zeroed, to be halved or a new value to be entered. There is also a button that enables the index zero process for that axis.</p>
<p>The screen includes buttons that allow the selection of one of four different coordinate systems. The machine coordinate system can also be selected though it cannot be changed.</p>
<p>The screen includes a keypad that can be used with a mouse or a touch screen to enter coordinate data.</p>
<p>Finally, buttons on the screen allow the selection of inch or mm data display.</p>
 <h2>USAGE</h2>
<p><b>mdro</b> is normally started from the <i>[DISPLAY]</i> entry in a dedicated <b>mdro.ini</b> file. The INI file and the associated HAL files should include the pins and signals that support the DRO scales. The HAL connections to <b>mdro</b> must be done in the <i>POSTGUI_HALFILE</i> referenced in the INI file.</p>
<dl> 
<dt>Other <i>[DISPLAY]</i> section options:</dt> 
 
<dt><i>GEOMETRY</i> = <i>axes</i></dt> 
<dd>Names the coordinate axes used in the program. For example, &quot;XYZ&quot; for a 3 axis mill or &quot;XZ&quot; for a lathe, Default is &quot;XYZ&quot;.</dd> 
<dt><i>MDRO_VAR_FILE</i> = <i>file.var</i></dt> 
<dd>Preload a VAR file. This is typically the VAR file used by the operational code.</dd> 
<dt><i>POINT_SIZE</i> = <i>n</i></dt> 
<dd>This option sets the size of the font used which sets the overall size of the window. The default point size is 20, Typical sizes are 20 to 30.</dd> 
<dt><i>MM</i> = <i>1</i></dt> 
<dd>Set this if the DRO scales provide data scaled in millimeters.  </dd>
</dl> <h2>EXAMPLES</h2>
<p>Using an example of &quot;XYZA&quot; for an <i>axes</i> argument, these pins will be created when <b>mdro</b> starts:</p>
<p> <br/> mdro.axis.0 <br/> mdro.axis.1 <br/> mdro.axis.2 <br/> mdro.axis.3 <br/> mdro.index-enable.0 <br/> mdro.index-enable.1 <br/> mdro.index-enable.2 <br/> mdro.index-enable.3</p>
<p>In this example, the first row will be labeled &quot;X&quot; and will show the data associated with pin mdro.axis.0. In many configurations, mdro.axis.0 can be connected directly to x-pos-fb in the POSTGUI-HAL file. The index pins should be connected to the corresponding index-enable pins from the DRO.</p>
<p><b>mdro</b> can also be started via a &quot;loadusr&quot; command in a HAL file for a trial. Here's an example of a sim setup:</p>
<p> <br/> loadusr -W mdro -l sim.var XYZ <br/> net x-pos-fb =&gt; mdro.axis.0 <br/> net y-pos-fb =&gt; mdro.axis.1 <br/> net z-pos-fb =&gt; mdro.axis.2</p>
 <h2>AUTHOR</h2>
<p>Robert Bond</p> <h2>COPYRIGHT</h2>
<p>Copyright © 2022 Robert Bond <br/> This is free software; see the source for copying conditions. There is NO warranty; not even for MERCHANTABILITY or FITNESS FOR A PARTICULAR PURPOSE.</p>
