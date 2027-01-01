---
title: "g.gui.dbmgr(1)"
name: "g-gui-dbmgr"
section: "1"
letter: "g"
url: "/docs/linux/man/1-g-gui-dbmgr/"
description: "g.gui.dbmgr – Launches graphical attribute table manager."
---

<p><i></i><b>g.gui.dbmgr</b> - Launches graphical attribute table manager.</p> <h2>KEYWORDS</h2>
<p>general, GUI, attribute table, database</p> <h2>SYNOPSIS</h2>
<p>g.gui.dbmgr g.gui.dbmgr --help g.gui.dbmgr map=name [--help] [--verbose] [--quiet] [--ui]</p><h3>Flags:</h3><dl> 
<dt><b>--help</b></dt> 
<dd>Print usage summary</dd> 
<dt><b>--verbose</b></dt> 
<dd>Verbose module output</dd> 
<dt><b>--quiet</b></dt> 
<dd>Quiet module output</dd> 
<dt><b>--ui</b></dt> 
<dd>Force launching GUI dialog</dd>
</dl><h3>Parameters:</h3><dl> 
<dt><b>map</b>=<i>name</i> <b>[required]</b></dt> 
<dd>Name of vector map <br/> Or data source for direct OGR access</dd>
</dl><h2>DESCRIPTION</h2>
<p>The <b>Attribute Table Manager</b> is a <i>wxGUI</i> component to query, edit, and manage attribute data for vector maps. The attribute table manager can be launched by clicking on icon in the toolbar. It’s also available as a stand-alone module <i>g.gui.dbmgr</i>.</p>
<p><i>Attribute table manager</i> allows you to:</p> <ul> <li>browse attribute data of vector map, perform SQL select statements;</li> <li>modify attribute data, insert new records to attribute table, delete existing records;</li> <li>highlight selected items in the Map Display Window;</li> <li>extract selected items into a new vector map;</li> <li>modify attribute table - add, drop, rename columns;</li> <li>modify vector map DB connection settings - add, remove or modify layers.</li>
</ul><p><br/>
<i>Figure: Simple attribute filtering using Attribute Table Manager.</i></p><h3>SQL Builder</h3>
<p><i>Figure: Attribute filtering using Attribute Table Manager and SQL Builder.</i></p> <h2>SEE ALSO</h2>
<p><i></i> <i>wxGUI,</i> <i>wxGUI components</i> <i></i></p>
<p><i></i> <i>db.columns,</i> <i>db.connect,</i> <i>db.describe,</i> <i>db.drivers,</i> <i>db.execute,</i> <i>db.select,</i> <i>db.tables</i> <i></i></p>
<p><i></i> <i>v.db.addcolumn,</i> <i>v.db.connect,</i> <i>v.db.dropcolumn,</i> <i>v.db.renamecolumn,</i> <i>v.what</i> <i></i></p>
<p>See also wiki page including video tutorials.</p> <h2>AUTHORS</h2>
<p>Martin Landa, FBK-irst (2007-2008), Trento, Italy, and OSGeoREL at the Czech Technical University in Prague, Czech Republic <br/> Michael Barton, Arizona State University, USA <br/> Jachym Cepicky</p> <h2>SOURCE CODE</h2>
<p>Available at: wxGUI Attribute Table Manager source code (history)</p>
<p>Accessed: Tuesday Sep 08 11:56:21 2026</p>
<p>Main index | GUI index | Topics index | Keywords index | Graphical index | Full index</p>
<p>© 2003-2026 GRASS Development Team, GRASS 8.5.0 Reference Manual</p>
