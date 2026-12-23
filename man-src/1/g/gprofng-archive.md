---
title: "gprofng-archive(1)"
name: "gprofng-archive"
section: "1"
letter: "g"
url: "/docs/linux/man/1-gprofng-archive/"
description: "gprofng-archive – Archive gprofng experiment data"
---

<p>gprofng-archive – Archive gprofng experiment data</p> <h2>SYNOPSIS</h2>
<pre><code>gprofng archive [option(s)] experiment</code></pre><h2>DESCRIPTION</h2>
<p>Archive the associated application binaries and source files in a gprofng experiment to make it self contained and portable.</p>
<p>By default, the binaries are archived as part of the data collection, but the application source files are not archived. Use this tool to change this and afterwards archive additional components.</p>
<p>This tool has to be executed on the same system where the profiling data was recorded.</p> <h2>OPTIONS</h2>
<dl> 
<dt><b>--version</b></dt> 
<dd>Print the version number and exit.</dd> 
<dt><b>--help</b></dt> 
<dd>Print usage information and exit.</dd> 
<dt><b>-a {off | on | ldobjects | src | usedldobjects | used[src]}</b></dt> 
<dd>Specify archiving of binaries and other files. In addition to disable this feature (<b>off</b>), or enable archiving of all loadobjects and sources (<b>on</b>), the other choices support a more refined selection. <p>All of these choices enable archiving, but the keyword controls what exactly is selected: all load objects (<b>ldobjects</b>), all source files (<b>src</b>), the loadobjects associated with a program counter (<b>usedldobjects</b>), or the source files associated with a program counter (<b>used[src]</b>). The default is <b>-a ldobjects</b>.</p> </dd> 
<dt><b>-d</b> <i>path</i></dt> 
<dd>The <i>path</i> is the absolute path to a common archive, which is a directory that contains archived files. If the directory does not exist, then it will be created. Files are saved in the common archive directory, and a symbolic link is created in the experiment archive.</dd> 
<dt><b>-F</b></dt> 
<dd>Force writing, or rewriting of .archive files. All archived files will be removed and recreated, except if the <b>-n</b> or <b>-m</b> option is used, or if the experiment is a subexperiment.</dd> 
<dt><b>-m</b> <i>regex</i></dt> 
<dd>Archive only those source, object, and debug info files whose full path name matches the given POSIX compliant <i>regex</i> regular expression.</dd> 
<dt><b>-n</b></dt> 
<dd>Archive the named experiment only, not any of its descendants.</dd> 
<dt><b>-q</b></dt> 
<dd>Do not write any warnings to <i>stderr</i>. Warnings are incorporated into the .archive file in the experiment directory. They are shown in the output of the <b>gprofng display text</b> command.</dd> 
<dt><b>-r</b> <i>path</i></dt> 
<dd>This option specifies the location of a common archive. The value is the relative path to a common archive, which is a directory that contains archived files. If the directory does not exist, then it will be created. Files are saved in the common archive directory, and a symbolic link is created in the experiment archive.</dd> 
<dt><b>-s</b> <i>selection</i></dt> 
<dd>Specify archiving of source files. The allowed values for <i>selection</i> are:</dd>
</dl> <dl> 
<dt><b>no</b></dt> 
<dd>Do not archive any source files.</dd> 
<dt><b>all</b></dt> 
<dd>Archive all source and object files that can be found.</dd> 
<dt><b>used[src]</b></dt> 
<dd>Archive source and object files for functions against which data was recorded in the experiment, and that can be found.</dd>
</dl> <p>By default, application source files are not archived into the experiment. If the <b>-s all</b>, or <b>-s used</b> option is used, sources and object files are archived. These options also ensure that source files are available in the experiment, even if the original source files have been modified, or are inaccessible afterwards.</p>
<p>In case archive files cannot be found, use the <b>addpath</b>, or <b>pathmap</b> command, or both, in an <i>.er.rc</i> file to specify the location of the missing file(s).</p> <h2>NOTES</h2>
<dl> 
<dt>-</dt> 
<dd>Archiving of application binaries - By default, binaries are archived automatically when an experiment is created. However, archiving does not occur in one or more of the following circumstances:</dd>
</dl> <ul> <li>If the profiled application is terminated before it exits normally.</li> <li>If a running process is profiled.</li> <li>If archiving is explicitly disabled when profiling. For example by using the <b>-a off</b> option on <b>gprofng collect app</b>.</li>
</ul> <p>In these cases, <b>gprofng archive</b> must be run manually and on the same machine where the profiling data was recorded.</p>
<p>Archiving of experiment data during the data collection process can be quite expensive. Especially if the experiment has many descendant processes. In such cases, a more efficient strategy is to use the <b>-a off</b> option when collecting the data. Once the collection has completed, the data can be archived using the <b>-s all</b> option. This saves all executables and source files in the experiment.</p>
<p>If during the archiving there is an error message that an executable, or source file cannot be found, the <b>addpath</b> command to add the path to the missing file(s) can be included in the <i>.er.rc</i> file. After this command has been added, archive the experiment again. The archiving archiving can be repeated as many times as necessary to archive all files.</p>
<p>Archiving should be done on the same system as was used to collect the experiment. If some files cannot be accessed from this system (e.g. sources or object files), then additional archiving can be done using another system that can access them. For example, the system where the application was built.</p>
<p>Some Java applications store shared objects in jar files. By default, such shared objects are not automatically archived. To archive shared objects contained in jar files, make sure to include the <b>addpath</b> command in an <i>.er.rc</i> file. The <b>addpath</b> command should give the path to the jar file, including the jar file itself. The <i>.er.rc</i> file should be saved in the user home directory, or experiment parent directory.</p> <ul> <li>Archiving of application sources - By default, application source files are not archived in the experiment. Execute the <b>gprofng archive</b> command with the <b>-s all</b>, or <b>-s used</b> option on each experiment to store source files in the experiment.</li> <li>Automatic archiving of application sources - Environment variable <b>GPROFNG_ARCHIVE</b> may be set to automatically archive sources when the experiment has completed. This environment variable can contain <b>-s</b> and <b>-m</b> arguments, as pairs of argument and options, separated by one or more blanks. <p>If more than one <b>-s</b> argument appears on the command line, the last one prevails. If <b>-s</b> is both passed on the command line, and set by the environment variable, the option from the environment variable prevails.</p> <p>Note that in case automatic source archiving during data collection has been enabled using either the <b>GPROFNG_ARCHIVE</b> variable, or the <b>-a src</b>, or <b>-a usedsrc</b> option, it is recommended to confirm that source files have been correctly resolved by executing the <b>gprofng archive -s all</b>, or <b>gprofng archive -s used</b> command.</p> </li> <li>The <b>-d</b> and <b>-r</b> options are mutually exclusive.</li> <li>When using the <b>-d</b> or <b>-r</b> option, environment variable <b>GPROFNG_ARCHIVE_COMMON_DIR</b> can be used to specify the location of the common archive. This can be very convenient when using a script to profile applications.</li> <li>If more than one <b>-s</b> option is given on the command line, or specified in the environment variable, the specified option for all must be the same. If not, <b>gprofng archive</b> exits with an error.</li> <li>This tool does not work on experiments recorded with earlier versions of the tools. If invoked on such experiments, a warning is printed. Use the version of <b>gprofng archive</b> from the same release with which the experiment was recorded.</li>
</ul> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/1-gprofng/">gprofng</a></b>(1), <b><a href="/docs/linux/man/1-gprofng-collect-app/">gprofng-collect-app</a></b>(1), <b><a href="/docs/linux/man/1-gprofng-display-html/">gprofng-display-html</a></b>(1), <b><a href="/docs/linux/man/1-gprofng-display-src/">gprofng-display-src</a></b>(1), <b><a href="/docs/linux/man/1-gprofng-display-text/">gprofng-display-text</a></b>(1)</p>
<p>The user guide for gprofng is maintained as a Texinfo manual. If the <b>info</b> and <b>gprofng</b> programs are correctly installed, the command <b>info gprofng</b> should give access to this document.</p> <h2>COPYRIGHT</h2>
<p>Copyright (c) 2022-2026 Free Software Foundation, Inc.</p>
<p>Permission is granted to copy, distribute and/or modify this document under the terms of the GNU Free Documentation License, Version 1.3 or any later version published by the Free Software Foundation; with no Invariant Sections, with no Front-Cover Texts, and with no Back-Cover Texts. A copy of the license is included in the section entitled &quot;GNU Free Documentation License&quot;.</p>
