---
title: "osmium-apply-changes(1)"
name: "osmium-apply-changes"
section: "1"
letter: "o"
url: "/docs/linux/man/1-osmium-apply-changes/"
description: "osmium-apply-changes – apply OSM change file(s) to OSM data file"
---

<p>osmium-apply-changes – apply OSM change file(s) to OSM data file</p> <h2>SYNOPSIS</h2>
<p>osmium apply-changes [OPTIONS] OSM-DATA-FILE OSM-CHANGE-FILE...</p><p>osmium apply-changes [OPTIONS] OSM-HISTORY-FILE OSM-CHANGE-FILE...</p><h2>DESCRIPTION</h2>
<p>Merges the content of all OSM change files and applies those changes to the OSM data or history file.</p>
<p>Objects in the data or history file must be sorted by type, ID, and version.</p>
<p>Objects in change files need not be sorted, so it doesn’t matter in what order the change files are given or in what order they contain the data. (If you are using change files of extracts this is not necessarily true and you must specify the change files on the command line in the correct order from oldest to newest. This is because change files from extracts can contain multiple different object versions with the same version and timestamp!)</p>
<p>Changes can be applied to normal OSM data files or OSM history files with this command. File formats will be autodetected from the file name suffixes, see the <b>--with-history/-H</b> option if that doesn’t work.</p>
<p>This commands reads its input file(s) only once and writes its output file in one go so it can be streamed, ie. it can read from STDIN and write to STDOUT.</p> <h2>OPTIONS</h2>
<dl> 
<dt>-H, --with-history</dt> 
<dd>Update an OSM history file (instead of a normal OSM data file). Both input and output must be history files. This option is usually not necessary, because history files will be detected from their file name suffixes, but if this detection doesn’t work, you can force this mode with this option. Can not be used together with the <b>--locations-on-ways</b> option.</dd> 
<dt>--locations-on-ways</dt> 
<dd>Input has and output should have node locations on ways. Can be used to update files created by the <b>osmium-add-locations-to-ways</b>. See there for details on the format. Can not be used together with the <b>--with-history/-H</b> option.</dd> 
<dt>--redact</dt> 
<dd>Redact (patch) history files. Change files can contain any version of any object which will replace that version of that object from the input. This allows changing the history! This mode is for special use only, for instance to remove copyrighted or private data.</dd>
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
<dd>The format of the OSM-DATA-FILE or OSM-HISTORY-FILE. Can be used to set the input format if it can’t be autodetected from the file name. See <b>osmium-file-formats</b>(5) or the libosmium manual for details.</dd> 
<dt>--change-file-format=FORMAT</dt> 
<dd>The format of the OSM-CHANGE-FILE(s). Can be used to set the input format if it can’t be autodetected from the file name(s). This will set the format for all change files, there is no way to set the format for some change files only. See <b>osmium-file-formats</b>(5) or the libosmium manual for details.</dd>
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
<p><b>osmium apply-changes</b> exits with exit code</p>
<dl> 
<dt>0</dt> 
<dd>if everything went alright,</dd> 
<dt>1</dt> 
<dd>if there was an error processing the data, or</dd> 
<dt>2</dt> 
<dd>if there was a problem with the command line arguments.</dd>
</dl> <h2>MEMORY USAGE</h2>
<p><b>osmium apply-changes</b> keeps the contents of all the change files in main memory. This will take roughly 10 times as much memory as the files take on disk in <i>.osc.bz2</i> format.</p> <h2>EXAMPLES</h2>
<p>Apply changes in 362.osc.gz to planet file and write result to new.osm.pbf:</p>
<dl> 
 
<dd> <pre>osmium apply-changes --output=new.osm.pbf planet.osm.pbf 362.osc.gz
    </pre> </dd>
</dl> <h2>SEE ALSO</h2>
<ul> <li><b>osmium</b>(1), <b>osmium-merge-changes</b>(1), <b>osmium-derive-changes</b>(1), <b>osmium-file-formats</b>(5), <b>osmium-output-headers</b>(5)</li> <li><a href="https://osmcode.org/osmium-tool/">Osmium website</a></li>
</ul> <h2>COPYRIGHT</h2>
<p>Copyright (C) 2013-2026 Jochen Topf &lt;jochen@topf.org&gt;.</p>
<p>License GPLv3+: GNU GPL version 3 or later &lt;https://gnu.org/licenses/gpl.html&gt;. This is free software: you are free to change and redistribute it. There is NO WARRANTY, to the extent permitted by law.</p> <h2>CONTACT</h2>
<p>If you have any questions or want to report a bug, please go to https://osmcode.org/contact.html</p> <h2>AUTHORS</h2>
<p>Jochen Topf &lt;jochen@topf.org&gt;.</p>
