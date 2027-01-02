---
title: "osmium-tags-count(1)"
name: "osmium-tags-count"
section: "1"
letter: "o"
url: "/docs/linux/man/1-osmium-tags-count/"
description: "osmium-tags-count – count keys/tags"
---

<p>osmium-tags-count – count keys/tags</p> <h2>SYNOPSIS</h2>
<p>osmium tags-count [OPTIONS] OSM-FILE [TAG-EXPRESSION...]</p><p>osmium tags-count [OPTIONS] --expressions=FILE OSM-FILE</p><h2>DESCRIPTION</h2>
<p>Count how often keys or tags appear in the input file. If the only command line argument is an OSM file, all keys in this file are counted. If there are one or more tag expressions on the command line, only the keys and tags matching those expressions are counted.</p>
<p>See the <b>TAG EXPRESSIONS</b> section for a description of the expression format.</p>
<p>The output has one line per key/tag found. Each line contains the count, the tag key, and the tag value (if matching tags) separated by TAB characters. Tag keys and values are surrounded by double quotes. Any double quotes in the keys and values are doubled.</p> <h2>OPTIONS</h2>
<dl> 
<dt>-e FILE, --expressions=FILE</dt> 
<dd>Read expressions from the specified file, one per line. Empty lines are ignored. Everything after the comment character (#) is also ignored. See the <b>TAG EXPRESSIONS</b> section for further details.</dd> 
<dt>-m COUNT, --min-count=COUNT</dt> 
<dd>The minimum count that should be in the output. Used when you are only interested in common keys/tags.</dd> 
<dt>-M COUNT, --max-count=COUNT</dt> 
<dd>The maximum count that should be in the output. Used when you are only interested in rare keys/tags.</dd> 
<dt>-s SORT, --sort=SORT</dt> 
<dd>Sort order. Order by “count-asc”, “count-desc”, “name-asc”, or “name-desc”. Default is “count-desc”.</dd> 
<dt>-t, --object-type=TYPE</dt> 
<dd>Read only objects of given type (<i>node</i>, <i>way</i>, <i>relation</i>). By default all types are read. This option can be given multiple times.</dd>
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
<dt>-o, --output=FILE</dt> 
<dd>Name of the output file. Default is `-' (STDOUT).</dd> 
<dt>-O, --overwrite</dt> 
<dd>Allow an existing output file to be overwritten. Normally <b>osmium</b> will refuse to write over an existing file.</dd>
</dl> <h2>TAG EXPRESSIONS</h2>
<p>A filter expression specifies one or more keys and/or tags that should be counted in the data.</p>
<p>Some examples:</p>
<dl> 
<dt>amenity</dt> 
<dd>Matches the key “amenity”.</dd> 
<dt>highway=primary</dt> 
<dd>Matches the tag with key “highway” and value “primary”.</dd> 
<dt>highway!=primary</dt> 
<dd>Matches any tag with key “highway” and a value other than “primary”.</dd> 
<dt>type=multipolygon,boundary</dt> 
<dd>Matches any tag with key “type” and value “multipolygon” or “boundary”.</dd> 
<dt>name,name:de=Kastanienallee,Kastanienstrasse</dt> 
<dd>Matches any tag with the key “name” or “name:de” with the value “Kastanienallee” or “Kastanienstrasse”.</dd> 
<dt>addr:*</dt> 
<dd>Matches tags with keys starting with “addr:”</dd> 
<dt>name=*Paris</dt> 
<dd>Matches all tags with key “name” and a value that contains the word “Paris”.</dd>
</dl>
<p>If there is no equal sign (“=”) in the expression only keys are matched and values can be anything. If there is an equal sign (“=”) in the expression, the key is to the left and the value to the right. An exclamation sign (“!”) before the equal sign means: A tag with that key, but not the value(s) to the right of the equal sign. A leading or trailing asterisk (“*”) can be used for substring or prefix matching, respectively. Commas (“,”) can be used to separate several keys or values.</p>
<p>All filter expressions are case-sensitive. There is no way to escape the special characters such as “=”, “*” and “,”. You can not mix comma-expressions and “*”-expressions.</p>
<p>The filter expressions specified in a file and/or on the command line are matched in the order they are given. To achieve best performance, put expressions expected to match more often first.</p> <h2>DIAGNOSTICS</h2>
<p><b>osmium tags-count</b> exits with exit code</p>
<dl> 
<dt>0</dt> 
<dd>if everything went alright,</dd> 
<dt>1</dt> 
<dd>if there was an error processing the data, or</dd> 
<dt>2</dt> 
<dd>if there was a problem with the command line arguments.</dd>
</dl> <h2>MEMORY USAGE</h2>
<p><b>osmium tags-count</b> keeps all counters in memory. For a large OSM file and unrestricted keys or, worse, tags, this can use quite a lot of memory. (Counting all tags on a full planet file will use about 16 GByte RAM.)</p>
<p>Use the filter expressions to restrict the counting to the keys or tags you are actually interested in.</p> <h2>EXAMPLES</h2>
<p>Count all keys in Spain and display most common keys first:</p>
<dl> 
 
<dd> <pre>osmium tags-count spain.osm.pbf
    </pre> </dd>
</dl>
<p>Count all building keys in Madrid:</p>
<dl> 
 
<dd> <pre>osmium tags-count madrid.osm.pbf building
    </pre> </dd>
</dl>
<p>Count all building tags on ways in Madrid, order by name:</p>
<dl> 
 
<dd> <pre>osmium tags-count -t way --sort=name-asc madrid.osm.pbf 'building=*'
    </pre> </dd>
</dl>
<p>Count all relation types in Sevilla that appear at least 100 times:</p>
<dl> 
 
<dd> <pre>osmium tags-count -t relation -m 100 sevilla.osm.pbf 'type=*'
    </pre> </dd>
</dl>
<p>Count all tags in the input file. Note that this might need quite a lot of memory!</p>
<dl> 
 
<dd> <pre>osmium tags-count input.osm.pbf '*=*'
    </pre> </dd>
</dl> <h2>SEE ALSO</h2>
<ul> <li><b>osmium</b>(1), <b>osmium-file-formats</b>(5)</li> <li><a href="https://osmcode.org/osmium-tool/">Osmium website</a></li> <li><a href="https://github.com/taginfo/taginfo/">Taginfo</a></li>
</ul> <h2>COPYRIGHT</h2>
<p>Copyright (C) 2013-2026 Jochen Topf &lt;jochen@topf.org&gt;.</p>
<p>License GPLv3+: GNU GPL version 3 or later &lt;https://gnu.org/licenses/gpl.html&gt;. This is free software: you are free to change and redistribute it. There is NO WARRANTY, to the extent permitted by law.</p> <h2>CONTACT</h2>
<p>If you have any questions or want to report a bug, please go to https://osmcode.org/contact.html</p> <h2>AUTHORS</h2>
<p>Jochen Topf &lt;jochen@topf.org&gt;.</p>
