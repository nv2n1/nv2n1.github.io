---
title: "osmium-cat(1)"
name: "osmium-cat"
section: "1"
letter: "o"
url: "/docs/linux/man/1-osmium-cat/"
description: "osmium-cat – concatenate OSM files and convert to different formats"
---

<p>osmium-cat – concatenate OSM files and convert to different formats</p> <h2>SYNOPSIS</h2>
<pre><code>osmium cat [OPTIONS] OSM-FILE...</code></pre><h2>DESCRIPTION</h2>
<p>Concatenates all input files and writes the result to the output file. The data is not sorted in any way but strictly copied from input to output.</p>
<p>Because this program supports several different input and output formats, it can be used to convert OSM files from one format into another.</p>
<p>This commands reads its input file(s) only once and writes its output file in one go so it can be streamed, ie. it can read from STDIN and write to STDOUT.</p>
<p>Usually this is not the right command to merge two or more typical OSM files, see <b>osmium merge</b> for that.</p> <h2>OPTIONS</h2>
<dl> 
<dt>-c, --clean=ATTR</dt> 
<dd>Clean the attribute (<i>version</i>, <i>timestamp</i>, <i>changeset</i>, <i>uid</i>, <i>user</i>), from the data before writing it out again. The attribute will be set to 0 (the user will be set to the empty string). This option can be given multiple times. Depending on the output format these attributes might show up as 0 or not show up at all.</dd> 
<dt>-t, --object-type=TYPE</dt> 
<dd>Read only objects of given type (<i>node</i>, <i>way</i>, <i>relation</i>, <i>changeset</i>). By default all types are read. This option can be given multiple times.</dd> 
<dt>--buffer-data</dt> 
<dd>Read all input files into memory and only then write out all the data. This will need a lot of memory and is usually slower than a normal copy. Used for timing the reading and writing phase separately.</dd>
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
<p><b>osmium cat</b> exits with exit code</p>
<dl> 
<dt>0</dt> 
<dd>if everything went alright,</dd> 
<dt>1</dt> 
<dd>if there was an error processing the data, or</dd> 
<dt>2</dt> 
<dd>if there was a problem with the command line arguments.</dd>
</dl> <h2>MEMORY USAGE</h2>
<p><b>osmium cat</b> does all its work on the fly and doesn’t keep much data in main memory.</p> <h2>EXAMPLES</h2>
<p>Convert a PBF file to a compressed XML file:</p>
<dl> 
 
<dd> <pre>osmium cat -o out.osm.bz2 in.osm.pbf
    </pre> </dd>
</dl>
<p>Concatenate all change files in the `changes' directory into one:</p>
<dl> 
 
<dd> <pre>osmium cat -o all-changes.osc.gz changes/*.osc.gz
    </pre> </dd>
</dl>
<p>Copy nodes and ways from source to destination file:</p>
<dl> 
 
<dd> <pre>osmium cat -o dest.osm.pbf source.osm.pbf -t node -t way
    </pre> </dd>
</dl>
<p>Remove changeset, uid, and user from a file to protect personal data:</p>
<dl> 
 
<dd> <pre>osmium cat -c changeset -c uid -c user -o cleaned.osm.pbf data.osm.pbf
    </pre> </dd>
</dl> <h2>SEE ALSO</h2>
<ul> <li><b>osmium</b>(1), <b>osmium-file-formats</b>(5), <b>osmium-merge</b>(1), <b>osmium-output-headers</b>(5)</li> <li><a href="https://osmcode.org/osmium-tool/">Osmium website</a></li>
</ul> <h2>COPYRIGHT</h2>
<p>Copyright (C) 2013-2026 Jochen Topf &lt;jochen@topf.org&gt;.</p>
<p>License GPLv3+: GNU GPL version 3 or later &lt;https://gnu.org/licenses/gpl.html&gt;. This is free software: you are free to change and redistribute it. There is NO WARRANTY, to the extent permitted by law.</p> <h2>CONTACT</h2>
<p>If you have any questions or want to report a bug, please go to https://osmcode.org/contact.html</p> <h2>AUTHORS</h2>
<p>Jochen Topf &lt;jochen@topf.org&gt;.</p>
