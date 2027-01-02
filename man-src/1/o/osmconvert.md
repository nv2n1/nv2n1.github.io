---
title: "osmconvert(1)"
name: "osmconvert"
section: "1"
letter: "o"
url: "/docs/linux/man/1-osmconvert/"
description: "osmconvert – Converter of OSM files"
---

<p>osmconvert – Converter of OSM files</p> <h2>SYNOPSIS</h2>
<pre><code>osmconvert options [input file]</code></pre><h2>DESCRIPTION</h2>
<p>This program reads different file formats of the OpenStreetMap project and converts the data to the selected output file format.</p> <h3>These formats can be read:</h3>
<dl> 
<dt>.osm .osc .osc.gz .osh .o5m .o5c .pbf</dt> 

</dl> <h3>These formats can be written:</h3>
<dl> 
<dt>.osm (default) .osc .osh .o5m .o5c .pbf</dt> 

</dl>
<p>Names of input files must be specified as command line parameters. Use - to read from standard input. You do not need to specify the input formats, osmconvert will recognize them by itself. The output format is .osm by default. If you want a different format, please specify it using the appropriate command line parameter.</p> <h2>OPTIONS</h2>
<p><b>-b=</b>&lt;x1&gt;,&lt;y1&gt;,&lt;x2&gt;,&lt;y2&gt;</p>
<dl> 
 
<dd>If you want to limit the geographical region, you can define a bounding box. To do this, enter the southwestern and the northeastern corners of that area. For example: <b>-b</b>=-0.5,51,0.5,52</dd>
</dl>
<p><b>-B=</b>&lt;border_polygon&gt;</p>
<dl> 
 
<dd>Alternatively to a bounding box you can use a border polygon to limit the geographical region. The format of a border polygon file can be found in the OSM Wiki: https://wiki.openstreetmap.org/wiki/Osmosis/Polygon_Filter_File_Format <br/> You do not need to strictly follow the format description, you must ensure that every line of coordinates starts with blanks.</dd>
</dl>
<p><b>--complete-ways</b></p>
<dl> 
 
<dd>If applying a border box or a border polygon, all nodes the borders are excluded; even then if they belong to a way which is not entirely excluded because it has some nodes inside the borders. This option will ensure that every way stays complete, even it it intersects the borders. This will result in slower processing, and the program will loose its ability to read from standard input. It is recommended to use .o5m format as input format to compensate most of the speed disadvantage.</dd>
</dl>
<p><b>--complex-multipolygons</b>, <b>--complex-boundaries</b></p>
<dl> 
 
<dd>Same as before, but multipolygons resp. boundaries will not be cut at the borders too.</dd>
</dl>
<p><b>--all-to-nodes</b></p>
<dl> 
 
<dd>Some applications do not have the ability to process ways or relations, they just accept nodes as input. However, more and more complex object are mapped as ways or even relations in order to get all their details into the database. Apply this option if you want to convert ways and relations to nodes and thereby make them available to applications which can only deal with nodes. For each way a node is created. The way's id is increased by 10^15 and taken as id for the new node. The node's longitude and latitude are set to the way's geographical center. Same applies to relations, however they get 2*10^15 as id offset.</dd>
</dl>
<p><b>--add-bbox-tags</b></p>
<dl> 
 
<dd>This option adds a tag with a bounding box to each object. The tag will contain the border coordinates in this order: min Longitude, min Latitude, max Longitude , max Latitude. e.g.: &lt;tag k=&quot;bBox&quot; v=&quot;-0.5000,51.0000,0.5000,52.0000&quot;/&gt;</dd>
</dl>
<p><b>--add-bboxarea-tags</b></p>
<dl> 
 
<dd>A tag for an estimated area value for the bbox is added to each way and each relation. The unit is square meters. For example: &lt;tag k=&quot;bBoxArea&quot; v=&quot;33828002&quot;/&gt;</dd>
</dl>
<p><b>--add-bboxweight-tags</b></p>
<dl> 
 
<dd>This option will add the binary logarithm of the bbox area of each way and each relation. For example: &lt;tag k=&quot;bBoxWeight&quot; v=&quot;20&quot;/&gt;</dd>
</dl>
<p><b>--add-bboxwidth-tags</b></p>
<dl> 
 
<dd>A tag for an estimated width value for the bbox is added to each way and each relation. The unit is meters. For example: &lt;tag k=&quot;bBoxWidth&quot; v=&quot;825&quot;/&gt;</dd>
</dl>
<p><b>--add-bboxwidthweight-tags</b></p>
<dl> 
 
<dd>This option will add the binary logarithm of the bbox width of each way and each relation. For example: &lt;tag k=&quot;bBoxWidthWeight&quot; v=&quot;10&quot;/&gt;</dd>
</dl>
<p><b>--object-type-offset=</b>&lt;id offset&gt;</p>
<dl> 
 
<dd>If applying the <b>--all-to-nodes</b> option as explained above, you may adjust the id offset. For example: <b>--object-type-offset</b>=4000000000 <br/> By appending &quot;+1&quot; to the offset, the program will create ids in a sequence with step 1. This might be useful if the there is a subsequently running application which cannot process large id numbers. Example: <br/> <b>--object-type-offset</b>=1900000000+1</dd>
</dl>
<p><b>--drop-broken-refs</b></p>
<dl> 
 
<dd>Use this option if you need to delete references to nodes which have been excluded because lying outside the borders (mandatory for some applications, e.g. Map Composer, JOSM).</dd>
</dl>
<p><b>--drop-author</b></p>
<dl> 
 
<dd>For most applications the author tags are not needed. If you specify this option, no author information will be written: no changeset, user or timestamp.</dd>
</dl>
<p><b>--drop-version</b></p>
<dl> 
 
<dd>If you want to exclude not only the author information but also the version number, specify this option.</dd>
</dl>
<p><b>--drop-nodes</b> <b>--drop-ways</b> <b>--drop-relations</b></p>
<dl> 
 
<dd>According to the combination of these parameters, no members of the referred section will be written.</dd>
</dl>
<p><b>--modify-tags=&lt;tag_modification_list&gt;</b></p>
<dl> 
 
<dd>The tag modification list determines which tags will be modified. The example <b>--modify-tags=&quot;highway=primary to =secondary&quot;</b> will change every &quot;primary&quot; highway into &quot;secondary&quot;. You can also use comparisons or add additional tags: <b>--modify-way-tags=&quot;maxspeed&gt;200 add highspeed=yes&quot;</b></dd>
</dl>
<p><b>--modify-node-tags=TAG_MODIFICATION_LIST</b> <b>--modify-way-tags=TAG_MODIFICATION_LIST</b> <b>--modify-relation-tags=TAG_MODIFICATION_LIST</b> <b>--modify-node-way-tags=TAG_MODIFICATION_LIST</b> <b>--modify-node-relation-tags=TAG_MODIFICATION_LIST</b> <b>--modify-way-relation-tags=TAG_MODIFICATION_LIST</b></p>
<dl> 
 
<dd>Same as above, but just for the specified object types.</dd>
</dl>
<p><b>--diff</b></p>
<dl> 
 
<dd>Calculate difference between two files and create a new .osc or .o5c file. There must be TWO input files and borders cannot be applied. Both files must be sorted by object type and id. Created objects will appear in the output file as &quot;modified&quot;, unless having version number 1.</dd>
</dl>
<p><b>--diff-contents</b></p>
<dl> 
 
<dd>Similar to <b>--diff</b>, this option calculates differences between two OSM files. Here, to determine the differences complete OSM objects are consulted, not only the version numbers. Unfortunately, this option strictly requires both input files to have .o5m format.</dd>
</dl>
<p><b>--subtract</b></p>
<dl> 
 
<dd>The output file will not contain any object which exists in one of the input files following this directive. For example: osmconvert input.o5m <b>--subtract</b> minus.o5m <b>-o</b>=output.o5m</dd>
</dl>
<p><b>--pbf-granularity=</b>&lt;val&gt;</p>
<dl> 
 
<dd>Rarely .pbf files come with non-standard granularity. osmconvert will recognize this and suggest to specify the abnormal lon/lat granularity using this command line option. Allowed values are: 100 (default), 1000, 10000, ..., 10000000.</dd>
</dl>
<p><b>--emulate-osmosis</b> <b>--emulate-pbf2osm</b></p>
<dl> 
 
<dd>In case of .osm output format, the program will try to use the same data syntax as Osmosis, resp. pbf2osm.</dd>
</dl>
<p><b>--fake-author</b></p>
<dl> 
 
<dd>If you have dropped author information (<b>--drop-author</b>) that data will be lost, of course. Some programs however require author information on input although they do not need that data. For this purpose, you can fake the author information. osmconvert will write changeset 1, timestamp 1970.</dd>
</dl>
<p><b>--fake-version</b></p>
<dl> 
 
<dd>Same as <b>--fake-author</b>, but - if .osm xml is used as output format - only the version number will be written (version 1). This is useful if you want to inspect the data with JOSM.</dd>
</dl>
<p><b>--fake-lonlat</b></p>
<dl> 
 
<dd>Some programs depend on getting longitude/latitude values, even when the object in question shall be deleted. With this option you can have osmconvert to fake these values: <br/> ... lat=&quot;0&quot; lon=&quot;0&quot; ... <br/> Note that this is for XML files only (.osc and .osh).</dd>
</dl>
<p><b>-h</b></p>
<dl> 
 
<dd>Display a short parameter overview.</dd>
</dl>
<p><b>--help</b></p>
<dl> 
 
<dd>Display this help.</dd>
</dl>
<p><b>--merge-versions</b></p>
<dl> 
 
<dd>Some .osc files contain different versions of one object. Use this option to accept such duplicates on input.</dd>
</dl>
<p><b>--out-osm</b></p>
<dl> 
 
<dd>Data will be written in .osm format. This is the default output format.</dd>
</dl>
<p><b>--out-osc</b></p>
<dl> 
 
<dd>The OSM Change format will be used for output. Please note that OSM objects which are to be deleted will be represented by their ids only.</dd>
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
<p><b>--out-pbf</b></p>
<dl> 
 
<dd>For output, PBF format will be used.</dd>
</dl>
<p><b>--out-csv</b></p>
<dl> 
 
<dd>A character separated list will be written to output. The default separator is Tab, the default columns are: type, id, name. You can change both by using the options <b>--csv-separator=</b> and <b>--csv=</b></dd>
</dl>
<p><b>--csv-headline</b></p>
<dl> 
 
<dd>Choose this option to print a headline to csv output.</dd>
</dl>
<p><b>--csv-separator=</b>&lt;sep&gt;</p>
<dl> 
 
<dd>You may change the default separator (Tab) to a different character or character sequence. For example: <b>--csv-separator=</b>&quot;; &quot;</dd>
</dl>
<p><b>--csv=</b>&lt;columns&gt;</p>
<dl> 
 
<dd>If you want to have certain columns in your csv list, please specify their names as shown in this example: <b>--csv=</b>&quot;@id name ref description&quot; There are a few special column names for header data: @otype (object type 0..2), @oname (object type name), @id @lon, @lat, @version, @timestamp, @changeset, @uid, @user</dd>
</dl>
<p><b>--out-none</b></p>
<dl> 
 
<dd>This will be no standard output. This option is for testing purposes only.</dd>
</dl>
<p><b>--timestamp=</b>&lt;date_and_time&gt; <b>--timestamp</b>=NOW&lt;seconds_relative_to_now&gt;</p>
<dl> 
 
<dd>If you want to set the OSM timestamp of your output file, supply it with this option. Date and time must be formatted according OSM date/time specifications. For example: <b>--timestamp=2011-01-31T23:59:30Z</b> <b>You also can supply a relative time in seconds, e.g. 24h ago:</b> <b></b><b>--timestamp=NOW-86400</b></dd>
</dl>
<p><b>--out-timestamp</b></p>
<dl> 
 
<dd>With this option set, osmconvert prints just the time stamp of the input file, nothing else.</dd>
</dl>
<p><b>--statistics</b></p>
<dl> 
 
<dd>This option activates a statistics counter. The program will print statistical data to stderr.</dd>
</dl>
<p><b>--out-statistics</b></p>
<dl> 
 
<dd>Same as <b>--statistics</b>, but the statistical data will be written to standard output.</dd>
</dl>
<p><b>-o=</b>&lt;outfile&gt;</p>
<dl> 
 
<dd>Standard output will be rerouted to the specified file. If no output format has been specified, the program will rely on the file name extension.</dd>
</dl>
<p><b>-t=</b>&lt;tempfile&gt;</p>
<dl> 
 
<dd>If borders are to be applied or broken references to be eliminated, osmconvert creates and uses two temporary files. This parameter defines their name prefix. The default value is &quot;osmconvert_tempfile&quot;.</dd>
</dl>
<p><b>--parameter-file</b>=<i>FILE</i></p>
<dl> 
 
<dd>If you want to supply one ore more command line arguments by a parameter file, please use this option and specify the file name. Within the parameter file, parameters must be separated by empty lines. Line feeds inside a parameter will be converted to spaces. Lines starting with &quot;// &quot; will be treated as comments.</dd>
</dl>
<p><b>-v</b> <b>--verbose</b></p>
<dl> 
 
<dd>With activated 'verbose' mode, some statistical data and diagnosis data will be displayed. If <b>-v</b> resp. <b>--verbose</b> is the first parameter in the line, osmconvert will display all input parameters.</dd>
</dl> <h2>TUNING</h2>
<p>To speed-up the process, the program uses some main memory for a hash table. By default, it uses 1200 MB for storing a flag for every possible node, 150 for the way flags, and 10 relation flags. Every byte holds the flags for 8 ID numbers, i.e., in 1200 MB the program can store 9600 million flags. As there are less than 5700 million IDs for nodes at present (May 2018), 720 MB would suffice. So, for example, you can decrease the hash sizes to e.g. 720, 80 and 2 MB using this option:</p>
<p><b>--hash-memory</b>=<i>720-80-2</i></p>
<p>But keep in mind that the OSM database is continuously expanding. For this reason the program-own default value is higher than shown in the example, and it may be appropriate to increase it in the future. If you do not want to bother with the details, you can enter the amount of memory as a sum, and the program will divide it by itself. For example:</p>
<p><b>--hash-memory</b>=<i>1000</i></p>
<p>These 1000 MiB will be split in three parts: 800 for nodes, 150 for ways, and 50 for relations.</p>
<p>Because we are taking hashes, it is not necessary to provide all the suggested memory; the program will operate with less hash memory too. But, in this case, the border filter will be less effective, i.e., some ways and some relations will be left in the output file although they should have been excluded. The maximum value the program accepts for the hash size is 4000 MiB; If you exceed the maximum amount of memory available on your system, the program will try to reduce this amount and display a warning message.</p>
<p>There is another temporary memory space which is used only for the conversion of ways and relations to nodes (option <b>--all-to-nodes</b>). This space is sufficient for up to 25 Mio. OSM objects, 400 MB of main memory are needed for this purpose, 800 MB if extended option <b>--add-bbox-tags</b> has been invoked. If this is not sufficient or if you want to save memory, you can configure the maximum number of OSM objects by yourself. For example:</p>
<p><b>--max-objects</b>=<i>35000000</i></p>
<p>The number of references per object is limited to 100,000. This will be sufficient for all OSM files. If you are going to create your own OSM files by converting shapefiles or other files to OSM format, this might result in way objects with more than 100,000 nodes. For this reason you will need to increase the maximum accordingly. Example:</p>
<p><b>--max-refs</b>=<i>400000</i></p> <h2>LIMITATIONS</h2>
<p>When extracting a geographical region (using <b>-b</b> or <b>-B</b>), the input file must contain the objects ordered by their type: first, all nodes, next, all ways, followed by all relations. Within each of these sections, the objects section must be sorted by their id in ascending order.</p>
<p>Usual .osm, .osc, .o5m, o5c and .pbf files adhere to this condition. This means that you do not have to worry about this limitation. osmconvert will display an error message if this sequence is broken.</p>
<p>If a polygon file for borders is supplied, the maximum number of polygon points is about 40,000.</p> <h2>NOTES</h2>
<p>This program is for experimental use. Expect malfunctions and data loss. Do not use the program in productive or commercial systems.</p>
<p>There is NO WARRANTY, to the extent permitted by law. Please send any bug reports to marqqs@gmx.eu</p> <h2>EXAMPLE</h2>
<p>osmconvert europe.pbf <b>--drop-author</b> &gt;europe.osm <br/> osmconvert europe.pbf |gzip &gt;europe.osm.gz <br/> bzcat europe.osm.bz2 |./osmconvert <b>--out-pbf</b> &gt;europe.pbf <br/> osmconvert europe.pbf <b>-B</b>=<i>ch</i>.poly &gt;switzerland.osm <br/> osmconvert switzerland.osm <b>--out-o5m</b> &gt;switzerland.o5m <br/> osmconvert june_july.osc <b>--out-o5c</b> &gt;june_july.o5c <br/> osmconvert june.o5m june_july.o5c.gz <b>--out-o5m</b> &gt;july.o5m <br/> osmconvert sep.osm sep_oct.osc oct_nov.osc &gt;nov.osm <br/> osmconvert northamerica.osm southamerica.osm &gt;americas.osm</p> <h2>SEE ALSO</h2>
<p>osmfilter(1), osmupdate(1)</p> <h2>AUTHORS</h2>
<p><b>osmconvert</b> was written by Markus Weber</p>
