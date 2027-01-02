---
title: "osmium-extract(1)"
name: "osmium-extract"
section: "1"
letter: "o"
url: "/docs/linux/man/1-osmium-extract/"
description: "osmium-extract – create geographical extracts from an OSM file"
---

<p>osmium-extract – create geographical extracts from an OSM file</p> <h2>SYNOPSIS</h2>
<p>osmium extract --config CONFIG-FILE [OPTIONS] OSM-FILE</p><p>osmium extract --bbox LEFT,BOTTOM,RIGHT,TOP [OPTIONS] OSM-FILE</p><p>osmium extract --polygon POLYGON-FILE [OPTIONS] OSM-FILE</p><h2>DESCRIPTION</h2>
<p>Create geographical extracts from an OSM data file or an OSM history file. The region (geographical extent) can be given as a bounding box or as a (multi)polygon.</p>
<p>There are three ways of calling this command:</p>
<ul> <li>Specify a config file with the <b>--config/-c</b> option. It can define any number of regions you want to cut out. See the <b>CONFIG FILE</b> section for details.</li> <li>Specify a bounding box to cut out with the <b>--bbox/-b</b> option.</li> <li>Specify a (multi)polygon to cut out with the <b>--polygon/-p</b> option.</li>
</ul>
<p>The input file is assumed to be ordered in the usual order: nodes first, then ways, then relations.</p>
<p>If the <b>--with-history/-H</b> option is used, the command will work correctly for history files. This currently works for the <b>complete_ways</b> strategy only. The <b>simple</b> or <b>smart</b> strategies do not work with history files. A history extract will contain every version of all objects with at least one version in the region. Generating a history extract is somewhat slower than a normal data extract.</p>
<p>Osmium will make sure that all nodes on the vertices of the boundary of the region will be in the extract, but nodes that happen to be directly on the boundary, but between those vertices, might end up in the extract or not. In almost all cases this will be good enough, but if you want to make really sure you got everything, use a small buffer around your region.</p>
<p>By default no <b>bounds</b> will be set in the header of the output file. Use the <b>--set-bounds</b> option if you need this.</p>
<p>Note that <b>osmium extract</b> will never clip any OSM objects, ie. it will not remove node references outside the region from ways or unused relation members from relations. This means you might get objects that are not reference-complete. It has the advantage that you can use <b>osmium merge</b> to merge several extracts without problems.</p> <h2>OPTIONS</h2>
<dl> 
<dt>-b, --bbox=LONG1,LAT1,LONG2,LAT2</dt> 
<dd>Set the bounding box to cut out. Can not be used with <b>--polygon/-p</b>, <b>--config/-c</b>, or <b>--directory/-d</b>. The coordinates LONG1,LAT1 are from one arbitrary corner, the coordinates LONG2,LAT2 are from the opposite corner.</dd> 
<dt>-c, --config=FILE</dt> 
<dd>Set the name of the config file. Can not be used with the <b>--bbox/-b</b> or <b>--polygon/-p</b> option. If this is set, the <b>--output/-o</b> and <b>--output-format/-f</b> options are ignored, because they are set in the config file.</dd> 
<dt>--clean=ATTR</dt> 
<dd>Clean the attribute (<i>version</i>, <i>timestamp</i>, <i>changeset</i>, <i>uid</i>, <i>user</i>), from the data before writing it out again. The attribute will be set to 0 (the user will be set to the empty string). This option can be given multiple times. Depending on the output format these attributes might show up as 0 or not show up at all.</dd> 
<dt>-d, --directory=DIRECTORY</dt> 
<dd>Output directory. Output file names in the config file are relative to this directory. Overwrites the setting of the same name in the config file. This option is ignored when the <b>--bbox/-b</b> or <b>--polygon/-p</b> options are used, set the output directory and name with the <b>--output/-o</b> option in that case.</dd> 
<dt>-H, --with-history</dt> 
<dd>Specify that the input file is a history file. The output file(s) will also be history file(s).</dd> 
<dt>-p, --polygon=POLYGON_FILE</dt> 
<dd>Set the polygon to cut out based on the contents of the file. The file has to be a GeoJSON, poly, or OSM file as described in the <b>(MULTI)POLYGON FILE FORMATS</b> section. It has to have the right suffix to be detected correctly. Can not be used with <b>--bbox/-b</b>, <b>--config/-c</b>, or <b>--directory/-d</b>.</dd> 
<dt>-s, --strategy=STRATEGY</dt> 
<dd>Use the given strategy to extract the region. For possible values and details see the <b>STRATEGIES</b> section. Default is “complete_ways”.</dd> 
<dt>-S, --option=OPTION=VALUE</dt> 
<dd>Set a named option for the strategy. If needed you can specify this option multiple times to set several options.</dd> 
<dt>--set-bounds</dt> 
<dd>Set the bounds field in the header. The bounds are set to the bbox or envelope of the polygon specified for the extract. Note that strategies other than “simple” can put nodes outside those bounds into the output file.</dd>
</dl> <h2>COMMON OPTIONS</h2>
<dl> 
<dt>-h, --help</dt> 
<dd>Show usage help.</dd> 
<dt>-v, --verbose</dt> 
<dd>Set verbose mode. The program will output information about what it is doing to STDERR.</dd>
</dl> <h2>INPUT OPTIONS</h2>
<dl> 
<dt>-F, --input-format=FORMAT</dt> 
<dd>The format of the input file(s). Can be used to set the input format if it can’t be autodetected from the file name(s). This will set the format for all input files, there is no way to set the format for some input files only. See <b>osmium-file-formats</b>(5) or the libosmium manual for details.</dd>
</dl> <h2>OUTPUT OPTIONS</h2>
<dl> 
<dt>-f, --output-format=FORMAT</dt> 
<dd>The format of the output file. Can be used to set the output file format if it can’t be autodetected from the output file name. See <b>osmium-file-formats</b>(5) or the libosmium manual for details.</dd> 
<dt>--fsync</dt> 
<dd>Call fsync after writing the output file to force flushing buffers to disk.</dd> 
<dt>--generator=NAME</dt> 
<dd>The name and version of the program generating the output file. It will be added to the header of the output file. Default is “<i>osmium/</i>” and the version of osmium.</dd> 
<dt>-o, --output=FILE</dt> 
<dd>Name of the output file. Default is `-' (STDOUT).</dd> 
<dt>-O, --overwrite</dt> 
<dd>Allow an existing output file to be overwritten. Normally <b>osmium</b> will refuse to write over an existing file.</dd> 
<dt>--output-header=OPTION=VALUE</dt> 
<dd>Add output header option. This command line option can be used multiple times for different OPTIONs. See the <i>osmium-output-headers(5)</i> man page for a list of available header options. For some commands you can use the special format “OPTION!” (ie. an exclamation mark after the OPTION and no value set) to set the value to the same as in the input file.</dd>
</dl> <h2>CONFIG FILE</h2>
<p>The config file mainly specifies the file names and the regions of the extracts that should be created.</p>
<p>The config file is in JSON format. The top-level is an object which contains at least an “extracts” array. It can also contain a “directory” entry which names the directory where all the output files will be created:</p>
<dl> 
 
<dd> <pre>{
    &quot;extracts&quot;: [...],
    &quot;directory&quot;: &quot;/tmp/&quot;
}
    </pre> </dd>
</dl>
<p>The extracts array specifies the extracts that should be created. Each item in the array is an object with at least a name “output” naming the output file and a region defined in a “bbox”, “polygon” or “multipolygon” name. An optional “description” can be added, it will not be used by the program but can help with documenting the file contents. You can add an optional “output_format” if the format can not be detected from the “output” file name. Run “osmium help file-formats” to get a description of allowed formats.</p>
<p>The optional “output_header” allows you to set additional OSM file header settings such as the “generator”. If you set the value of a file header setting to null, the output header will be set to the same header from the input file.</p>
<dl> 
 
<dd> <pre>&quot;extracts&quot;: [
    {
        &quot;output&quot;: &quot;hamburg.osm.pbf&quot;,
        &quot;output_format&quot;: &quot;pbf&quot;,
        &quot;description&quot;: &quot;optional description&quot;,
        &quot;bbox&quot;: ...
    },
    {
        &quot;output&quot;: &quot;berlin.osm.pbf&quot;,
        &quot;description&quot;: &quot;optional description&quot;,
        &quot;polygon&quot;: ...
    },
    {
        &quot;output&quot;: &quot;munich.osm.pbf&quot;,
        &quot;output_header&quot;: {
            &quot;generator&quot;: &quot;MyExtractor/1.0&quot;,
            &quot;osmosis_replication_timestamp&quot;: null
        },
        &quot;description&quot;: &quot;optional description&quot;,
        &quot;multipolygon&quot;: ...
    }
]
    </pre> </dd>
</dl>
<p>There are several formats for specifying the regions:</p>
<p><b>bbox</b>:</p>
<p>A bounding box in one of two formats. The first is a simple array with four real numbers, the first two specifying the coordinates of an arbitrary corner, the second two specifying the coordinates of the opposite corner.</p>
<dl> 
 
<dd> <pre>{
    &quot;output&quot;: &quot;munich.osm.pbf&quot;,
    &quot;description&quot;: &quot;Bounding box specified in array format&quot;,
    &quot;bbox&quot;: [11.35, 48.05, 11.73, 48.25]
}
    </pre> </dd>
</dl>
<p>The second format uses an object instead of an array:</p>
<dl> 
 
<dd> <pre>{
    &quot;output&quot;: &quot;dresden.osm.pbf&quot;,
    &quot;description&quot;: &quot;Bounding box specified in object format&quot;,
    &quot;bbox&quot;: {
        &quot;left&quot;: 13.57,
        &quot;right&quot;: 13.97,
        &quot;top&quot;: 51.18,
        &quot;bottom&quot;: 50.97
    }
}
    </pre> </dd>
</dl>
<p><b>polygon</b>:</p>
<p>A polygon, either specified inline in the config file or read from an external file. See the <b>(MULTI)POLYGON FILE FORMATS</b> section for external files. If specified inline this is a nested array, the outer array defining the polygon, the next array the rings and the innermost arrays the coordinates. This format is the same as in GeoJSON files.</p>
<p>In this example there is only one outer ring:</p>
<dl> 
 
<dd> <pre>&quot;polygon&quot;: [[
    [9.613465, 53.58071],
    [9.647599, 53.59655],
    [9.649288, 53.61059],
    [9.613465, 53.58071]
]]
    </pre> </dd>
</dl>
<p>In each ring, the last set of coordinates should be the same as the first set, closing the ring.</p>
<p><b>multipolygon</b>:</p>
<p>A multipolygon, either specified inline in the config file or read from an external file. See the <b>(MULTI)POLYGON FILE FORMATS</b> section for external files. If specified inline this is a nested array, the outer array defining the multipolygon, the next array the polygons, the next the rings and the innermost arrays the coordinates. This format is the same as in GeoJSON files.</p>
<p>In this example there is one outer and one inner ring:</p>
<dl> 
 
<dd> <pre>&quot;multipolygon&quot;: [[[
    [6.847, 50.987],
    [6.910, 51.007],
    [7.037, 50.953],
    [6.967, 50.880],
    [6.842, 50.925],
    [6.847, 50.987]
],[
    [6.967, 50.954],
    [6.969, 50.920],
    [6.932, 50.928],
    [6.934, 50.950],
    [6.967, 50.954]
]]]
    </pre> </dd>
</dl>
<p>In each ring, the last set of coordinates should be the same as the first set, closing the ring.</p>
<p>Osmium must check each and every node in the input data and find out in which bounding boxes or (multi)polygons this node is. This is very cheap for bounding boxes, but more expensive for (multi)polygons. And it becomes more expensive the more vertices the (multi)polyon has. Use bounding boxes or simplified polygons where possible.</p>
<p>Note that bounding boxes or (multi)polygons are not allowed to span the -180/180 degree line. If you need this, cut out the regions on each side and use <b>osmium</b> <b>merge</b> to join the resulting files.</p> <h2>(MULTI)POLYGON FILE FORMATS</h2>
<p>External files describing a (multi)polygon are specified in the config file using the “file_name” and “file_type” properties on the “polygon” or “multipolygon” object:</p>
<dl> 
 
<dd> <pre>&quot;polygon&quot;: {
    &quot;file_name&quot;: &quot;berlin.geojson&quot;,
    &quot;file_type&quot;: &quot;geojson&quot;
}
    </pre> </dd>
</dl>
<p>If file names don’t start with a slash (/), they are interpreted relative to the directory where the config file is. If the “file_type” is missing, Osmium will try to autodetect it from the suffix of the “file_name”.</p>
<p>The following file types are supported:</p>
<dl> 
<dt>geojson</dt> 
<dd>GeoJSON file containing exactly one Feature of type Polygon or MultiPolygon, or a FeatureCollection with the first Feature of type Polygon or MultiPolygon. Everything except the actual geometry (of the first Feature) is ignored.</dd> 
<dt>poly</dt> 
<dd>A poly file as described in https://wiki.openstreetmap.org/wiki/Osmosis/Polygon_Filter_File_Format . This wiki page also mentions several sources for such poly files.</dd> 
<dt>osm</dt> 
<dd>An OSM file containing one or more multipolygon or boundary relation together with all the nodes and ways needed. Any OSM file format (XML, PBF, ...) supported by Osmium can be used here, but the correct suffix must be used, so the file format is detected correctly. Files for this can easily be obtained by searching for the area on OSM and then downloading the full relation using a URL like https://www.openstreetmap.org/api/0.6/relation/RELATION-ID/full . Or you can use <b>osmium getid -r</b> to get a specific relation from an OSM file. Note that both these approaches can get you very detailed boundaries which can take quite a while to cut out. Consider simplifying the boundary before use.</dd>
</dl>
<p>If there are several (multi)polygons in a poly file or OSM file, they will be merged. The (multi)polygons must not overlap, otherwise the result is undefined.</p> <h2>STRATEGIES</h2>
<p><b>osmium extract</b> can use different strategies for creating the extracts. Depending on the strategy different objects will end up in the extracts. The strategies differ in how much memory they need and how often they need to read the input file. The choice of strategy depends on how you want to use the generated extracts and how much memory and time you have.</p>
<p>The default strategy is <b>complete_ways</b>.</p>
<dl> 
<dt>Strategy <b>simple</b></dt> 
<dd>Runs in a single pass. The extract will contain all nodes inside the region and all ways referencing those nodes as well as all relations referencing any nodes or ways already included. Ways crossing the region boundary will not be reference-complete. Relations will not be reference-complete. This strategy is fast, because it reads the input only once, but the result is not enough for most use cases. It is the only strategy that will work when reading from a socket or pipe. This strategy will not work for history files.</dd> 
<dt>Strategy <b>complete_ways</b></dt> 
<dd>Runs in two passes. The extract will contain all nodes inside the region and all ways referencing those nodes as well as all nodes referenced by those ways. The extract will also contain all relations referenced by nodes inside the region or ways already included and, recursively, their parent relations. The ways are reference-complete, but the relations are not.</dd> 
<dt>Strategy <b>smart</b></dt> 
<dd>Runs in three passes. The extract will contain all nodes inside the region and all ways referencing those nodes as well as all nodes referenced by those ways. The extract will also contain all relations referenced by nodes inside the region or ways already included and, recursively, their parent relations. The extract will also contain all nodes and ways (and the nodes they reference) referenced by relations tagged “type=multipolygon” directly referencing any nodes in the region or ways referencing nodes in the region. The ways are reference-complete, and all multipolygon relations referencing nodes in the regions or ways that have nodes in the region are reference-complete. Other relations are not reference-complete.</dd>
</dl>
<p>For the <b>complete_ways</b> strategy you can set the option “-S relations=false” in which case no relations will be written to the output file.</p>
<p>The <b>smart</b> strategy allows the following strategy options:</p>
<p>Use “-S types=TYPE,...” to change the types of relations that should be reference-complete. Instead of just relations tagged “type=multipolygon”, you can either get all relations (use “-S types=any”) or give a list of types to the -S option: “-S types=multipolygon,route”. Note that especially boundary relations can be huge, so if you include them, be aware your result might be huge.</p>
<p>Use “-S complete-partial-relations=X” to force completion of partly completed relations. If this is set, all relations that have more than X percent of their members already in the extract will have their full set of members in the extract. So this allows completing almost complete relations. It can be useful for instance to make sure a boundary relation is complete even if some of it is outside the polygon used for extraction.</p>
<p>Use “-S tags=PATTERN,...” to only complete relations that have a tag matching one of the PATTERNs. So for example if you use “-S tags=landuse,natural=wood,natural=water” everything tagged landuse=* or natural=wood or natural=water is added to the result, but no other relations.</p>
<p>You can combine the “-S types”, “-S complete-partial-relations”, and “-S tags” options. The options will be interpreted as “(types OR complete-partial-relations) AND tags”.</p> <h2>DIAGNOSTICS</h2>
<p><b>osmium extract</b> exits with exit code</p>
<dl> 
<dt>0</dt> 
<dd>if everything went alright,</dd> 
<dt>1</dt> 
<dd>if there was an error processing the data, or</dd> 
<dt>2</dt> 
<dd>if there was a problem with the command line arguments, config file or polygon files.</dd>
</dl> <h2>MEMORY USAGE</h2>
<p>Memory usage of <b>osmium extract</b> depends on the number of extracts and on the strategy used. For the <i>simple</i> strategy it will at least be the number of extracts times the highest node ID used divided by 8. For the <i>complete_ways</i> twice that and for the <i>smart</i> strategy a bit more.</p>
<p>If you want to split a large file into many extracts, do this in several steps. First create several larger extracts and then split them again and again into smaller pieces.</p> <h2>LIMITS</h2>
<p>You can not have more than 500 extracts. Although chances are that you will be running out of memory long before that. See MEMORY USAGE.</p> <h2>EXAMPLES</h2>
<p>See the example config files in the <i>extract-example-config</i> directory. To try it:</p>
<dl> 
 
<dd> <pre>osmium extract -v -c extract-example-config/extracts.json \
    germany-latest.osm.pbf
    </pre> </dd>
</dl>
<p>Extract the city of Karlsruhe using a boundary polygon:</p>
<dl> 
 
<dd> <pre>osmium extract -p karlsruhe-boundary.osm.bz2 germany-latest.osm.pbf \
    -o karlsruhe.osm.pbf
    </pre> </dd>
</dl>
<p>Extract the city of Munich using a bounding box:</p>
<dl> 
 
<dd> <pre>osmium extract -b 11.35,48.05,11.73,48.25 germany-latest.osm.pbf \
    -o munich.osm.pbf
    </pre> </dd>
</dl> <h2>SEE ALSO</h2>
<ul> <li><b>osmium</b>(1), <b>osmium-file-formats</b>(5), <b>osmium-output-headers</b>(5), <b>osmium-getid</b>(1), <b>osmium-merge</b>(1)</li> <li><a href="https://osmcode.org/osmium-tool/">Osmium website</a></li>
</ul> <h2>COPYRIGHT</h2>
<p>Copyright (C) 2013-2026 Jochen Topf &lt;jochen@topf.org&gt;.</p>
<p>License GPLv3+: GNU GPL version 3 or later &lt;https://gnu.org/licenses/gpl.html&gt;. This is free software: you are free to change and redistribute it. There is NO WARRANTY, to the extent permitted by law.</p> <h2>CONTACT</h2>
<p>If you have any questions or want to report a bug, please go to https://osmcode.org/contact.html</p> <h2>AUTHORS</h2>
<p>Jochen Topf &lt;jochen@topf.org&gt;.</p>
