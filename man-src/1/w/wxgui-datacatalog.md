---
title: "wxGUI.datacatalog(1)"
name: "wxgui-datacatalog"
section: "1"
letter: "w"
url: "/docs/linux/man/1-wxgui-datacatalog/"
description: "The Data Catalog is a wxGUI component for browsing, modifying and managing GRASS maps."
---

<p>The <b>Data Catalog</b> is a <i>wxGUI</i> component for browsing, modifying and managing GRASS maps.</p>
<p>Data Catalog allows you to:</p> <ul> <li>browse GRASS projects and mapsets in the current GIS directory</li> <li>browse GRASS 2D/3D raster and vector maps</li> <li>rename, copy, move and delete GRASS maps including reprojection between different projects</li> <li>drag and drop maps for copying and moving</li> <li>searching and filtering maps using regular expressions</li> <li>display map in current project</li> <li>show metadata of maps</li>
</ul><p>Note that projects are called <i>locations</i> at some places and in old documentation.
<br/>
Figure: Data Catalog integrated in wxGUI.</p><h2>NOTES</h2>
<p>Some operations (copying, renaming, deleting) are by default enabled only within the current mapset. To allow changing data outside of your current mapset, you need to press <i>Unlock</i> button in Data Catalog toolbar.</p> <h3>WARNING</h3>
<p>When renaming, copying or deleting maps outside of Data Catalog, you need to reload the current mapset or entire database, because it is currently not synchronized.</p> <h2>SEE ALSO</h2>
<p><i></i> <i>wxGUI,</i> <i>wxGUI components</i> <i></i></p>
<p><i></i> <i>g.copy,</i> <i>g.rename,</i> <i>g.remove,</i> <i>g.list</i> <i></i></p> <h2>AUTHORS</h2>
<p>Anna Petrasova, NCSU GeoForAll Laboratory <br/> Tereza Fiedlerova, OSGeoREL, Czech Technical University in Prague, Czech Republic</p> <h2>SOURCE CODE</h2>
<p>Available at: wxGUI Data Catalog source code (history)</p>
<p>Accessed: Tuesday Sep 08 11:56:21 2026</p>
<p>Main index | GUI index | Topics index | Keywords index | Graphical index | Full index</p>
<p>© 2003-2026 GRASS Development Team, GRASS 8.5.0 Reference Manual</p>
