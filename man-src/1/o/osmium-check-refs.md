---
title: "osmium-check-refs(1)"
name: "osmium-check-refs"
section: "1"
letter: "o"
url: "/docs/linux/man/1-osmium-check-refs/"
description: "osmium-check-refs – check referential integrity of OSM file"
---

<p>osmium-check-refs – check referential integrity of OSM file</p> <h2>SYNOPSIS</h2>
<pre><code>osmium check-refs [OPTIONS] OSM-DATA-FILE</code></pre><h2>DESCRIPTION</h2>
<p>Ways in OSM files refer to OSM nodes; relations refer to nodes, ways, or other relations. This command checks whether all objects <i>referenced</i> in the input file are also <i>present</i> in the input file.</p>
<p>Referential integrity is often broken in extracts. This can lead to problems with some uses of the OSM data. Use this command to make sure your data is good.</p>
<p>If the option <b>--check-relations/-r</b> is not given, this command will only check if all nodes referenced in ways are in the file, with the option, relations will also be checked.</p>
<p>This command expects the input file to be ordered in the usual way: First nodes in order of ID, then ways in order of ID, then relations in order of ID. Negative IDs are allowed, they must be ordered before the positive IDs. See the <b>osmium-sort</b>(1) man page for details of the ordering.</p>
<p>This command will only work for OSM data files, not OSM history files or change files.</p>
<p>This commands reads its input file only once, ie. it can read from STDIN.</p> <h2>OPTIONS</h2>
<dl> 
<dt>-i, --show-ids</dt> 
<dd>Print all missing IDs to STDOUT. If you don’t specify this option, only a summary is shown.</dd> 
<dt>-r, --check-relations</dt> 
<dd>Also check referential integrity of relations. Without this option, only nodes in ways are checked.</dd>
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
</dl> <h2>MEMORY USAGE</h2>
<p><b>osmium check-refs</b> will do the check in one pass through the input data. It needs enough main memory to store all temporary data.</p>
<p>Largest memory need will be about 1 bit for each node ID, that’s roughly 860 MB these days (February 2020). With the <b>--check-relations/-r</b> option memory use will be a bit bigger.</p> <h2>DIAGNOSTICS</h2>
<p><b>osmium check-refs</b> exits with exit code</p>
<dl> 
<dt>0</dt> 
<dd>if all references are satisfied</dd> 
<dt>1</dt> 
<dd>if there was an error processing the data or some references were not satisfied, or</dd> 
<dt>2</dt> 
<dd>if there was a problem with the command line arguments.</dd>
</dl> <h2>SEE ALSO</h2>
<ul> <li><b>osmium</b>(1), <b>osmium-file-formats</b>(5), <b>osmium-sort</b>(1)</li> <li><a href="https://osmcode.org/osmium-tool/">Osmium website</a></li>
</ul> <h2>COPYRIGHT</h2>
<p>Copyright (C) 2013-2026 Jochen Topf &lt;jochen@topf.org&gt;.</p>
<p>License GPLv3+: GNU GPL version 3 or later &lt;https://gnu.org/licenses/gpl.html&gt;. This is free software: you are free to change and redistribute it. There is NO WARRANTY, to the extent permitted by law.</p> <h2>CONTACT</h2>
<p>If you have any questions or want to report a bug, please go to https://osmcode.org/contact.html</p> <h2>AUTHORS</h2>
<p>Jochen Topf &lt;jochen@topf.org&gt;.</p>
