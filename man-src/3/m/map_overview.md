---
title: "map_overview(3)"
name: "map_overview"
section: "3"
letter: "m"
url: "/docs/linux/man/3-map_overview/"
description: "map_overview – Overview of the packages in the Map module"
---

<p>map_overview – Overview of the packages in the Map module</p> <h2>DESCRIPTION</h2>
<dl> 
<dt>Storage</dt> 

</dl> <dl> 
<dt>File</dt> 
<dd>Definitions of simple file formats to hold various geo/* resources, and the ability to read/write these files.</dd>
</dl> <ul> <li><b>map::area::file</b></li> <li><b>map::box::file</b></li> <li><b>map::point::file</b></li> <li><b>map::track::file</b></li>
</ul> <dl> 
<dt>Disk</dt> 
<dd>On-disk stores for various geo/* resources. Exist as basic examples to start with, and as API demonstrators. In the original project these packages were factored out of <b>sqlite</b> was used as a store. This store is however entwined too much with that project to be factored.</dd>
</dl> <ul> <li><b>map::area::store::fs</b></li> <li><b>map::box::store::fs</b></li> <li><b>map::point::store::fs</b></li> <li><b>map::track::store::fs</b></li>
</ul> <dl> 
<dt>Memory</dt> 
<dd>In-memory stores caching geo/* data and adding derived attributes. The bridge between the actual on-disk stores and the various widgets and behaviours.</dd>
</dl> <ul> <li><b>map::area::store::memory</b></li> <li><b>map::box::store::memory</b></li> <li><b>map::point::store::memory</b></li> <li><b>map::track::store::memory</b></li>
</ul> <dl> 
<dt>Widgets</dt> 
<dd>To show maps, singular geo resources, and tables of many geo resources of the same kind.</dd>
</dl> <dl> 
<dt>Map</dt> 
<dd><b>map::display</b></dd> 
<dt>Geo Resource Tables</dt> 

</dl> <ul> <li><b>map::area::table-display</b></li> <li><b>map::box::table-display</b></li> <li><b>map::point::table-display</b></li> <li><b>map::track::table-display</b></li>
</ul> <dl> 
<dt>Geo Resource Display</dt> 

</dl> <ul> <li><b>map::area::display</b></li> <li><b>map::box::display</b></li> <li><b>map::track::display</b></li>
</ul> <dl> 
<dt>Behaviours</dt> 
<dd>Engines attachable to <b>map::display</b> to add custom behaviours to the shown map. The two classes of engines are for displaying overlays for specific geo resources, and the editing/entry of specific single geo resources.</dd>
</dl> <dl> 
<dt>Display</dt> 

</dl> <ul> <li><b>map::area::map-display</b></li> <li><b>map::box::map-display</b></li> <li><b>map::point::map-display</b></li> <li><b>map::track::map-display</b></li>
</ul> <dl> 
<dt>Editing</dt> 

</dl> <ul> <li><b>map::box::entry</b></li> <li><b>map::mark</b></li> <li><b>map::track::entry</b></li>
</ul> <dl> 
<dt>Support</dt> 
<dd><b>map::provider::osm</b></dd>
</dl> <h2>BUGS, IDEAS, FEEDBACK</h2>
<p>This document, and the package it describes, will undoubtedly contain bugs and other problems. Please report such in the category <i>map</i> of the <i>Tklib Trackers</i> [http://core.tcl.tk/tklib/reportlist]. Please also report any ideas for enhancements you may have for either package and/or documentation.</p> <h2>KEYWORDS</h2>
<p>map</p> <h2>CATEGORY</h2>
<p>Map Display and Supporting Utilities</p>
