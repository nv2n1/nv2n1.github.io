---
title: "osmium-changeset-filter(1)"
name: "osmium-changeset-filter"
section: "1"
letter: "o"
url: "/docs/linux/man/1-osmium-changeset-filter/"
description: "osmium-changeset-filter – filter changesets from OSM changeset file"
---

<p>osmium-changeset-filter – filter changesets from OSM changeset file</p> <h2>SYNOPSIS</h2>
<pre><code>osmium changeset-filter [OPTIONS] OSM-CHANGESET-FILE</code></pre><h2>DESCRIPTION</h2>
<p>Copy the changesets matching all the given criteria to the output. Matching criteria are given through command line options.</p>
<p>This commands reads its input file only once and writes its output file in one go so it can be streamed, ie. it can read from STDIN and write to STDOUT.</p> <h2>FILTER OPTIONS</h2>
<dl> 
<dt>-a, --after=TIMESTAMP</dt> 
<dd>Only copy changesets closed after the given time. This will always include all open changesets.</dd> 
<dt>-b, --before=TIMESTAMP</dt> 
<dd>Only copy changesets created before the given time.</dd> 
<dt>-B, --bbox=LONG1,LAT1,LONG2,LAT2</dt> 
<dd>Only copy changesets with a bounding box overlapping the specified box. The coordinates LONG1,LAT1 are from one arbitrary corner, the coordinates LONG2,LAT2 are from the opposite corner.</dd> 
<dt>-c, --with-changes</dt> 
<dd>Only copy changesets with changes.</dd> 
<dt>-C, --without-changes</dt> 
<dd>Only copy changesets without changes.</dd> 
<dt>-d, --with-discussion</dt> 
<dd>Only copy changesets with discussions, ie changesets with at least one comment.</dd> 
<dt>-D, --without-discussion</dt> 
<dd>Only copy changesets without discussions, ie changesets without any comments.</dd> 
<dt>--open</dt> 
<dd>Only copy open changesets.</dd> 
<dt>--closed</dt> 
<dd>Only copy closed changesets.</dd> 
<dt>-u, --user=USER</dt> 
<dd>Only copy changesets by the given user name.</dd> 
<dt>-U, --uid=UID</dt> 
<dd>Only copy changesets by the given user ID.</dd>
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
<p><b>osmium changeset-filter</b> exits with exit code</p>
<dl> 
<dt>0</dt> 
<dd>if everything went alright,</dd> 
<dt>1</dt> 
<dd>if there was an error processing the data, or</dd> 
<dt>2</dt> 
<dd>if there was a problem with the command line arguments.</dd>
</dl> <h2>MEMORY USAGE</h2>
<p><b>osmium changeset-filter</b> does all its work on the fly and doesn’t keep much data in main memory.</p> <h2>EXAMPLES</h2>
<p>To see all changesets by user “foo”:</p>
<dl> 
 
<dd> <pre>osmium changeset-filter -u foo -f debug changesets.osm.bz2
    </pre> </dd>
</dl>
<p>To create an OPL file containing only open changesets:</p>
<dl> 
 
<dd> <pre>osmium changeset-filter --open -o open-changesets.opl.bz2 changesets.osm.bz2
    </pre> </dd>
</dl> <h2>SEE ALSO</h2>
<ul> <li><b>osmium</b>(1), <b>osmium-file-formats</b>(5), <b>osmium-output-headers</b>(5)</li> <li><a href="https://osmcode.org/osmium-tool/">Osmium website</a></li>
</ul> <h2>COPYRIGHT</h2>
<p>Copyright (C) 2013-2026 Jochen Topf &lt;jochen@topf.org&gt;.</p>
<p>License GPLv3+: GNU GPL version 3 or later &lt;https://gnu.org/licenses/gpl.html&gt;. This is free software: you are free to change and redistribute it. There is NO WARRANTY, to the extent permitted by law.</p> <h2>CONTACT</h2>
<p>If you have any questions or want to report a bug, please go to https://osmcode.org/contact.html</p> <h2>AUTHORS</h2>
<p>Jochen Topf &lt;jochen@topf.org&gt;.</p>
