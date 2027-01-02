---
title: "osmium-query-locations-index(1)"
name: "osmium-query-locations-index"
section: "1"
letter: "o"
url: "/docs/linux/man/1-osmium-query-locations-index/"
description: "osmium-query-locations-index – query node locations index"
---

<p>osmium-query-locations-index – query node locations index</p> <h2>SYNOPSIS</h2>
<p>osmium query-locations-index -i INDEX-FILE [OPTIONS] NODE-ID</p><p>osmium query-locations-index -i INDEX-FILE [OPTIONS] --dump</p><h2>DESCRIPTION</h2>
<p>Get the location of a node from an index created with <b>osmium</b> <b>create-locations-index</b> or dump the whole index into an OSM file.</p>
<p>The index file format is compatible to the one created by “osmium add-location-to-ways -i dense_file_array,INDEX-FILE” and to the flatnode store created by osm2pgsql.</p>
<p>This command will not work with negative node IDs.</p>
<p>Note that when the <b>--dump</b> option is used, metadata (like version, timestamp, etc.) is not written to the output file because it is all empty anyway. Use the <b>--output-format/-f</b> option with add_metadata=... to overwrite this.</p> <h2>OPTIONS</h2>
<dl> 
<dt>--dump</dt> 
<dd>Dump all node locations to an OSM file. Use the <b>--output/-o</b> and <b>--output-format/-f</b> options to set the file format to be used. Default is STDOUT and the OPL format, respectively.</dd> 
<dt>-i, --index-file=FILENAME</dt> 
<dd>The name of the index file.</dd>
</dl> <h2>COMMON OPTIONS</h2>
<dl> 
<dt>-h, --help</dt> 
<dd>Show usage help.</dd> 
<dt>-v, --verbose</dt> 
<dd>Set verbose mode. The program will output information about what it is doing to STDERR.</dd>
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
</dl> <h2>DIAGNOSTICS</h2>
<p><b>osmium query-locations-index</b> exits with exit code</p>
<dl> 
<dt>0</dt> 
<dd>if everything went alright and the node location was found,</dd> 
<dt>1</dt> 
<dd>if the node location was not found,</dd> 
<dt>2</dt> 
<dd>if there was a problem with the command line arguments.</dd>
</dl> <h2>MEMORY USAGE</h2>
<p><b>osmium query-locations-index</b> will not use a lot of memory.</p> <h2>EXAMPLES</h2>
<p>Get location of node 1234 from locations.idx:</p>
<dl> 
 
<dd> <pre>osmium query-locations-index -i locations.idx 1234
    </pre> </dd>
</dl>
<p>Dump contents of locations.idx into an OPL file:</p>
<dl> 
 
<dd> <pre>osmium query-locations-index -i locations.idx --dump -o nodes.opl
    </pre> </dd>
</dl> <h2>SEE ALSO</h2>
<ul> <li><b>osmium</b>(1), <b>osmium-create-locations-index</b>(1), <b>osmium-file-formats</b>(5), <b>osmium-output-headers</b>(5)</li> <li><a href="https://osmcode.org/osmium-tool/">Osmium website</a></li> <li><a href="https://wiki.openstreetmap.org/wiki/Osm2pgsql">osm2pgsql</a></li>
</ul> <h2>COPYRIGHT</h2>
<p>Copyright (C) 2013-2026 Jochen Topf &lt;jochen@topf.org&gt;.</p>
<p>License GPLv3+: GNU GPL version 3 or later &lt;https://gnu.org/licenses/gpl.html&gt;. This is free software: you are free to change and redistribute it. There is NO WARRANTY, to the extent permitted by law.</p> <h2>CONTACT</h2>
<p>If you have any questions or want to report a bug, please go to https://osmcode.org/contact.html</p> <h2>AUTHORS</h2>
<p>Jochen Topf &lt;jochen@topf.org&gt;.</p>
