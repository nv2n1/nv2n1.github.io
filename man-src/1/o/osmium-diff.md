---
title: "osmium-diff(1)"
name: "osmium-diff"
section: "1"
letter: "o"
url: "/docs/linux/man/1-osmium-diff/"
description: "osmium-diff – display differences between OSM files"
---

<p>osmium-diff – display differences between OSM files</p> <h2>SYNOPSIS</h2>
<pre><code>osmium diff [OPTIONS] OSM-FILE1 OSM-FILE2</code></pre><h2>DESCRIPTION</h2>
<p>Finds all differences between two OSM files and displays them. This command compares all attributes of all objects, so it will even find, say, differences in the user name or even the order of tags, differences that should not happen in normal OSM data unless there is also a different object version.</p>
<p>Only differences between objects (node, ways, and relations) are found and displayed. Headers are ignored.</p>
<p>Objects in both input files must be sorted in the same order.</p>
<p>Several output formats are supported, see the <b>OUTPUT FORMATS</b> section.</p>
<p>This command is intended for displaying the differences between files to humans. It can not be used to create an OSM change file (.osc), use <b>osmium-derive-changes</b> for that.</p> <h2>OUTPUT FORMATS</h2>
<p>The following output formats are supported and can be set with the <b>--output-format/-f</b> options. Default is the compact format.</p>
<dl> 
<dt>compact</dt> 
<dd>A very compact format. For all objects a line is printed with the type of object (`n', `w', or `r'), the object ID and then the version number. If objects appear in both files and are identical they are preceded by a space (’ `) character, if they are in both files, but different, they are preceded by an asterisk ('*`). Otherwise they get a minus ('-`) or plus ('+’) character to show that they are only in the first or second file, respectively.</dd> 
<dt>opl</dt> 
<dd>The usual OPL format with all lines preceded by space (’ `), minus ('-`), or plus ('+’) characters depending on whether the object is in both, the first, or the second file.</dd> 
<dt>debug</dt> 
<dd>The usual debug format with all lines preceded by space (’ `), minus ('-`), or plus ('+`) characters depending on whether the object is in both, the first, or the second file. Color support can be enabled (’debug,color').</dd>
</dl>
<p>None of the output formats print the headers of the input files.</p> <h2>OPTIONS</h2>
<dl> 
<dt>-c, --suppress-common</dt> 
<dd>Do not output objects that are the same in both files.</dd> 
<dt>-f, --output-format=FORMAT</dt> 
<dd>See the <b>OUTPUT FORMATS</b> section.</dd> 
<dt>--ignore-changeset</dt> 
<dd>Ignore changeset id on OSM objects when comparing files. When used with the OPL output format the `changeset' attribute is not written to the output.</dd> 
<dt>--ignore-uid</dt> 
<dd>Ignore user id on OSM objects when comparing files. When used with the OPL output format the `uid' attribute is not written to the output.</dd> 
<dt>--ignore-user</dt> 
<dd>Ignore user name on OSM objects when comparing files. When used with the OPL output format the `user' attribute is not written to the output.</dd> 
<dt>-o, --output=FILE</dt> 
<dd>Name of the output file. Default is `-' (STDOUT).</dd> 
<dt>-O, --overwrite</dt> 
<dd>Allow an existing output file to be overwritten. Normally <b>osmium</b> will refuse to write over an existing file.</dd> 
<dt>-q, --quiet</dt> 
<dd>No output. Just report when files differ through the return code.</dd> 
<dt>-s, --summary</dt> 
<dd>Print count of objects that are only in the left or right files, or the same in both or different in both to STDERR.</dd> 
<dt>-t, --object-type=TYPE</dt> 
<dd>Read only objects of given type (<i>node</i>, <i>way</i>, <i>relation</i>). By default all types are read. This option can be given multiple times. This affects the output as well as the return code of the command.</dd>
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
<p><b>osmium diff</b> exits with exit code</p>
<dl> 
<dt>0</dt> 
<dd>if the files are the same,</dd> 
<dt>1</dt> 
<dd>if the files are different, or</dd> 
<dt>2</dt> 
<dd>if there was an error</dd>
</dl> <h2>MEMORY USAGE</h2>
<p><b>osmium diff</b> doesn’t keep a lot of data in memory.</p> <h2>EXAMPLES</h2>
<p>Show difference between Nepal files from January 2016 and February 2016 in compact format:</p>
<dl> 
 
<dd> <pre>osmium diff nepal-20160101.osm.pbf nepal-20160201.osm.pbf
    </pre> </dd>
</dl>
<p>Show in color debug format only those objects that are different:</p>
<dl> 
 
<dd> <pre>osmium diff nepal-20160101.osm.pbf nepal-20160201.osm.pbf -f debug,color -c
    </pre> </dd>
</dl> <h2>SEE ALSO</h2>
<ul> <li><b>osmium</b>(1), <b>osmium-file-formats</b>(5), <b>osmium-derive-changes</b>(1)</li> <li><a href="https://osmcode.org/osmium-tool/">Osmium website</a></li>
</ul> <h2>COPYRIGHT</h2>
<p>Copyright (C) 2013-2026 Jochen Topf &lt;jochen@topf.org&gt;.</p>
<p>License GPLv3+: GNU GPL version 3 or later &lt;https://gnu.org/licenses/gpl.html&gt;. This is free software: you are free to change and redistribute it. There is NO WARRANTY, to the extent permitted by law.</p> <h2>CONTACT</h2>
<p>If you have any questions or want to report a bug, please go to https://osmcode.org/contact.html</p> <h2>AUTHORS</h2>
<p>Jochen Topf &lt;jochen@topf.org&gt;.</p>
