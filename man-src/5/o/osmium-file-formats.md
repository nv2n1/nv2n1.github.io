---
title: "osmium-file-formats(5)"
name: "osmium-file-formats"
section: "5"
letter: "o"
url: "/docs/linux/man/5-osmium-file-formats/"
description: "osmium-file-formats – OSM file formats known to Osmium"
---

<p>osmium-file-formats – OSM file formats known to Osmium</p> <h2>FILE TYPES</h2>
<p>OSM uses three types of files for its main data:</p>
<dl> 
<dt><b>Data files</b></dt> 
<dd>These are the most common files. They contain the OSM data from a specific point in time. This can either be a planet file containing <i>all</i> OSM data or some kind of extract. At most one version of every object (node, way, or relation) is contained in this file. Deleted objects are <i>not</i> in this file. The usual suffix used is .osm.</dd> 
<dt><b>History files</b></dt> 
<dd>These files contain not only the current version of an object, but their history, too. So for any object (node, way, or relation) there can be zero or more versions in this file. Deleted objects can also be in this file. The usual suffix used is .osm or .osh. Because sometimes the same suffix is used as for normal data files (.osm) and because there is no clear indicator in the header, it is not always clear what type of file you have in front of you.</dd> 
<dt><b>Change files</b></dt> 
<dd>Sometimes called <i>diff files</i> or <i>replication diffs</i> these files contain the changes between one state of the OSM database and another state. Change files can contains several versions of an object and also deleted objects. The usual suffix used is .osc.</dd>
</dl>
<p>All these files have in common that they contain OSM objects (nodes, ways, and relations). History files and change files can contain several versions of the same object and also deleted objects, data files can’t.</p>
<p>Where possible, Osmium commands can handle all file types. For some commands only some file types make sense.</p> <h2>FORMATS</h2>
<p>The <b>osmium</b> command line tool supports all major OSM file formats plus some more. These are:</p>
<ul> <li>The classical XML format in the variants <i>.osm</i> (for data files), <i>.osh</i> (for data files with history) and <i>.osc</i> (for change files).</li> <li>The PBF binary format (usually with suffix <i>.osm.pbf</i> or just <i>.pbf</i>).</li> <li>The OPL format (usually with suffix <i>.osm.opl</i> or just <i>.opl</i>).</li> <li>The O5M/O5C format (usually with suffix <i>.o5m</i> or <i>.o5c</i>) (reading only).</li> <li>The “debug” format (usually with suffix <i>.osm.debug</i>) (writing only).</li>
</ul>
<p>In addition files in all formats except PBF can be compressed using <i>gzip</i> or <i>bzip2</i>. (Add <i>.gz</i> or <i>.bz2</i> suffixes, respectively.)</p> <h2>AUTODETECTION</h2>
<p>Which format a file has is usually autodetected from the file name suffix.</p>
<p>If this doesn’t work, either because you are reading from STDIN or writing to STDOUT, or because you have an unusual file name, you have to set the format manually. You can also set the format manually if you want to specify special format options.</p>
<p>Most <b>osmium</b> commands support the <b>--input-format/-F</b> and <b>--output-format/-f</b> options to set the format. They take a comma-separated list of arguments, the first is the format, further arguments set additional options.</p> <h2>SPECIAL FORMAT OPTIONS</h2>
<p>The following options can be added when writing OSM files:</p>
<dl> 
<dt>history=true/false</dt> 
<dd>Explicitly set whether this file allows multiple versions of the same object or not. By default set to true for <i>.osh</i> and <i>.osc</i> files, to false otherwise.</dd> 
<dt>xml_change_format=true/false</dt> 
<dd>Enable/disable XML change format. Same as <i>.osc</i>.</dd> 
<dt>force_visible_flag=true/false (<i>default: false</i>)</dt> 
<dd>Force writing of visible flag, even for normal OSM XML files.</dd> 
<dt>pbf_dense_nodes=true/false (<i>default: true</i>)</dt> 
<dd>Enable/disable DenseNodes format for PBF files.</dd> 
<dt>pbf_compression=none/zlib/lz4 (<i>default: zlib</i>)</dt> 
<dd>Set compression type in PBF files. zlib (or true) is the default and almost all files use this. none (or false) disables compression which will make writing files a bit faster, but the resulting files are 2 to 3 times bigger. The lz4 compression is not quite as good as zlib but much faster to compress and decompress, it is currently not supported by most OSM file readers.</dd> 
<dt>pbf_compression_level=...</dt> 
<dd>Set compression level for PBF. Available values and default depend on the compression type used, see the OSM File Formats Manual for details.</dd> 
<dt>add_metadata=true/false/... (<i>default: true</i>)</dt> 
<dd>Enable/disable writing of object metadata such as changeset id, username, etc. Disabling this will make files a bit smaller. This can also be set to other values, see the OSM File Formats Manual for details.</dd> 
<dt>locations_on_ways=true/false (<i>default: false</i>)</dt> 
<dd>Add node locations to way nodes. (PBF, XML, OPL only.)</dd> 
<dt>use_color=true/false (<i>default: false</i>)</dt> 
<dd>Output with ANSI colors. (DEBUG format only.)</dd> 
<dt>add_crc32=true/false (<i>default: false</i>)</dt> 
<dd>Add CRC32 checksum to all objects. (DEBUG format only.)</dd>
</dl> <h2>EXAMPLES</h2>
<p>Here are some examples:</p>
<dl> 
<dt>pbf</dt> 
<dd>PBF format.</dd> 
<dt>pbf,add_metadata=false</dt> 
<dd>PBF format, don’t write metadata</dd> 
<dt>osm.bz2</dt> 
<dd>XML format, compressed with bzip2.</dd> 
<dt>osc.gz</dt> 
<dd>OSM change file, compressed with gzip.</dd> 
<dt>osm.gz,xml_change_format=true</dt> 
<dd>OSM change file, compressed with gzip.</dd> 
<dt>osh.opl</dt> 
<dd>OSM history file in OPL format.</dd>
</dl> <h2>SEE ALSO</h2>
<ul> <li><b>osmium</b>(1)</li> <li><a href="https://osmcode.org/osmium-tool/">Osmium website</a></li> <li><a href="https://osmcode.org/file-formats-manual/">OSM File Formats Manual</a></li>
</ul> <h2>COPYRIGHT</h2>
<p>Copyright (C) 2013-2026 Jochen Topf &lt;jochen@topf.org&gt;.</p>
<p>License GPLv3+: GNU GPL version 3 or later &lt;https://gnu.org/licenses/gpl.html&gt;. This is free software: you are free to change and redistribute it. There is NO WARRANTY, to the extent permitted by law.</p> <h2>CONTACT</h2>
<p>If you have any questions or want to report a bug, please go to https://osmcode.org/contact.html</p> <h2>AUTHORS</h2>
<p>Jochen Topf &lt;jochen@topf.org&gt;.</p>
