---
title: "osmium-fileinfo(1)"
name: "osmium-fileinfo"
section: "1"
letter: "o"
url: "/docs/linux/man/1-osmium-fileinfo/"
description: "osmium-fileinfo – show information about an OSM file"
---

<p>osmium-fileinfo – show information about an OSM file</p> <h2>SYNOPSIS</h2>
<pre><code>osmium fileinfo [OPTIONS] OSM-FILE</code></pre><h2>DESCRIPTION</h2>
<p>Shows various information about OSM files such as the file type, bounding boxes in the header, etc.</p>
<p>This command will usually only read the file header. Use the <b>--extended/-e</b> option to show more information.</p>
<p>Normally this command will output the data in human readable form. If the <b>--json/-j</b> option is used, the output will be in JSON format instead.</p>
<p>If the <b>--get/-g</b> option is used, only the value of the named variable will be printed.</p>
<p>The output is split into four sections:</p>
<dl> 
<dt>File</dt> 
<dd>This section shows the information available without opening the file itself. It contains the file name, the format deduced from the file name, the compression used and the size of the file in bytes.</dd> 
<dt>Header</dt> 
<dd>This section shows the information available from the header of the file (if available, OPL files have no header). Any available bounding boxes are shown as well as header options such as the generator and file format version.</dd> 
<dt>Data</dt> 
<dd>This section shows the information available from reading the whole file. It is only shown if the <b>--extended/-e</b> option was used. It shows the actual bounding box calculated from the nodes in the file, the first and last timestamp of all objects in the file, a CRC32 checksum of the data in the file, the number of changesets, nodes, ways, and relations found in the file, whether the objects in the file were ordered by type (nodes, then ways, then relations) and id, and whether there were multiple versions of the same object in the file (history files and change files can have that). See the <b>osmium-sort</b>(1) man page for details of the expected ordering.</dd> 
<dt>Metadata</dt> 
<dd>This section shows which metadata attributes are used in the file. It contains information which attributes are used by all objects in the file and which are only used by some objects. This section is only shown if the <b>--extended/-e</b> option was used because the whole file has to be read.</dd>
</dl>
<p>This commands reads its input file only once, ie. it can read from STDIN.</p> <h2>OPTIONS</h2>
<dl> 
<dt>-c, --crc</dt> 
<dd>Calculate the CRC32. This is the default if you use the JSON output format.</dd> 
<dt>--no-crc</dt> 
<dd>Do not calculate the CRC32. This is the default unless you use the JSON output format.</dd> 
<dt>-e, --extended</dt> 
<dd>Read the complete file and show additional information. The default is to read only the header of the file.</dd> 
<dt>-g, --get=VARIABLE</dt> 
<dd>Get value of VARIABLE. Can not be used together with <b>--json/-j</b>.</dd> 
<dt>-G, --show-variables</dt> 
<dd>Show a list of all variable names.</dd> 
<dt>-j, --json</dt> 
<dd>Output in JSON format. Can not be used together with <b>--get/-g</b>.</dd> 
<dt>-t, --object-type=TYPE</dt> 
<dd>Read only objects of given type (<i>node</i>, <i>way</i>, <i>relation</i>, <i>changeset</i>). By default all types are read. This option can be given multiple times. This only takes effect if the <b>--extended/-e</b> option is also used.</dd>
</dl> <h2>COMMON OPTIONS</h2>
<dl> 
<dt>-h, --help</dt> 
<dd>Show usage help.</dd> 
<dt>-v, --verbose</dt> 
<dd>Set verbose mode. The program will output information about what it is doing to STDERR.</dd> 
<dt>--progress</dt> 
<dd>Show progress bar. Usually a progress bar is only displayed if STDOUT and STDERR are detected to be TTY. With this option a progress bar is always shown. Note that a progress bar will never be shown when reading from STDIN or a pipe.</dd> 
<dt>--no-progress</dt> 
<dd>Do not show progress bar. Usually a progress bar is displayed if STDOUT and STDERR are detected to be a TTY. With this option the progress bar is suppressed. Note that a progress bar will never be shown when reading from STDIN or a pipe.</dd>
</dl> <h2>INPUT OPTIONS</h2>
<dl> 
<dt>-F, --input-format=FORMAT</dt> 
<dd>The format of the input file(s). Can be used to set the input format if it can’t be autodetected from the file name(s). This will set the format for all input files, there is no way to set the format for some input files only. See <b>osmium-file-formats</b>(5) or the libosmium manual for details.</dd>
</dl> <h2>VARIABLES</h2>
<p>The following variables are available:</p>
<dl> 
 
<dd> <pre>file.name - STRING
file.format - STRING: XML|PBF
file.compression - STRING: none|bzip2|gzip
file.size - INTEGER (always 0 when reading from STDIN)
header.boxes - STRING (could be multiline)
header.with_history - BOOL (yes|no)
header.option.generator - STRING
header.option.version - STRING
header.option.pbf_dense_nodes - BOOL (yes|no)
header.option.osmosis_replication_timestamp - STRING with TIMESTAMP
header.option.osmosis_replication_sequence_number - INTEGER
header.option.osmosis_replication_base_url - STRING
data.bbox - BOX
    (in JSON as nested ARRAY with coordinates)
data.timestamp.first - STRING with TIMESTAMP
data.timestamp.last - STRING with TIMESTAMP
data.objects_ordered - BOOL (yes|no)
data.multiple_versions - STRING (yes|no|unknown)
    (in JSON as BOOL and missing if &quot;unknown&quot;)
data.crc32 - STRING with 8 hex digits
data.count.nodes - INTEGER
data.count.ways - INTEGER
data.count.relations - INTEGER
data.count.changesets - INTEGER
data.minid.nodes - INTEGER
data.minid.ways - INTEGER
data.minid.relations - INTEGER
data.minid.changesets - INTEGER
data.maxid.nodes - INTEGER
data.maxid.ways - INTEGER
data.maxid.relations - INTEGER
data.maxid.changesets - INTEGER
data.buffers.count - INTEGER
data.buffers.size - INTEGER
data.buffers.capcity - INTEGER
metadata.all_objects.version - BOOL (yes|no)
metadata.all_objects.timestamp - BOOL (yes|no)
metadata.all_objects.changeset - BOOL (yes|no)
metadata.all_objects.uid - BOOL (yes|no)
metadata.all_objects.user - BOOL (yes|no)
metadata.some_objects.version - BOOL (yes|no)
metadata.some_objects.timestamp - BOOL (yes|no)
metadata.some_objects.changeset - BOOL (yes|no)
metadata.some_objects.uid - BOOL (yes|no)
metadata.some_objects.user - BOOL (yes|no)
    </pre> </dd>
</dl>
<p>All timestamps are in the usual OSM ISO format yy-mm-ddThh::mm::ssZ. Boxes are in the format (xmin, ymin, xmax, ymax).</p>
<p>There are two variables for each metadata field. The metadata.all_objects.* variables are true if all objects in the file have the attribute. The metadata.some_objects.* variables are true if at least one object in the file has the attribute. Please note that objects last modified by anonymous users (until 2007) do not have user and uid attributes and can lead to wrong results.</p> <h2>DIAGNOSTICS</h2>
<p><b>osmium fileinfo</b> exits with exit code</p>
<dl> 
<dt>0</dt> 
<dd>if everything went alright,</dd> 
<dt>1</dt> 
<dd>if there was an error processing the data, or</dd> 
<dt>2</dt> 
<dd>if there was a problem with the command line arguments.</dd>
</dl> <h2>MEMORY USAGE</h2>
<p><b>osmium fileinfo</b> does all its work on the fly and doesn’t keep much data in main memory.</p> <h2>SEE ALSO</h2>
<ul> <li><b>osmium</b>(1), <b>osmium-file-formats</b>(5), <b>osmium-sort</b>(1)</li> <li><a href="https://osmcode.org/osmium-tool/">Osmium website</a></li>
</ul> <h2>COPYRIGHT</h2>
<p>Copyright (C) 2013-2026 Jochen Topf &lt;jochen@topf.org&gt;.</p>
<p>License GPLv3+: GNU GPL version 3 or later &lt;https://gnu.org/licenses/gpl.html&gt;. This is free software: you are free to change and redistribute it. There is NO WARRANTY, to the extent permitted by law.</p> <h2>CONTACT</h2>
<p>If you have any questions or want to report a bug, please go to https://osmcode.org/contact.html</p> <h2>AUTHORS</h2>
<p>Jochen Topf &lt;jochen@topf.org&gt;.</p>
