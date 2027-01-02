---
title: "osmium-tags-filter(1)"
name: "osmium-tags-filter"
section: "1"
letter: "o"
url: "/docs/linux/man/1-osmium-tags-filter/"
description: "osmium-tags-filter – filter objects matching specified keys/tags"
---

<p>osmium-tags-filter – filter objects matching specified keys/tags</p> <h2>SYNOPSIS</h2>
<p>osmium tags-filter [OPTIONS] OSM-FILE FILTER-EXPRESSION...</p><p>osmium tags-filter [OPTIONS] --expressions=FILE OSM-FILE</p><h2>DESCRIPTION</h2>
<p>Get objects matching at least one of the specified expressions from the input and write them to the output. Expressions can either be specified on the command line or in an expressions file. See the <b>FILTER EXPRESSIONS</b> section for a description of the filter expression format.</p>
<p>All objects matching the expressions will be read from <i>OSM-FILE</i> and written to the output. All objects referenced from those objects will also be added to the output unless the option <b>--omit-referenced/-R</b> is used. This applies to nodes referenced in ways and members referenced in relations.</p>
<p>If the option <b>--omit-referenced/-R</b> is used, the input file is read only once, otherwise the input file will possibly be read up to three times.</p>
<p>Objects will be written out in the order they are found in the <i>OSM-FILE</i>.</p>
<p>The command will only work correctly on history files if the <b>--omit-referenced/-R</b> option is used. The command can not be used on change files.</p> <h2>OPTIONS</h2>
<dl> 
<dt>-e FILE, --expressions=FILE</dt> 
<dd>Read expressions from the specified file, one per line. Empty lines are ignored. Everything after the comment character (#) is also ignored. See the <b>FILTER EXPRESSIONS</b> section for further details.</dd> 
<dt>-i, --invert-match</dt> 
<dd>Invert the sense of matching. Exclude all objects with matching tags.</dd> 
<dt>-R, --omit-referenced</dt> 
<dd>Omit the nodes referenced from matching ways and members referenced from matching relations.</dd> 
<dt>-t, --remove-tags</dt> 
<dd>Remove tags from objects that are not matching the filter expression but are included to complete references (nodes in ways and members of relations). If an object is both matching the filter and used as a reference it will keep its tags.</dd>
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
</dl> <h2>FILTER EXPRESSIONS</h2>
<p>A filter expression specifies a tag or tags that should be found in the data and the type of object (node, way, or relation) that should be matched.</p>
<p>The object type(s) comes first, then a slash (/) and then the rest of the expression. Object types are specified as `n' (for nodes), `w' (for ways), `r' (for relations), and `a' (for areas - closed ways with 4 or more nodes and relations with type=multipolygon or type=boundary tag). Any combination of them can be used. If the object type is not specified, the expression matches all object types.</p>
<p>Some examples:</p>
<dl> 
<dt>n/amenity</dt> 
<dd>Matches all nodes with the key “amenity”.</dd> 
<dt>nw/highway</dt> 
<dd>Matches all nodes or ways with the key “highway”.</dd> 
<dt>/note</dt> 
<dd>Matches objects of any type with the key “note”.</dd> 
<dt>note</dt> 
<dd>Matches objects of any type with the key “note”.</dd> 
<dt>w/highway=primary</dt> 
<dd>Matches all ways with the key “highway” and value “primary”.</dd> 
<dt>w/highway!=primary</dt> 
<dd>Matches all ways with the key “highway” and a value other than “primary”.</dd> 
<dt>r/type=multipolygon,boundary</dt> 
<dd>Matches all relations with key “type” and value “multipolygon” or “boundary”.</dd> 
<dt>w/name,name:de=Kastanienallee,Kastanienstrasse</dt> 
<dd>Matches any way with a “name” or “name:de” tag with the value “Kastanienallee” or “Kastanienstrasse”.</dd> 
<dt>n/addr:*</dt> 
<dd>Matches all nodes with any key starting with “addr:”</dd> 
<dt>n/name=*Paris</dt> 
<dd>Matches all nodes with a name that contains the word “Paris”.</dd> 
<dt>a/building</dt> 
<dd>Matches any closed ways with 4 or more nodes or relations tagged “building”. Relations must also have a tag “type=multipolygon” or “type=boundary”.</dd>
</dl>
<p>If there is no equal sign (“=”) in the expression only keys are matched and values can be anything. If there is an equal sign (“=”) in the expression, the key is to the left and the value to the right. An exclamation sign (“!”) before the equal sign means: A tag with that key, but not the value(s) to the right of the equal sign. A leading or trailing asterisk (“*”) can be used for substring or prefix matching, respectively. Commas (“,”) can be used to separate several keys or values.</p>
<p>All filter expressions are case-sensitive. There is no way to escape the special characters such as “=”, “*” and “,”. You can not mix comma-expressions and “*”-expressions.</p>
<p>The filter expressions specified in a file and/or on the command line are matched in the order they are given. To achieve best performance, put expressions expected to match more often first.</p>
<p>Area matches (with leading “a/”) do not check whether the matched object is a valid (multi)polygon, they only check whether an object might possibly be turned into a (multi)polygon. This is the case for all closed ways (where the first and last node are the same) with 4 or more nodes and for all relations that have an additional “type=multipolygon” or “type=boundary” tag.</p> <h2>DIAGNOSTICS</h2>
<p><b>osmium tags-filter</b> exits with exit code</p>
<dl> 
<dt>0</dt> 
<dd>if everything went alright,</dd> 
<dt>1</dt> 
<dd>if there was an error processing the data, or</dd> 
<dt>2</dt> 
<dd>if there was a problem with the command line arguments.</dd>
</dl> <h2>MEMORY USAGE</h2>
<p><b>osmium tags-filter</b> does all its work on the fly and only keeps tables of object IDs it needs in main memory. If the <b>--omit-referenced/-R</b> option is used, no IDs are kept in memory.</p> <h2>EXAMPLES</h2>
<p>Get all amenity nodes from the Berlin PBF file:</p>
<dl> 
 
<dd> <pre>osmium tags-filter -o amenties.osm.pbf berlin.osm.pbf n/amenity
    </pre> </dd>
</dl>
<p>Get all objects (nodes, ways, or relations) with a note tag:</p>
<dl> 
 
<dd> <pre>osmium tags-filter -R -o notes.osm.pbf berlin.osm.pbf note
    </pre> </dd>
</dl>
<p>Get all nodes and ways with a highway tag and all relations tagged with type=restriction plus all referenced objects:</p>
<dl> 
 
<dd> <pre>osmium tags-filter -o filtered.osm.pbf planet.osm.pbf \
    nw/highway r/type=restriction
    </pre> </dd>
</dl> <h2>SEE ALSO</h2>
<ul> <li><b>osmium</b>(1), <b>osmium-file-formats</b>(5), <b>osmium-output-headers</b>(5)</li> <li><a href="https://osmcode.org/osmium-tool/">Osmium website</a></li>
</ul> <h2>COPYRIGHT</h2>
<p>Copyright (C) 2013-2026 Jochen Topf &lt;jochen@topf.org&gt;.</p>
<p>License GPLv3+: GNU GPL version 3 or later &lt;https://gnu.org/licenses/gpl.html&gt;. This is free software: you are free to change and redistribute it. There is NO WARRANTY, to the extent permitted by law.</p> <h2>CONTACT</h2>
<p>If you have any questions or want to report a bug, please go to https://osmcode.org/contact.html</p> <h2>AUTHORS</h2>
<p>Jochen Topf &lt;jochen@topf.org&gt;.</p>
