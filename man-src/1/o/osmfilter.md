---
title: "osmfilter(1)"
name: "osmfilter"
section: "1"
letter: "o"
url: "/docs/linux/man/1-osmfilter/"
description: "osmfilter – The experimental OSM filters data"
---

<p>osmfilter – The experimental OSM filters data</p> <h2>SYNOPSIS</h2>
<pre><code>osmfilter options [input file]</code></pre><h2>DESCRIPTION</h2>
<p>THIS PROGRAM IS FOR EXPERIMENTAL USE ONLY. PLEASE EXPECT MALFUNCTION AND DATA LOSS. SAVE YOUR DATA BEFORE STARTING THIS PROGRAM.</p>
<p>This program filters OpenStreetMap data.</p>
<p>The input file name must be supplied as command line argument. The file must not be a stream. Redirections from standard input will not work because the program needs random access to the file. You do not need to specify the input format, osmfilter will recognize these formats: .osm (XML), .osc (OSM Change File), .osh (OSM Full History), .o5m (speed-optimized) and .o5c (speed-optimized Change File).</p>
<p>The output format is .osm by default. If you want a different format, please specify it using the appropriate command line parameter.</p> <h2>OPTIONS</h2>
<p><b>--keep</b>=<i>OBJECT_FILTER</i></p>
<dl> 
 
<dd>All object types (nodes, ways and relations) will be kept if they meet the filter criteria. Same applies to dependent objects, e.g. nodes in ways, ways in relations, relations in other relations. Please look below for a syntax description of OBJECT_FILTER.</dd>
</dl>
<p>--keep-nodes=<i>OBJECT_FILTER</i> <br/> --keep-ways=<i>OBJECT_FILTER</i> <br/> --keep-relations=<i>OBJECT_FILTER</i> <br/> --keep-nodes-ways=<i>OBJECT_FILTER</i> <br/> --keep-nodes-relations=<i>OBJECT_FILTER</i> <br/> --keep-ways-relations=<i>OBJECT_FILTER</i></p>
<dl> 
 
<dd>Same as above, but just for the specified object types.</dd>
</dl>
<p><b>--drop</b>=<i>OBJECT_FILTER</i></p>
<dl> 
 
<dd>All object types (nodes, ways and relations) which meet the supplied filter criteria will be dropped, regardless of meeting the criteria of a keep filter (see above). Please look below for a syntax description of OBJECT_FILTER.</dd>
</dl>
<p>--drop-nodes=<i>OBJECT_FILTER</i> <br/> --drop-ways=<i>OBJECT_FILTER</i> <br/> --drop-relations=<i>OBJECT_FILTER</i> <br/> --drop-nodes-ways=<i>OBJECT_FILTER</i> <br/> --drop-nodes-relations=<i>OBJECT_FILTER</i> <br/> --drop-ways-relations=<i>OBJECT_FILTER</i></p>
<dl> 
 
<dd>Same as above, but just for the specified object types.</dd>
</dl>
<p><b>--keep-tags</b>=<i>TAG_FILTER</i></p>
<dl> 
 
<dd>The in TAG_FILTER specified tags will be allowed on output. Please look below for a syntax description of TAG_FILTER.</dd>
</dl>
<p>--keep-node-tags=<i>TAG_FILTER</i> <br/> --keep-way-tags=<i>TAG_FILTER</i> <br/> --keep-relation-tags=<i>TAG_FILTER</i> <br/> --keep-node-way-tags=<i>TAG_FILTER</i> <br/> --keep-node-relation-tags=<i>TAG_FILTER</i> <br/> --keep-way-relation-tags=<i>TAG_FILTER</i></p>
<dl> 
 
<dd>Same as above, but just for the specified object types.</dd>
</dl>
<p><b>--drop-tags</b>=<i>TAG_FILTER</i></p>
<dl> 
 
<dd>The specified tags will be dropped. This overrules the previously described parameter <b>--keep-tags</b>. Please look below for a syntax description of TAG_FILTER.</dd>
</dl>
<p>--drop-node-tags=<i>TAG_FILTER</i> <br/> --drop-way-tags=<i>TAG_FILTER</i> <br/> --drop-relation-tags=<i>TAG_FILTER</i> <br/> --drop-node-way-tags=<i>TAG_FILTER</i> <br/> --drop-node-relation-tags=<i>TAG_FILTER</i> <br/> --drop-way-relation-tags=<i>TAG_FILTER</i></p>
<dl> 
 
<dd>Same as above, but just for the specified object types.</dd>
</dl>
<p><b>--modify-tags=TAG_MODIFICATION_LIST</b></p>
<dl> 
 
<dd>The specified tags will be modified. This is done after any filtering (see --keep, --keep-tags, --drop, --drop-tags). Please look below for a description of TAG_MODIFICATION_LIST.</dd>
</dl>
<p>--modify-node-tags=TAG_MODIFICATION_LIST <br/> --modify-way-tags=TAG_MODIFICATION_LIST <br/> --modify-relation-tags=TAG_MODIFICATION_LIST <br/> --modify-node-way-tags=TAG_MODIFICATION_LIST <br/> --modify-node-relation-tags=TAG_MODIFICATION_LIST <br/> --modify-way-relation-tags=TAG_MODIFICATION_LIST</p>
<dl> 
 
<dd>Same as above, but just for the specified object types.</dd>
</dl>
<p><b>--drop-author</b></p>
<dl> 
 
<dd>For most applications the author tags are not needed. If you specify this option, no author information will be written: no changeset, user or timestamp.</dd>
</dl>
<p><b>--drop-version</b></p>
<dl> 
 
<dd>If you want to exclude not only the author information but also the version number, specify this option.</dd>
</dl>
<p>--drop-nodes <br/> --drop-ways <br/> --drop-relations</p>
<dl> 
 
<dd>According to the combination of these parameters, no members of the referred section will be written.</dd>
</dl>
<p>--emulate-osmosis <br/> --emulate-pbf2osm</p>
<dl> 
 
<dd>In case of .osm output format, the program will try to use the same data syntax as Osmosis, resp. pbf2osm.</dd>
</dl>
<p><b>--fake-author</b></p>
<dl> 
 
<dd>If you have dropped author information (<b>--drop-author</b>) that data will be lost, of course. Some programs however require author information on input although they do not need that data. For this purpose, you can fake the author information. o5mfiler will write changeset 1, timestamp 1970.</dd>
</dl>
<p><b>--fake-version</b></p>
<dl> 
 
<dd>Same as <b>--fake-author</b>, but - if .osm xml is used as output format - only the version number will be written (version 1). This is useful if you want to inspect the data with JOSM.</dd>
</dl>
<p><b>--fake-lonlat</b></p>
<dl> 
 
<dd>Some programs depend on getting longitude/latitude values, even when the object in question shall be deleted. With this option you can have osmfilter to fake these values: <br/> ... lat=&quot;0&quot; lon=&quot;0&quot; ... <br/> Note that this is for XML files only (.osc and .osh).</dd>
</dl>
<p><b>-h</b></p>
<dl> 
 
<dd>Display a short parameter overview.</dd>
</dl>
<p><b>--help</b></p>
<dl> 
 
<dd>Display this help.</dd>
</dl>
<p><b>--ignore-dependencies</b></p>
<dl> 
 
<dd>Usually, all member nodes of a way which meets the filter criteria will be included as well. Same applies to members of included relations. If you activate this option, all these dependencies between OSM objects will be ignored.</dd>
</dl>
<p><b>--out-key</b>=<i>KEYNAME</i></p>
<dl> 
 
<dd>The output will contain no regular OSM data but only statistics: a list of all used keys is assembled. Left to each key, the number of occurrences is printed. If KEYNAME is given, the program will list all values which are used in connections with this key. You may use wildcard characters for KEYNAME, but only at the beginning and/or at the end. For example: <b>--out-key</b>=<i>addr</i>:*</dd>
</dl>
<p><b>--out-count</b>=<i>KEYNAME</i></p>
<dl> 
 
<dd>Same as <b>--out-key=</b>, but the list is sorted by the number of occurrences of the keys resp. values.</dd>
</dl>
<p><b>--out-osm</b></p>
<dl> 
 
<dd>Data will be written in .osm format. This is the default output format.</dd>
</dl>
<p><b>--out-osc</b></p>
<dl> 
 
<dd>The OSM Change format will be used for output. Please note that OSM objects which are to be deleted are represented by their ids only.</dd>
</dl>
<p><b>--out-osh</b></p>
<dl> 
 
<dd>For every OSM object, the appropriate 'visible' tag will be added to meet 'full planet history' specification.</dd>
</dl>
<p><b>--out-o5m</b></p>
<dl> 
 
<dd>The .o5m format will be used. This format has the same structure as the conventional .osm format, but the data are stored as binary numbers and are therefore much more compact than in .osm format. No packing is used, so you can pack .o5m files using every file packer you want, e.g. lzo, bz2, etc.</dd>
</dl>
<p><b>--out-o5c</b></p>
<dl> 
 
<dd>This is the change file format of .o5m data format. All &lt;delete&gt; tags will not be performed as delete actions but converted into .o5c data format.</dd>
</dl>
<p><b>-o=</b>&lt;outfile&gt;</p>
<dl> 
 
<dd>Standard output will be rerouted to the specified file. If no output format has been specified, the program will proceed according to the file name extension.</dd>
</dl>
<p><b>-t=</b>&lt;tempfile&gt;</p>
<dl> 
 
<dd>osmfilter uses a temporary file to process interrelational dependencies. This parameter defines the name prefix. The default value is &quot;osmfilter_tempfile&quot;.</dd>
</dl>
<p><b>--parameter-file</b>=<i>FILE</i></p>
<dl> 
 
<dd>If you want to supply one ore more command line arguments by a parameter file, please use this option and specify the file name. Within the parameter file, parameters must be separated by empty lines. Line feeds inside a parameter will be converted to spaces. Lines starting with &quot;// &quot; will be treated as comments.</dd>
</dl>
<p><b>-v</b> <b>--verbose</b></p>
<dl> 
 
<dd>With activated 'verbose' mode, some statistical data and diagnosis data will be displayed. If <b>-v</b> resp. <b>--verbose</b> is the first parameter in the line, osmfilter will display all input parameters.</dd>
</dl> <h3>OBJECT_FILTER</h3>
<p>Some of the command line arguments need a filter to be specified. This filter definition consists of key/val pairs and uses the following syntax: <br/> &quot;KEY1=VAL1 OP KEY2=VAL2 OP KEY3=VAL3 ...&quot;</p>
<dl> 
 
<dd>OP is the Boolean operator, it must be either &quot;and&quot; or &quot;or&quot;. As usual, &quot;and&quot; will be processed prior to &quot;or&quot;. If you want to influence the sequence of processing, you may use brackets to do so. Please note that brackets always must be padded by spaces. Example: lit=yes and ( note=a or source=b ) Instead of each &quot;=&quot; you may enter one of these comparison operators: != (not equal), &lt;, &gt;, &lt;=, &gt;= The program will use ASCII-alphabetic comparison unless you compare against a value which is starting with a digit. If there are different possible values for the same key, you need to write the key only once. For example: <br/> &quot;amenity=restaurant =pub =bar&quot;</dd> 
 
<dd>It is allowed to omit the value. In this case, the program will accept every value for the defined key. For example: <br/> &quot;highway= and lit=yes&quot;</dd> 
 
<dd>You may use wildcard characters for key or value, but only at the beginning and/or at the end. For example: <br/> &quot;wikipedia:*=highway=*ary ref_name=*central*&quot;</dd> 
 
<dd>Please be careful with wildcards in keys since only the first key which meets the pattern will be processed. There are three special keys which represent object id, user id and user name: @id, @uid and @user. They allow you to search for certain objects or for edits of specific users.</dd>
</dl> <h3>TAG_FILTER</h3>
<p>The tag filter determines which tags will be kept and which will be not. For example : <br/> <b>--keep-tags=</b>&quot;highway=motorway =primary&quot; <br/> will not accept &quot;highway&quot; tags other than &quot;motorway&quot; or &quot;primary&quot;. Note that neither the object itself will be deleted, nor the remaining tags. If you want to drop every tag which is not mentioned in a list, use this example: <br/> all highway= amenity= name=</p> <h3>TAG_MODIFICATION_LIST</h3>
<p>The tag modification list determines which tags will be modified. The example <br/> <b>--modify-tags=&quot;highway=primary to =secondary&quot;</b> <br/> will change every &quot;primary&quot; highway into &quot;secondary&quot;. You can also use comparisons or add additional tags: <br/> <b>--modify-way-tags=&quot;maxspeed&gt;200 add highspeed=yes&quot;</b></p> <h2>TUNING</h2>
<p>To speed-up the process, the program uses some main memory for a hash table. By default, it uses 1200 MB for storing a flag for every possible node, 150 for the way flags, and 10 relation flags. Every byte holds the flags for 8 ID numbers, i.e., in 1200 MB the program can store 9600 million flags. As there are less than 5700 million IDs for nodes at present (May 2018), 720 MB would suffice. So, for example, you can decrease the hash sizes to e.g. 720, 80 and 2 MB (for relations, 2 flags are needed each) using this option: <br/> <b>--hash-memory</b>=<i>720-80-2</i></p>
<p>But keep in mind that the OSM database is continuously expanding. For this reason the program-own default value is higher than shown in the example, and it may be appropriate to increase it in the future. If you do not want to bother with the details, you can enter the amount of memory as a sum, and the program will divide it by itself. For example: <br/> <b>--hash-memory</b>=<i>1000</i></p>
<p>These 1000 MiB will be split in three parts: 800 for nodes, 150 for ways, and 50 for relations.</p>
<p>Because we are taking hashes, it is not necessary to provide all the suggested memory; the program will operate with less hash memory too. But, in this case, the border filter will be less effective, i.e., some ways and some relations will be left in the output file although they should have been excluded. The maximum value the program accepts for the hash size is 4000 MiB; If you exceed the maximum amount of memory available on your system, the program will try to reduce this amount and display a warning message.</p> <h2>LIMITATIONS</h2>
<p>When filtering whole OSM objects (<b>--keep</b>...=, <b>--drop</b>...=), the input file must contain the objects ordered by their type: first, all nodes nodes, next, all ways, followed by all relations.</p>
<p>Usual .osm, .osc, .o5m and o5c files adhere to this condition. This means that you do not have to worry about this limitation. osmfilter will display an error message if this sequence is broken.</p>
<p>The number of key/val pairs in each filter parameter is limited to 1000, the length of each key or val is limited to 100.</p> <h2>NOTES</h2>
<p>This program is for experimental use. Expect malfunctions and data loss. Do not use the program in productive or commercial systems.</p>
<p>There is NO WARRANTY, to the extent permitted by law. Please send any bug reports to marqqs@gmx.eu</p> <h2>EXAMPLE</h2>
<p>osmfilter europe.o5m --keep=amenity=bar -o=new.o5m <br/> osmfilter a.osm --keep-nodes=lit=yes --drop-ways -o=light.osm <br/> osmfilter a.osm --keep=&quot;place=city or ( place=town and population&gt;=10000 )&quot; -o=b.osm <br/> osmfilter region.o5m --keep=&quot;bridge=yes and layer&gt;=2&quot; -o=r.o5m</p> <h2>SEE ALSO</h2>
<p>osmconvert(1), osmupdate(1)</p> <h2>AUTHORS</h2>
<p><b>osmfilter</b> was written by Markus Weber</p>
