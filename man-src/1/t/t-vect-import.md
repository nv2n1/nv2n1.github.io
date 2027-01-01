---
title: "t.vect.import(1)"
name: "t-vect-import"
section: "1"
letter: "t"
url: "/docs/linux/man/1-t-vect-import/"
description: "t.vect.import – Imports a space time vector dataset from a GRASS specific archive file."
---

<p><i></i><b>t.vect.import</b> - Imports a space time vector dataset from a GRASS specific archive file.</p> <h2>KEYWORDS</h2>
<p>temporal, import, vector, time, create project</p> <h2>SYNOPSIS</h2>
<p>t.vect.import t.vect.import --help t.vect.import [-eoc] input=name output=name [basename=string] directory=name [title=string] [description=string] [project=string] [--overwrite] [--help] [--verbose] [--quiet] [--ui]</p><h3>Flags:</h3><dl> 
<dt><b>-e</b></dt> 
<dd>Extend project extents based on new dataset</dd> 
<dt><b>-o</b></dt> 
<dd>Override projection check (use current projects’s CRS) <br/> Assume that the dataset has same coordinate reference system as the current project</dd> 
<dt><b>-c</b></dt> 
<dd>Create the project specified by the &quot;project&quot; parameter and exit. Do not import the space time vector datasets.</dd> 
<dt><b>--overwrite</b></dt> 
<dd>Allow output files to overwrite existing files</dd> 
<dt><b>--help</b></dt> 
<dd>Print usage summary</dd> 
<dt><b>--verbose</b></dt> 
<dd>Verbose module output</dd> 
<dt><b>--quiet</b></dt> 
<dd>Quiet module output</dd> 
<dt><b>--ui</b></dt> 
<dd>Force launching GUI dialog</dd>
</dl><h3>Parameters:</h3><dl> 
<dt><b>input</b>=<i>name</i> <b>[required]</b></dt> 
<dd>Name of input file</dd> 
<dt><b>output</b>=<i>name</i> <b>[required]</b></dt> 
<dd>Name of the output space time vector dataset</dd> 
<dt><b>basename</b>=<i>string</i></dt> 
<dd>Basename of the new generated output maps <br/> A numerical suffix separated by an underscore will be attached to create a unique identifier</dd> 
<dt><b>directory</b>=<i>name</i> <b>[required]</b></dt> 
<dd>Path to the extraction directory</dd> 
<dt><b>title</b>=<i>string</i></dt> 
<dd>Title of the new space time dataset</dd> 
<dt><b>description</b>=<i>string</i></dt> 
<dd>Description of the new space time dataset</dd> 
<dt><b>project</b>=<i>string</i></dt> 
<dd>Create a new project (location) and import the data into it. Do not run this module in parallel or interrupt it when a new project should be created</dd>
</dl><h2>DESCRIPTION</h2>
<p><i>t.vect.import</i> imports a space time vector dataset archive that was exported with t.vect.export.</p> <h2>NOTES</h2>
<p>Optionally a base map name can be provided to avoid that existing vector maps are overwritten by the map names that are used in the STRDS archive.</p>
<p>The <b>directory</b> is used as work directory in case of import but can also be used as a data directory when using GML for the data exchange.</p> <h2>EXAMPLE</h2>
<p>In this example, five vector maps are created and registered in a single space time vector dataset named <i>random_locations</i>. Each vector map represents random locations within the boundary of the state taken at 1 month intervals. The space time dataset is then exported and re-imported. <br/>
</p>
<pre>db.connect -d
for i in `seq 1 5` ; do
    v.random output=map_$i n=500 restrict=boundary_state@PERMANENT
    echo map_$i &gt;&gt; map_list.txt
done
t.create type=stvds temporaltype=absolute \
         output=random_locations \
         title=&quot;Random locations&quot; \
         description=&quot;Vector test dataset with random locations&quot;
t.register -i type=vector input=random_locations \
           file=map_list.txt start=&quot;2012-01-01&quot; increment=&quot;1 months&quot;
t.vect.list random_locations
t.vect.export input=random_locations output=random_locations.tar.gz \
              compression=gzip
t.vect.import input=random_locations.tar.gz output=new_random_locations \
              basename=new_map directory=/tmp
t.vect.list new_random_locations
id|name|layer|mapset|start_time|end_time
new_map_1@user1|new_map_1|None|user1|2012-01-01 00:00:00|2012-02-01 00:00:00
new_map_2@user1|new_map_2|None|user1|2012-02-01 00:00:00|2012-03-01 00:00:00
new_map_3@user1|new_map_3|None|user1|2012-03-01 00:00:00|2012-04-01 00:00:00
new_map_4@user1|new_map_4|None|user1|2012-04-01 00:00:00|2012-05-01 00:00:00
new_map_5@user1|new_map_5|None|user1|2012-05-01 00:00:00|2012-06-01 00:00:00
</pre> <h2>SEE ALSO</h2>
<p><i></i> <i>t.vect.export,</i> <i>t.create,</i> <i>t.info,</i> <i>v.in.ogr,</i> <i>v.pack,</i> <i>t.rast.import</i> <i></i></p> <h2>AUTHOR</h2>
<p>Sören Gebbert, Thünen Institute of Climate-Smart Agriculture</p> <h2>SOURCE CODE</h2>
<p>Available at: t.vect.import source code (history)</p>
<p>Latest change: Friday Aug 08 09:39:19 2025 in commit: ed72c71d8580e872cd6fd345c84a15c324764465</p>
<p>Main index | Temporal index | Topics index | Keywords index | Graphical index | Full index</p>
<p>© 2003-2026 GRASS Development Team, GRASS 8.5.0 Reference Manual</p>
