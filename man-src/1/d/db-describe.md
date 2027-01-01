---
title: "db.describe(1)"
name: "db-describe"
section: "1"
letter: "d"
url: "/docs/linux/man/1-db-describe/"
description: "db.describe – Describes a table in detail."
---

<p><i></i><b>db.describe</b> - Describes a table in detail.</p> <h2>KEYWORDS</h2>
<p>database, json, attribute table</p> <h2>SYNOPSIS</h2>
<p>db.describe db.describe --help db.describe [-c] table=name [driver=name] [database=name] format=name [--help] [--verbose] [--quiet] [--ui]</p><h3>Flags:</h3><dl> 
<dt><b>-c</b></dt> 
<dd>Print column names only instead of full column descriptions</dd> 
<dt><b>--help</b></dt> 
<dd>Print usage summary</dd> 
<dt><b>--verbose</b></dt> 
<dd>Verbose module output</dd> 
<dt><b>--quiet</b></dt> 
<dd>Quiet module output</dd> 
<dt><b>--ui</b></dt> 
<dd>Force launching GUI dialog</dd>
</dl><h3>Parameters:</h3><dl> 
<dt><b>table</b>=<i>name</i> <b>[required]</b></dt> 
<dd>Name of attribute table</dd> 
<dt><b>driver</b>=<i>name</i></dt> 
<dd>Name of database driver <br/> Options: <i>dbf, mysql, odbc, ogr, pg, sqlite</i> <br/> Default: <i>sqlite</i></dd> 
<dt><b>database</b>=<i>name</i></dt> 
<dd>Name of database <br/> Default: <i>$GISDBASE/$LOCATION_NAME/$MAPSET/sqlite/sqlite.db</i></dd> 
<dt><b>format</b>=<i>name</i> <b>[required]</b></dt> 
<dd>Output format <br/> Options: <i>plain, json</i> <br/> Default: <i>plain</i> <br/> <b>plain</b>: Plain text output <br/> <b>json</b>: JSON (JavaScript Object Notation)</dd>
</dl><h2>DESCRIPTION</h2>
<p><i>db.describe</i> displays table information. If parameter <b>-c</b> is used only column names instead of full column descriptions is given.</p> <h2>NOTE</h2>
<p>If parameters for database connection are already set with db.connect, they are taken as default values and do not need to be specified each time.</p> <h2>EXAMPLES</h2>
<p><i>List column descriptions of table in SQLite database (note that this</i> <i>is the default setting)</i> <br/>
</p>
<pre>db.describe driver=sqlite table=hospitals \
   database=’$GISDBASE/$LOCATION_NAME/$MAPSET/sqlite/sqlite.db’
# or simply
db.describe myarchsites
</pre> <h3>DBF example</h3>
<pre>db.describe -c table=hospitals database=’$GISDBASE/$LOCATION_NAME/PERMANENT/dbf/’ \
            driver=dbf
ncols: 16
nrows: 160
Column 1: cat:INTEGER:11
Column 2: OBJECTID:INTEGER:11
Column 3: AREA:DOUBLE PRECISION:20
[...]
</pre><pre>db.describe table=hospitals database=’$GISDBASE/$LOCATION_NAME/PERMANENT/dbf/’ \
            driver=dbf
table:hospitals
description:
insert:yes
delete:yes
ncols:16
nrows:160
column:cat
description:
type:INTEGER
len:11
scale:0
precision:10
default:
nullok:yes
select:yes
update:yes
column:OBJECTID
description:
type:INTEGER
[...]
</pre> <h3>JSON Output</h3>
<pre>db.describe table=hospitals format=json
</pre><pre>{
    &quot;table&quot;: &quot;hospitals&quot;,
    &quot;description&quot;: &quot;&quot;,
    &quot;insert&quot;: null,
    &quot;delete&quot;: null,
    &quot;ncols&quot;: 16,
    &quot;nrows&quot;: 160,
    &quot;columns&quot;: [
        {
            &quot;position&quot;: 1,
            &quot;column&quot;: &quot;cat&quot;,
            &quot;description&quot;: &quot;&quot;,
            &quot;type&quot;: &quot;INTEGER&quot;,
            &quot;length&quot;: 20,
            &quot;scale&quot;: 0,
            &quot;precision&quot;: 0,
            &quot;default&quot;: null,
            &quot;nullok&quot;: true,
            &quot;select&quot;: null,
            &quot;update&quot;: null
        },
        {
            &quot;position&quot;: 2,
            &quot;column&quot;: &quot;OBJECTID&quot;,
            &quot;description&quot;: &quot;&quot;,
            &quot;type&quot;: &quot;INTEGER&quot;,
            &quot;length&quot;: 20,
            &quot;scale&quot;: 0,
            &quot;precision&quot;: 0,
            &quot;default&quot;: null,
            &quot;nullok&quot;: true,
            &quot;select&quot;: null,
            &quot;update&quot;: null
        },
        {
            &quot;position&quot;: 3,
            &quot;column&quot;: &quot;AREA&quot;,
            &quot;description&quot;: &quot;&quot;,
            &quot;type&quot;: &quot;DOUBLE PRECISION&quot;,
            &quot;length&quot;: 20,
            &quot;scale&quot;: 0,
            &quot;precision&quot;: 0,
            &quot;default&quot;: null,
            &quot;nullok&quot;: true,
            &quot;select&quot;: null,
            &quot;update&quot;: null
        },
        {
            &quot;position&quot;: 4,
            &quot;column&quot;: &quot;PERIMETER&quot;,
            &quot;description&quot;: &quot;&quot;,
            &quot;type&quot;: &quot;DOUBLE PRECISION&quot;,
            &quot;length&quot;: 20,
            &quot;scale&quot;: 0,
            &quot;precision&quot;: 0,
            &quot;default&quot;: null,
            &quot;nullok&quot;: true,
            &quot;select&quot;: null,
            &quot;update&quot;: null
        },
        {
            &quot;position&quot;: 5,
            &quot;column&quot;: &quot;HLS_&quot;,
            &quot;description&quot;: &quot;&quot;,
            &quot;type&quot;: &quot;INTEGER&quot;,
            &quot;length&quot;: 20,
            &quot;scale&quot;: 0,
            &quot;precision&quot;: 0,
            &quot;default&quot;: null,
            &quot;nullok&quot;: true,
            &quot;select&quot;: null,
            &quot;update&quot;: null
        },
        {
            &quot;position&quot;: 6,
            &quot;column&quot;: &quot;HLS_ID&quot;,
            &quot;description&quot;: &quot;&quot;,
            &quot;type&quot;: &quot;INTEGER&quot;,
            &quot;length&quot;: 20,
            &quot;scale&quot;: 0,
            &quot;precision&quot;: 0,
            &quot;default&quot;: null,
            &quot;nullok&quot;: true,
            &quot;select&quot;: null,
            &quot;update&quot;: null
        },
        {
            &quot;position&quot;: 7,
            &quot;column&quot;: &quot;NAME&quot;,
            &quot;description&quot;: &quot;&quot;,
            &quot;type&quot;: &quot;CHARACTER&quot;,
            &quot;length&quot;: 45,
            &quot;scale&quot;: 0,
            &quot;precision&quot;: 0,
            &quot;default&quot;: null,
            &quot;nullok&quot;: true,
            &quot;select&quot;: null,
            &quot;update&quot;: null
        },
        {
            &quot;position&quot;: 8,
            &quot;column&quot;: &quot;ADDRESS&quot;,
            &quot;description&quot;: &quot;&quot;,
            &quot;type&quot;: &quot;CHARACTER&quot;,
            &quot;length&quot;: 35,
            &quot;scale&quot;: 0,
            &quot;precision&quot;: 0,
            &quot;default&quot;: null,
            &quot;nullok&quot;: true,
            &quot;select&quot;: null,
            &quot;update&quot;: null
        },
        {
            &quot;position&quot;: 9,
            &quot;column&quot;: &quot;CITY&quot;,
            &quot;description&quot;: &quot;&quot;,
            &quot;type&quot;: &quot;CHARACTER&quot;,
            &quot;length&quot;: 16,
            &quot;scale&quot;: 0,
            &quot;precision&quot;: 0,
            &quot;default&quot;: null,
            &quot;nullok&quot;: true,
            &quot;select&quot;: null,
            &quot;update&quot;: null
        },
        {
            &quot;position&quot;: 10,
            &quot;column&quot;: &quot;ZIP&quot;,
            &quot;description&quot;: &quot;&quot;,
            &quot;type&quot;: &quot;CHARACTER&quot;,
            &quot;length&quot;: 5,
            &quot;scale&quot;: 0,
            &quot;precision&quot;: 0,
            &quot;default&quot;: null,
            &quot;nullok&quot;: true,
            &quot;select&quot;: null,
            &quot;update&quot;: null
        },
        {
            &quot;position&quot;: 11,
            &quot;column&quot;: &quot;COUNTY&quot;,
            &quot;description&quot;: &quot;&quot;,
            &quot;type&quot;: &quot;CHARACTER&quot;,
            &quot;length&quot;: 12,
            &quot;scale&quot;: 0,
            &quot;precision&quot;: 0,
            &quot;default&quot;: null,
            &quot;nullok&quot;: true,
            &quot;select&quot;: null,
            &quot;update&quot;: null
        },
        {
            &quot;position&quot;: 12,
            &quot;column&quot;: &quot;PHONE&quot;,
            &quot;description&quot;: &quot;&quot;,
            &quot;type&quot;: &quot;CHARACTER&quot;,
            &quot;length&quot;: 14,
            &quot;scale&quot;: 0,
            &quot;precision&quot;: 0,
            &quot;default&quot;: null,
            &quot;nullok&quot;: true,
            &quot;select&quot;: null,
            &quot;update&quot;: null
        },
        {
            &quot;position&quot;: 13,
            &quot;column&quot;: &quot;CANCER&quot;,
            &quot;description&quot;: &quot;&quot;,
            &quot;type&quot;: &quot;CHARACTER&quot;,
            &quot;length&quot;: 4,
            &quot;scale&quot;: 0,
            &quot;precision&quot;: 0,
            &quot;default&quot;: null,
            &quot;nullok&quot;: true,
            &quot;select&quot;: null,
            &quot;update&quot;: null
        },
        {
            &quot;position&quot;: 14,
            &quot;column&quot;: &quot;POLYGONID&quot;,
            &quot;description&quot;: &quot;&quot;,
            &quot;type&quot;: &quot;INTEGER&quot;,
            &quot;length&quot;: 20,
            &quot;scale&quot;: 0,
            &quot;precision&quot;: 0,
            &quot;default&quot;: null,
            &quot;nullok&quot;: true,
            &quot;select&quot;: null,
            &quot;update&quot;: null
        },
        {
            &quot;position&quot;: 15,
            &quot;column&quot;: &quot;SCALE&quot;,
            &quot;description&quot;: &quot;&quot;,
            &quot;type&quot;: &quot;DOUBLE PRECISION&quot;,
            &quot;length&quot;: 20,
            &quot;scale&quot;: 0,
            &quot;precision&quot;: 0,
            &quot;default&quot;: null,
            &quot;nullok&quot;: true,
            &quot;select&quot;: null,
            &quot;update&quot;: null
        },
        {
            &quot;position&quot;: 16,
            &quot;column&quot;: &quot;ANGLE&quot;,
            &quot;description&quot;: &quot;&quot;,
            &quot;type&quot;: &quot;DOUBLE PRECISION&quot;,
            &quot;length&quot;: 20,
            &quot;scale&quot;: 0,
            &quot;precision&quot;: 0,
            &quot;default&quot;: null,
            &quot;nullok&quot;: true,
            &quot;select&quot;: null,
            &quot;update&quot;: null
        }
    ]
}
</pre> <h2>SEE ALSO</h2>
<p><i></i> <i>db.columns,</i> <i>db.droptable,</i> <i>db.execute,</i> <i>db.login,</i> <i>db.tables,</i> <i>GRASS SQL interface</i> <i></i></p> <h2>AUTHOR</h2>
<p>Radim Blazek, ITC-Irst, Trento, Italy</p> <h2>SOURCE CODE</h2>
<p>Available at: db.describe source code (history)</p>
<p>Latest change: Thursday Oct 02 14:39:13 2025 in commit: 1850489bf42c72d8dcfe2e4db1738441b4a7dc43</p>
<p>Main index | Database index | Topics index | Keywords index | Graphical index | Full index</p>
<p>© 2003-2026 GRASS Development Team, GRASS 8.5.0 Reference Manual</p>
