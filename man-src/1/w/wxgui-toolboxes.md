---
title: "wxGUI.toolboxes(1)"
name: "wxgui-toolboxes"
section: "1"
letter: "w"
url: "/docs/linux/man/1-wxgui-toolboxes/"
description: "wxGUI.toolboxes – The Toolboxes is a way to customize items in wxGUI menu."
---

<h2>KEYWORDS</h2>
<p>general, GUI</p> <h2>DESCRIPTION</h2>
<p>The <b>Toolboxes</b> is a way to customize items in <i>wxGUI</i> menu. Toolboxes enable to:</p> <ul> <li>hide unused menu items in menu (e.g. Imagery, Database) or submenu (e.g. Wildfire modeling)</li> <li>change order of menu items and subitems</li> <li>add new menu items (e.g. Temporal)</li> <li>add addons modules</li> <li>add your own modules</li>
</ul> <p>Toolboxes are configured through two XML files (main_menu.xml and toolboxes.xml) located in your user home GRASS directory, subdirectory toolboxes ($HOME/.grass8/toolboxes/ on UNIX). Currently, there is no GUI front-end for toolboxes, however only simple editing of text files is needed.</p> <h3>Brief description of file main_menu.xml</h3>
<p>This file represents the main menu (File, Settings, Raster, ...). By modifying this file you show and hide menu items which are represented by subtoolbox tag.</p>
<p>Tag user-toolboxes-list is interpreted as a menu containing a list of all user-defined toolboxes. If not needed it can be removed.</p>
<p>Following lines can be copied to .grass8/toolboxes/main_menu.xml and by removing, adding or reordering lines users can change the main menu items. See further examples. <br/>
</p>
<pre>&lt;?xml version=&quot;1.0&quot; encoding=&quot;UTF-8&quot;?&gt;
&lt;toolbox name=&quot;MyMainMenu&quot;&gt;
  &lt;label&gt;Default GRASS main menu bar&lt;/label&gt;
  &lt;items&gt;
    &lt;subtoolbox name=&quot;File&quot;/&gt;
    &lt;subtoolbox name=&quot;Settings&quot;/&gt;
    &lt;subtoolbox name=&quot;Raster&quot;/&gt;
    &lt;subtoolbox name=&quot;Vector&quot;/&gt;
    &lt;subtoolbox name=&quot;Imagery&quot;/&gt;
    &lt;subtoolbox name=&quot;Volumes&quot;/&gt;
    &lt;subtoolbox name=&quot;Database&quot;/&gt;
    &lt;user-toolboxes-list /&gt;
    &lt;subtoolbox name=&quot;Help&quot;/&gt;
  &lt;/items&gt;
&lt;/toolbox&gt;
</pre> <h3>Brief description of file toolboxes.xml</h3>
<p>This file contains structure and description of individual toolboxes. Note that both <i>Raster</i> and e.g. <i>Query raster maps</i> are individual toolboxes although one contains the other. Tag toolbox contains subtoolbox tags which are defined later in the file. These nested toolboxes are linked through name attribute.</p>
<p>Apart from subtoolbox tag, tag toolbox can contain individual items (modules) and separators (for visual separation in the menu tree). <br/>
</p>
<pre>&lt;?xml version=&quot;1.0&quot; encoding=&quot;UTF-8&quot;?&gt;
&lt;toolboxes&gt;
  &lt;toolbox name=&quot;Raster&quot;&gt;
    &lt;label&gt;&amp;amp;Raster&lt;/label&gt;
    &lt;items&gt;
      &lt;subtoolbox name=&quot;DevelopRasterMap&quot;/&gt;
      &lt;subtoolbox name=&quot;ManageRasterColors&quot;/&gt;
      &lt;subtoolbox name=&quot;QueryRasterMaps&quot;/&gt;
      &lt;subtoolbox name=&quot;RasterMapTypeConversions&quot;/&gt;
      &lt;separator/&gt;
      &lt;module-item name=&quot;r.buffer&quot;&gt;
        &lt;label&gt;Buffer rasters&lt;/label&gt;
      &lt;/module-item&gt;
      ...
      ...
  &lt;toolbox name=&quot;QueryRasterMaps&quot;&gt;
    &lt;label&gt;Query raster maps&lt;/label&gt;
    &lt;items&gt;
      &lt;module-item name=&quot;r.what&quot;&gt;
        &lt;label&gt;Query values by coordinates&lt;/label&gt;
      &lt;/module-item&gt;
      &lt;module-item name=&quot;r.what.color&quot;&gt;
        &lt;label&gt;Query colors by value&lt;/label&gt;
      &lt;/module-item&gt;
    &lt;/items&gt;
  &lt;/toolbox&gt;
</pre>
<p>To redefine a toolbox (or use it as a template), copy specific part of file grass7/gui/wxpython/xml/toolboxes.xml from GRASS installation to a new file in user home (.grass8/toolboxes/toolboxes.xml) and edit it. Rename this new toolbox.</p> <h2>EXAMPLES</h2> <h3>Hiding menu items</h3>
<p>If we are for example working only with raster data, we can hide menu items <i>Vector</i> and <i>Database</i>. The file main_menu.xml then contains the following lines where we omitted the two toolboxes: <br/>
</p>
<pre>&lt;?xml version=&quot;1.0&quot; encoding=&quot;UTF-8&quot;?&gt;
&lt;toolbox name=&quot;CustomizedMainMenu&quot;&gt;
  &lt;label&gt;Default GRASS main menu bar&lt;/label&gt;
  &lt;items&gt;
    &lt;subtoolbox name=&quot;File&quot;/&gt;
    &lt;subtoolbox name=&quot;Settings&quot;/&gt;
    &lt;subtoolbox name=&quot;Raster&quot;/&gt;
    &lt;subtoolbox name=&quot;Imagery&quot;/&gt;
    &lt;subtoolbox name=&quot;Volumes&quot;/&gt;
    &lt;user-toolboxes-list /&gt;
    &lt;subtoolbox name=&quot;Help&quot;/&gt;
  &lt;/items&gt;
&lt;/toolbox&gt;
</pre> <h3>Creating custom toolbox</h3>
<p>In this example we create a new toolbox <i>Favorites</i> containing existing GRASS module and toolbox, custom module created by the user and addon module. The toolboxes.xml file contains following lines: <br/>
</p>
<pre>&lt;?xml version=&quot;1.0&quot; encoding=&quot;UTF-8&quot;?&gt;
&lt;toolboxes&gt;
  &lt;toolbox name=&quot;MyFavorites&quot;&gt;
    &lt;label&gt;&amp;amp;Favorites&lt;/label&gt;
    &lt;items&gt;
      &lt;module-item name=&quot;g.region&quot;&gt;
        &lt;label&gt;Set region&lt;/label&gt;
      &lt;/module-item&gt;
      &lt;module-item name=&quot;r.mask&quot;&gt;
        &lt;label&gt;Mask&lt;/label&gt;
      &lt;/module-item&gt;
      &lt;separator/&gt;
      &lt;module-item name=&quot;m.myown&quot;&gt;
        &lt;label&gt;Do my own stuff&lt;/label&gt;
      &lt;/module-item&gt;
      &lt;module-item name=&quot;i.histo.match&quot;&gt;
        &lt;label&gt;Calculate histogram matching&lt;/label&gt;
      &lt;/module-item&gt;
      &lt;subtoolbox name=&quot;RasterReportsAndStatistics&quot;/&gt;
    &lt;/items&gt;
  &lt;/toolbox&gt;
&lt;/toolboxes&gt;
</pre>
<p>Optionally, we can add this toolbox to the main menu items. The main_menu.xml file contains following lines: <br/>
</p>
<pre>&lt;?xml version=&quot;1.0&quot; encoding=&quot;UTF-8&quot;?&gt;
&lt;toolbox name=&quot;CustomizedMainMenu&quot;&gt;
  &lt;label&gt;Default GRASS main menu bar&lt;/label&gt;
  &lt;items&gt;
    &lt;subtoolbox name=&quot;File&quot;/&gt;
    &lt;subtoolbox name=&quot;Settings&quot;/&gt;
    &lt;subtoolbox name=&quot;Raster&quot;/&gt;
    &lt;subtoolbox name=&quot;Vector&quot;/&gt;
    &lt;subtoolbox name=&quot;Imagery&quot;/&gt;
    &lt;subtoolbox name=&quot;Volumes&quot;/&gt;
    &lt;subtoolbox name=&quot;Database&quot;/&gt;
    &lt;user-toolboxes-list /&gt;
    &lt;subtoolbox name=&quot;Favorites&quot;/&gt;
    &lt;subtoolbox name=&quot;Help&quot;/&gt;
  &lt;/items&gt;
&lt;/toolbox&gt;
</pre>
<p>If we have user-toolboxes-list tag in the main_menu.xml file, our custom toolbox will be listed in the automatically added <i>Toolboxes</i> main menu item. The screenshot shows the resulting menu: <br/>
</p> <h2>NOTES</h2>
<p>After the first start of wxGUI with custom toolboxes, .grass/toolboxes directory will contain file menudata.xml which is auto-generated and should not be edited.</p> <h2>SEE ALSO</h2>
<p><i></i> <i>wxGUI,</i> <i>wxGUI components</i> <i></i></p> <h2>AUTHORS</h2>
<p>Anna Petrasova, OSGeoREL, Faculty of Civil Engineering, Czech Technical University in Prague <br/> Vaclav Petras, OSGeoREL, Faculty of Civil Engineering, Czech Technical University in Prague</p> <h2>SOURCE CODE</h2>
<p>Available at: wxGUI Toolboxes source code (history)</p>
<p>Accessed: Friday May 08 10:38:23 2026</p>
<p>Main index | Wxgui index | Topics index | Keywords index | Graphical index | Full index</p>
<p>© 2003-2026 GRASS Development Team, GRASS 8.5.0 Reference Manual</p>
