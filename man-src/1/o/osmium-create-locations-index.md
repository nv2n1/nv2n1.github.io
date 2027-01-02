---
title: "osmium-create-locations-index(1)"
name: "osmium-create-locations-index"
section: "1"
letter: "o"
url: "/docs/linux/man/1-osmium-create-locations-index/"
description: "osmium-create-locations-index – create or update locations index from OSM file"
---

<p>osmium-create-locations-index – create or update locations index from OSM file</p> <h2>SYNOPSIS</h2>
<pre><code>osmium create-locations-index -i INDEX-FILE [OPTIONS] OSM-FILE</code></pre><h2>DESCRIPTION</h2>
<p>Create an index of all node locations from the OSM-FILE in the file INDEX-FILE.</p>
<p>If the INDEX-FILE exists, it will not be touched unless the <b>--update/-u</b> option is used.</p>
<p>Regardless of the size of the input file, this index will need about 8 * highest-node-id bytes on disk. For a current planet file this is more than 50 GBytes.</p>
<p>The index file format is compatible to the one created by “osmium add-location-to-ways -i dense_file_array,INDEX-FILE” and to the flatnode store created by osm2pgsql.</p>
<p>When the input file is a full history file or a change file, the last location encountered in the file for any ID ends up in the index. Usually this will be the newest location (from the node with the highest version).</p>
<p>This command will not work with negative node IDs.</p>
<p>This commands reads its input file only once, so it can be streamed, ie. it can read from STDIN.</p> <h2>OPTIONS</h2>
<dl> 
<dt>-i, --index-file=FILENAME</dt> 
<dd>The name of the index file.</dd> 
<dt>-u, --update</dt> 
<dd>Allow updating of existing file.</dd>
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
</dl> <h2>DIAGNOSTICS</h2>
<p><b>osmium create-locations-index</b> exits with exit code</p>
<dl> 
<dt>0</dt> 
<dd>if everything went alright,</dd> 
<dt>1</dt> 
<dd>if there was an error processing the data, or</dd> 
<dt>2</dt> 
<dd>if there was a problem with the command line arguments.</dd>
</dl> <h2>MEMORY USAGE</h2>
<p><b>osmium create-locations-index</b> will not use a lot of memory.</p> <h2>EXAMPLES</h2>
<p>Create node locations index from planet:</p>
<dl> 
 
<dd> <pre>osmium create-locations-index -i locations.idx planet.osm.pbf
    </pre> </dd>
</dl>
<p>Set a node location in the index using an input file in OPL format:</p>
<dl> 
 
<dd> <pre>echo &quot;n123 x-80.6042 y28.6083&quot; | \
    osmium create-locations-index -i locations.idx -F opl --update
    </pre> </dd>
</dl> <h2>SEE ALSO</h2>
<ul> <li><b>osmium</b>(1), <b>osmium-query-locations-index</b>(1), <b>osmium-file-formats</b>(5)</li> <li><a href="https://osmcode.org/osmium-tool/">Osmium website</a></li> <li><a href="https://wiki.openstreetmap.org/wiki/Osm2pgsql">osm2pgsql</a></li>
</ul> <h2>COPYRIGHT</h2>
<p>Copyright (C) 2013-2026 Jochen Topf &lt;jochen@topf.org&gt;.</p>
<p>License GPLv3+: GNU GPL version 3 or later &lt;https://gnu.org/licenses/gpl.html&gt;. This is free software: you are free to change and redistribute it. There is NO WARRANTY, to the extent permitted by law.</p> <h2>CONTACT</h2>
<p>If you have any questions or want to report a bug, please go to https://osmcode.org/contact.html</p> <h2>AUTHORS</h2>
<p>Jochen Topf &lt;jochen@topf.org&gt;.</p>
