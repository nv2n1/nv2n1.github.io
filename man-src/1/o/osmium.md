---
title: "osmium(1)"
name: "osmium"
section: "1"
letter: "o"
url: "/docs/linux/man/1-osmium/"
description: "osmium – multipurpose tool for working with OpenStreetMap data"
---

<p>osmium – multipurpose tool for working with OpenStreetMap data</p> <h2>SYNOPSIS</h2>
<p>osmium COMMAND [ARG...]</p><p>osmium --version</p><h2>DESCRIPTION</h2>
<p>Multipurpose tool for working with OpenStreetMap data.</p>
<p>Run <b>osmium help</b> <i>COMMAND</i> to get more information about a command. This will only work on Linux and macOS systems and only if the man command is available and working correctly.</p> <h2>OPTIONS</h2>
<dl> 
<dt>-h, --help</dt> 
<dd>Show usage and list of commands.</dd> 
<dt>--version</dt> 
<dd>Show program version.</dd>
</dl> <h2>COMMANDS</h2>
<dl> 
<dt>add-locations-to-ways</dt> 
<dd>add node locations to ways in OSM file</dd> 
<dt>apply-changes</dt> 
<dd>apply OSM change file(s) to OSM data file</dd> 
<dt>cat</dt> 
<dd>concatenate OSM files and convert to different formats</dd> 
<dt>changeset-filter</dt> 
<dd>filter changesets from OSM changeset files</dd> 
<dt>check-refs</dt> 
<dd>check referential integrity of OSM file</dd> 
<dt>derive-changes</dt> 
<dd>create OSM change file from two OSM files</dd> 
<dt>diff</dt> 
<dd>display differences between OSM files</dd> 
<dt>export</dt> 
<dd>export OSM data</dd> 
<dt>extract</dt> 
<dd>create geographical extracts from an OSM file</dd> 
<dt>fileinfo</dt> 
<dd>show information about an OSM file</dd> 
<dt>getid</dt> 
<dd>get objects from OSM file by ID</dd> 
<dt>getparents</dt> 
<dd>get parents of objects from OSM file</dd> 
<dt>help</dt> 
<dd>show help about commands</dd> 
<dt>merge</dt> 
<dd>merge several OSM files into one</dd> 
<dt>merge-changes</dt> 
<dd>merge several OSM change files into one</dd> 
<dt>removeid</dt> 
<dd>remove OSM objects with specified IDs</dd> 
<dt>renumber</dt> 
<dd>renumber object IDs</dd> 
<dt>show</dt> 
<dd>show OSM file</dd> 
<dt>sort</dt> 
<dd>sort OSM files</dd> 
<dt>tags-filter</dt> 
<dd>filter OSM data based on tags</dd> 
<dt>time-filter</dt> 
<dd>filter OSM data by time from a history file</dd>
</dl> <h2>COMMON OPTIONS</h2>
<p>Most commands support the following options:</p>
<dl> 
<dt>-h, --help</dt> 
<dd>Show short usage information.</dd> 
<dt>-v, --verbose</dt> 
<dd>Set verbose mode. The program will output information about what it is doing to STDERR.</dd>
</dl> <h2>MEMORY USAGE</h2>
<p>Osmium commands try to do their work as memory efficient as possible. But some osmium commands still need to load quite a bit of data into main memory. In some cases this means that only smaller datasets can be handled. Look into the man pages for the individual commands to learn more about their memory use.</p>
<p>On most commands, if you use the <b>--verbose/-v</b> option, osmium will print out the peak memory usage at the end. This is the actual amount of memory used including the program code itself, any needed libraries, and the data. (Printing of memory usage is currently only available on Linux systems.)</p>
<p>If an osmium command exits with an “Out of memory” error, try running it with <b>--verbose/-v</b> on smaller datasets to get an idea how much memory it needs.</p>
<p>On Linux a program that uses a lot of memory can be killed by the kernel without the program being notified. If you see osmium dieing without any apparent reason, this might be the case. Search on the Internet for “OOM killer” to find out more about this.</p> <h2>SEE ALSO</h2>
<ul> <li><b>osmium-add-locations-to-ways</b>(1), <b>osmium-apply-changes</b>(1), <b>osmium-cat</b>(1), <b>osmium-changeset-filter</b>(1), <b>osmium-check-refs</b>(1), <b>osmium-derive-changes</b>(1), <b>osmium-diff</b>(1), <b>osmium-export</b>(1), <b>osmium-extract</b>(1), <b>osmium-fileinfo</b>(1), <b>osmium-getid</b>(1), <b>osmium-getparents</b>(1), <b>osmium-merge</b>(1), <b>osmium-merge-changes</b>(1), <b>osmium-renumber</b>(1), <b>osmium-show</b>(1), <b>osmium-sort</b>(1), <b>osmium-tags-filter</b>(1), <b>osmium-time-filter</b>(1), <b>osmium-file-formats</b>(5), <b>osmium-index-types</b>(5), <b>osmium-output-headers</b>(5)</li> <li><a href="https://osmcode.org/osmium-tool/">Osmium website</a></li>
</ul> <h2>COPYRIGHT</h2>
<p>Copyright (C) 2013-2026 Jochen Topf &lt;jochen@topf.org&gt;.</p>
<p>License GPLv3+: GNU GPL version 3 or later &lt;https://gnu.org/licenses/gpl.html&gt;. This is free software: you are free to change and redistribute it. There is NO WARRANTY, to the extent permitted by law.</p> <h2>CONTACT</h2>
<p>If you have any questions or want to report a bug, please go to https://osmcode.org/contact.html</p> <h2>AUTHORS</h2>
<p>Jochen Topf &lt;jochen@topf.org&gt;.</p>
