---
title: "osmium-time-filter(1)"
name: "osmium-time-filter"
section: "1"
letter: "o"
url: "/docs/linux/man/1-osmium-time-filter/"
description: "osmium-time-filter – filter OSM data by time from a history file"
---

<p>osmium-time-filter – filter OSM data by time from a history file</p> <h2>SYNOPSIS</h2>
<p>osmium time-filter [OPTIONS] OSM-HISTORY-FILE [TIME]</p><p>osmium time-filter [OPTIONS] OSM-HISTORY-FILE FROM-TIME TO-TIME</p><h2>DESCRIPTION</h2>
<p>Copy all objects that were valid at the given <i>TIME</i> or in the time period between <i>FROM-TIME</i> (inclusive) and <i>TO-TIME</i> (not inclusive) from the input file into the output file. If no time is given, the current time is used.</p>
<p>Usually the <i>INPUT-FILE</i> will be an OSM data file with history. If both <i>FROM-TIME</i> and <i>TO-TIME</i> are given, the result will also have history data, it will also include deleted versions of objects.</p>
<p>If only a single point in time was given, the result will be a normal OSM file without history containing no deleted objects.</p>
<p>The format for the timestamps is “yyyy-mm-ddThh:mm:ssZ”.</p>
<p>This commands reads its input file only once and writes its output file in one go so it can be streamed, ie. it can read from STDIN and write to STDOUT.</p>
<p>If the input file has a timestamp set in the header and the specified <i>TO-TIME</i> is before that timestamp in the header, the header of the output file will have the timestamp set to the <i>TO-TIME</i> (or <i>TO-TIME</i> minus one second if a <i>FROM-TIME</i> was also set).</p> <h2>COMMON OPTIONS</h2>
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
<p><b>osmium time-filter</b> exits with exit code</p>
<dl> 
<dt>0</dt> 
<dd>if everything went alright,</dd> 
<dt>1</dt> 
<dd>if there was an error processing the data, or</dd> 
<dt>2</dt> 
<dd>if there was a problem with the command line arguments.</dd>
</dl> <h2>MEMORY USAGE</h2>
<p><b>osmium time-filter</b> does all its work on the fly and doesn’t keep much data in main memory.</p> <h2>EXAMPLES</h2>
<p>Extract current planet file from history planet:</p>
<dl> 
 
<dd> <pre>osmium time-filter -o planet.osm.pbf history-planet.osh.pbf
    </pre> </dd>
</dl>
<p>Extract planet data how it appeared on January 1 2008 from history planet:</p>
<dl> 
 
<dd> <pre>osmium time-filter -o planet-20080101.osm.pbf history-planet.osh.pbf 2008-01-01T00:00:00Z
    </pre> </dd>
</dl> <h2>SEE ALSO</h2>
<ul> <li><b>osmium</b>(1), <b>osmium-file-formats</b>(5), <b>osmium-output-headers</b>(5)</li> <li><a href="https://osmcode.org/osmium-tool/">Osmium website</a></li>
</ul> <h2>COPYRIGHT</h2>
<p>Copyright (C) 2013-2026 Jochen Topf &lt;jochen@topf.org&gt;.</p>
<p>License GPLv3+: GNU GPL version 3 or later &lt;https://gnu.org/licenses/gpl.html&gt;. This is free software: you are free to change and redistribute it. There is NO WARRANTY, to the extent permitted by law.</p> <h2>CONTACT</h2>
<p>If you have any questions or want to report a bug, please go to https://osmcode.org/contact.html</p> <h2>AUTHORS</h2>
<p>Jochen Topf &lt;jochen@topf.org&gt;.</p>
