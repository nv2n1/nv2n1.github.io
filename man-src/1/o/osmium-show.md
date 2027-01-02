---
title: "osmium-show(1)"
name: "osmium-show"
section: "1"
letter: "o"
url: "/docs/linux/man/1-osmium-show/"
description: "osmium-show – show OSM file"
---

<p>osmium-show – show OSM file</p> <h2>SYNOPSIS</h2>
<pre><code>osmium show [OPTIONS] OSM-FILE</code></pre><h2>DESCRIPTION</h2>
<p>Show the contents of the <i>OSM-FILE</i> on STDOUT, usually in a pager. The output format can be set using the <b>output-format/-f</b> option, its shortcuts <b>-d</b> (debug format with colors), <b>-o</b> (OPL), or <b>-x</b> (XML), or the OSMIUM_SHOW_FORMAT environment variable.</p>
<p>The pager can be set with the OSMIUM_PAGER or the PAGER environment variable. If neither is set, the default less is used unless the option <b>--no-pager</b> is used. If the pager variables are set to an empty value or to cat, no pager is used. On Windows there is no pager support at all.</p>
<p>This commands reads its input file only once, ie. it can read from STDIN.</p> <h2>OPTIONS</h2>
<dl> 
<dt>-f, --output-format=FORMAT</dt> 
<dd>The format of the output file. Can be used to set the output file format if it can’t be autodetected from the output file name. <b>See osmium-file-formats</b>(5) or the libosmium manual for details.</dd> 
<dt>--no-pager</dt> 
<dd>Disable pager.</dd> 
<dt>-d, --format-debug</dt> 
<dd>Same as -f debug,color=true.</dd> 
<dt>-o, --format-opl</dt> 
<dd>Same as -f opl.</dd> 
<dt>-x, --format-xml</dt> 
<dd>Same as -f xml.</dd> 
<dt>-t, --object-type=TYPE</dt> 
<dd>Read only objects of given type (<i>node</i>, <i>way</i>, <i>relation</i>, <i>changeset</i>). By default all types are read. This option can be given multiple times.</dd>
</dl> <h2>COMMON OPTIONS</h2>
<dl> 
<dt>-h, --help</dt> 
<dd>Show usage help.</dd>
</dl> <h2>INPUT OPTIONS</h2>
<dl> 
<dt>-F, --input-format=FORMAT</dt> 
<dd>The format of the input file(s). Can be used to set the input format if it can’t be autodetected from the file name(s). This will set the format for all input files, there is no way to set the format for some input files only. See <b>osmium-file-formats</b>(5) or the libosmium manual for details.</dd>
</dl> <h2>DIAGNOSTICS</h2>
<p><b>osmium show</b> exits with exit code</p>
<dl> 
<dt>0</dt> 
<dd>if everything went alright,</dd> 
<dt>1</dt> 
<dd>if there was an error processing the data, or</dd> 
<dt>2</dt> 
<dd>if there was a problem with the command line arguments.</dd>
</dl> <h2>MEMORY USAGE</h2>
<p><b>osmium show</b> does all its work on the fly and doesn’t keep much data in main memory.</p> <h2>EXAMPLES</h2>
<p>Show an OSM file using the default pager and default format:</p>
<dl> 
 
<dd> <pre>osmium show norway.osm.pbf
    </pre> </dd>
</dl>
<p>Use more as a pager and only show relations:</p>
<dl> 
 
<dd> <pre>OSMIUM_PAGER=more osmium show -t r norway.osm.pbf
    </pre> </dd>
</dl>
<p>Show using XML format:</p>
<dl> 
 
<dd> <pre>osmium show -x norway.osm.pbf
    </pre> </dd>
</dl> <h2>SEE ALSO</h2>
<ul> <li><b>osmium</b>(1), <b>osmium-cat</b>(1), <b>osmium-file-formats</b>(5)</li> <li><a href="https://osmcode.org/osmium-tool/">Osmium website</a></li>
</ul> <h2>COPYRIGHT</h2>
<p>Copyright (C) 2013-2026 Jochen Topf &lt;jochen@topf.org&gt;.</p>
<p>License GPLv3+: GNU GPL version 3 or later &lt;https://gnu.org/licenses/gpl.html&gt;. This is free software: you are free to change and redistribute it. There is NO WARRANTY, to the extent permitted by law.</p> <h2>CONTACT</h2>
<p>If you have any questions or want to report a bug, please go to https://osmcode.org/contact.html</p> <h2>AUTHORS</h2>
<p>Jochen Topf &lt;jochen@topf.org&gt;.</p>
