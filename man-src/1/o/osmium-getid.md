---
title: "osmium-getid(1)"
name: "osmium-getid"
section: "1"
letter: "o"
url: "/docs/linux/man/1-osmium-getid/"
description: "osmium-getid – get objects from OSM file by ID"
---

<p>osmium-getid – get objects from OSM file by ID</p> <h2>SYNOPSIS</h2>
<p>osmium getid [OPTIONS] OSM-FILE ID...</p><p>osmium getid [OPTIONS] OSM-FILE -i ID-FILE</p><p>osmium getid [OPTIONS] OSM-FILE -I ID-OSM-FILE</p><h2>DESCRIPTION</h2>
<p>Get objects with the given IDs from the input and write them to the output.</p>
<p>IDs can be given on the command line (first case in synopsis), or read from text files with one ID per line (second case in synopsis), or read from OSM files (third cases in synopsis). A mixture of these cases is also allowed.</p>
<p>All objects with these IDs will be read from <i>OSM-FILE</i> and written to the output. If the option <b>--add-referenced/-r</b> is used all objects referenced from those objects will also be added to the output.</p>
<p>Objects will be written out in the order they are found in the <i>OSM-FILE</i>.</p>
<p>If the option <b>--add-referenced/-r</b> is <i>not</i> used, the input file is read only once, if it is used, the input file will possibly be read up to three times.</p>
<p>On the command line or in the ID file, the IDs have the form: <i>TYPE-LETTER</i> <i>NUMBER</i>. The type letter is `n' for nodes, `w' for ways, and `r' for relations. If there is no type letter, `n' for nodes is assumed (or whatever the <b>--default-type</b> option says). So “n13 w22 17 r21” will match the nodes 13 and 17, the way 22 and the relation 21.</p>
<p>The order in which the IDs appear does not matter. Identical IDs can appear multiple times on the command line or in the ID file(s).</p>
<p>On the command line, the list of IDs can be in separate arguments or in a single argument separated by spaces, tabs, commas (,), semicolons (;), forward slashes (/) or pipe characters (|).</p>
<p>In an ID file (option <b>--id-file/-i</b>) each line must start with an ID in the format described above. Leading space characters in the line are ignored. Lines can optionally contain a space character or a hash sign (`#') after the ID. Any characters after that are ignored. (This also allows files in OPL format to be read.) Empty lines are ignored.</p>
<p>Note that all objects will be taken from the <i>OSM-FILE</i>, the <i>ID-OSM-FILE</i> is only used to detect which objects to get. This might matter if there are different object versions in the different files.</p>
<p>The <i>OSM-FILE</i> can not be a history file unless the <b>--with-history/-H</b> option is used. Then all versions of the objects will be copied to the output.</p>
<p>If referenced objects are missing from the input file, the type and IDs of those objects is written out to STDERR at the end of the program unless the <b>--with-history/-H</b> option was given.</p>
<p>This command will not work with negative IDs.</p> <h2>OPTIONS</h2>
<dl> 
<dt>--default-type=TYPE</dt> 
<dd>Use TYPE (`node', `way', or `relation') for IDs without a type prefix (default: `node'). It is also allowed to just use the first character of the type here.</dd> 
<dt>-H, --with-history</dt> 
<dd>Make this program work on history files. This is only needed when using the <b>-r</b> option.</dd> 
<dt>-i, --id-file[=FILE]</dt> 
<dd>Read IDs from text file instead of from the command line. Use the special name “-” to read from <i>STDIN</i>. Each line of the file must start with an ID in the format described above. Lines can optionally contain a space character or a hash sign (`#') after the ID. This character and all following characters are ignored. (This allows files in OPL format to be read.) Empty lines are also ignored. This option can be used multiple times.</dd> 
<dt>-I, --id-osm-file=OSMFILE</dt> 
<dd>Like <b>--id-file/-i</b> but get the IDs from an OSM file. This option can be used multiple times.</dd> 
<dt>-r, --add-referenced</dt> 
<dd>Recursively find all objects referenced by the objects of the given IDs and include them in the output. This only works correctly on non-history files unless the -H option is also used.</dd> 
<dt>-t, --remove-tags</dt> 
<dd>Remove tags from objects that are not explicitly requested but are only included to complete references (nodes in ways and members of relations). If an object is both requested and used as a reference it will keep its tags. You also need <b>--add-referenced/-r</b> for this to make sense.</dd> 
<dt>--verbose-ids</dt> 
<dd>Also print all requested and missing IDs. This is usually disabled, because the lists can get quite long. (This option implies <b>--verbose</b>.)</dd>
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
<p><b>osmium getid</b> exits with exit code</p>
<dl> 
<dt>0</dt> 
<dd>if all IDs were found</dd> 
<dt>1</dt> 
<dd>if there was an error processing the data or not all IDs were found, (this is only detected if the <b>--with-history/-H</b> option was not used),</dd> 
<dt>2</dt> 
<dd>if there was a problem with the command line arguments.</dd>
</dl> <h2>MEMORY USAGE</h2>
<p><b>osmium getid</b> does all its work on the fly and only keeps a table of all IDs it needs in main memory.</p> <h2>EXAMPLES</h2>
<p>Output nodes 17 and 1234, way 42, and relation 111 to STDOUT in OPL format:</p>
<dl> 
 
<dd> <pre>osmium getid -f opl planet.osm.pbf n1234 w42 n17 r111
    </pre> </dd>
</dl> <h2>SEE ALSO</h2>
<ul> <li><b>osmium</b>(1), <b>osmium-getparents</b>(1), <b>osmium-removeid</b>(1), <b>osmium-file-formats</b>(5), <b>osmium-output-headers</b>(5)</li> <li><a href="https://osmcode.org/osmium-tool/">Osmium website</a></li>
</ul> <h2>COPYRIGHT</h2>
<p>Copyright (C) 2013-2026 Jochen Topf &lt;jochen@topf.org&gt;.</p>
<p>License GPLv3+: GNU GPL version 3 or later &lt;https://gnu.org/licenses/gpl.html&gt;. This is free software: you are free to change and redistribute it. There is NO WARRANTY, to the extent permitted by law.</p> <h2>CONTACT</h2>
<p>If you have any questions or want to report a bug, please go to https://osmcode.org/contact.html</p> <h2>AUTHORS</h2>
<p>Jochen Topf &lt;jochen@topf.org&gt;.</p>
