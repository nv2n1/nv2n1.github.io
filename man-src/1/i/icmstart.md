---
title: "icmstart(1)"
name: "icmstart"
section: "1"
letter: "i"
url: "/docs/linux/man/1-icmstart/"
description: "icmstart – A startup script for icmbuild program maintenance"
---

<p>icmstart – A startup script for icmbuild program maintenance</p> <h2>SYNOPSIS</h2>
<pre><code>icmstart [Options] top-dir [program|library]</code></pre><h2>DESCRIPTION</h2>
<p>Although <i>icmake</i>-scripts can be written from scratch to handle program maintenance, often the required actions are very comparable. This observation resulted in the construction of two <i>icmake</i>-tools: <b>icmstart</b>(1), initializing a directory for program development and <b>icmbuild</b>(1), handling the actual program maintenance. Both come predefined with <i>icmake’s</i> distribution, to initialize and maintain <b>C++</b> programs (or, after minimal adaptation, <b>C</b> programs). They can also easily be tailored to other programming languages. The <i>icmstart</i> script and <i>icmbuild</i> program can directly be called: <i>icmstart</i> is an <i>icmake</i> script, for which the command-shell calls <i>icmake</i>; <i>icmbuild</i> is a small <b>C++</b> program calling <i>icmake</i> to process the <i>icmbuild</i> script in (commonly) <i>/usr/libexec/icmake</i>.</p>
<p>This man-page covers <b>icmstart</b>; refer to the <b>icmbuild</b>(1) man-page for information about how <i>icmbuild</i> is used.</p>
<p>The <b>icmstart</b> script is a generic script which is used to initialize a directory with a basic set of files which are commonly used when developing a <b>C++</b> or <b>C</b> program.</p>
<p><b>Icmstart</b> creates an initial directory (here named `<i>top-dir</i>’) installing the files <i>CLASSES, VERSION</i> and <i>icmconf</i> below <i>top-dir</i>. A second argument `<i>program</i>’ or `<i>library</i>’ may be specified as the default mode of operation of the <b>icmbuild</b>(1) script, usually resulting in adding additional skeleton source files. If the predefined set of files doesn’t fit your needs, then the default set can easily be modified. The default set of skeleton files is listed in the file <i>/etc/icmake/icmstart.rc</i>. Refer to the <b>icmstart.rc</b>(7) man-page for information about how this file is structured and how it can be adapted.</p>
<p>After switching to the directory created by <b>icmstart</b> <b>icmbuild</b>(1) can be used for program maintenance.</p> <h2>OPTIONS</h2>
<p><i>Icmstart</i> supports the following options, which (when specified) must be <i>icmstart’s</i> first arguments:</p>
<dl> 
<dt>o</dt> 
<dd><i>-b</i> <br/> basic installation: the files <i>VERSION, usage.cc</i> and <i>version.cc</i> are not installed, and the <i>#define USE_VERSION</i> entry in icmconf is commented out;</dd> 
<dt>o</dt> 
<dd><i>-c confpath</i> <br/> use the configuration files (<i>icmstart.rc, AUTHOR, YEARS</i> and <i>VERSION</i>) if found in `confpath’ rather than using the files found in <i>~/.icmake</i> and/or <i>/etc/icmake/</i>. Once a file is found it is used, allowing partial overrides of the default files provided by <b>icmake</b>(1);</dd> 
<dt>o</dt> 
<dd><i>-d</i> <br/> do not execute any commands, but show the commands that would have been executed on the standard output;</dd> 
<dt>o</dt> 
<dd><i>-I</i> <br/> do not install files;</dd> 
<dt>o</dt> 
<dd><i>-r</i> <br/> unconditionally replace existing files. If <i>-r</i> is not provided <b>icmstart</b> asks the user to confirm that an existing file must be overwritten. If a skeleton specification refers to a directory, the full directory and its subdirectories are replaced;</dd> 
<dt>o</dt> 
<dd><i>-s skeleton-path</i> <br/> by default skeleton files are listed in the skeleton resource file <i>/usr/share/icmake/icmstart.rc</i>. Alternatively, the skeleton resource file may be specified by the <i>ICM</i> environment variable, which -in turn- may be overruled by the path specified with the <i>-s</i> option. The skeleton path may be specified as a full file-path or as a directory, in which case the skeleton resource file is assumed to be <i>icmstart.rc</i> (see below at <b>SKELETON FILES</b>). Since <b>icmstart</b> uses <i>cp</i> to install files, <i>cp</i> must be available when <b>icmstart</b> should install skeleton files.</dd>
</dl> <h2>SKELETON FILES</h2>
<p>Skeleton resource files may contain comment (empty lines and lines beginning with the hash-mark (<i>#</i>)). Comment lines are ignored. Otherwise, lines should contain specifications of resource <b>s</b> to be installed.</p>
<p>The default resource specification file is <i>/etc/icmake/icmstart.rc</i>, containing:</p>
<pre>    CLASSES
    icmconf
    P main.cc 
    P main.ih 
    P usage.cc
    P version.cc
    P ? scanner 
    P ? parser  
        </pre><p>This file is overruled by <i>~/.icmake/icmstart.rc</i>. The <i>~/.icmake</i> directory (called `configuration directory’ below) can be prepared using the following system command:</p><pre>    cp -r /etc/icmake ~/.icmake
 </pre><p>This directory can also contain skeleton files. Default skeleton files are commonly found in <i>/usr/share/icmake</i>, and could be copied to the configuration directory and referred to by the configuration directory’s file <i>icmstart.rc</i>. See <b>icmstart.rc</b>(7) for details about how skeleton files can be referred to <i>icmstart.rc</i>.</p><h2>CONFIGURATION FILES</h2>
<p>The configuration files <i>icmstart.rc, AUTHOR, YEARS</i> and <i>VERSION</i> are recognized as skeleton files and are, if available, processed by <i>icmstart</i>.</p>
<p>If the <i>-c</i> option was specified configuration files found in the path specified at this option are used. If not specified or if a file isn’t found then the path <i>~/icmake</i> is inspected. If a configuration file isn’t found in <i>~/icmake</i> either, configuration files in <i>/etc/icmake</i> are used.</p>
<p>Configuration files are optional; if absent <i>icmstart</i> can still be used, but normally at least <i>icmstart.rc</i> is provided.</p>
<p>In addition to <i>icstart.rc</i> consider defining the files <i>AUTHOR, VERSION,</i> and <i>YEARS</i> in the configuration directory:</p>
<dl> 
<dt>o</dt> 
<dd>If the file <i>AUTHOR</i> exists it should have one line, defining the author of the program. E.g., <pre>    #define AUTHOR &quot;Frank B. Brokken &lt;f.b.brokken@rug.nl&gt;&quot;
        </pre> If it does not exist <i>icmstart</i> uses the default: <br/> <i>#define AUTHOR &quot;&quot;</i>.</dd> 
<dt>o</dt> 
<dd>If the file <i>VERSION</i> exists it should have one line, defining the program’s version. E.g., <pre>    #define VERSION &quot;1.00.00&quot;
        </pre> If it does not exist <i>icmstart</i> uses the default: <br/> <i>#define VERSION &quot;0.01.00&quot;</i>.</dd> 
<dt>o</dt> 
<dd>If the file <i>YEARS</i> exists it should have one line, defining the program’s initial release year or range of release years. E.g., <pre>    #define YEARS &quot;2024&quot;
        </pre> or a range of years can be defined: <pre>    #define YEARS &quot;1992-2024&quot;
        </pre> If it does not exist <i>icmstart</i> uses the default: <br/> <i>#define YEARS &quot;yyyy&quot;</i> where <i>yyyy</i> is the current year.  </dd>
</dl>
<p>The <i>AUTHOR, VERSION,</i> and <i>YEARS</i> definitions are combined in one file, called <i>VERSION</i>, installed in the top-level directory.</p>
<p>If the file <i>icmstart.rc</i> does not exist (or is empty) <i>icmstart</i> merely installs the top-level directory, <i>icmconf</i> and <i>VERSION</i>.</p> <h2>FILES</h2>
<p>The mentioned paths are sugestive only and may be installation dependent:</p>
<dl> 
<dt>o</dt> 
<dd><b>/usr/share/icmake/icmconf</b> Example of a <b>icmbuild</b> configuration file;</dd> 
<dt>o</dt> 
<dd><b>/usr/share/icmake/CLASSES</b> Example of a <b>icmbuild</b> <i>CLASSES</i> file.</dd> 
<dt>o</dt> 
<dd><b>/etc/icmake/icmstart.rc</b> Default skeleton resource file.  </dd>
</dl> <h2>SEE ALSO</h2>
<p><b>icmake</b>(1), <b>icmbuild</b>(1), <b>icmconf</b>(7), <b>icmstart.rc</b>(7).</p> <h2>BUGS</h2>
<p>Path names containing blanks are not supported.</p> <h2>COPYRIGHT</h2>
<p>This is free software, distributed under the terms of the GNU General Public License (GPL).</p> <h2>AUTHOR</h2>
<p>Frank B. Brokken (<b>f.b.brokken@rug.nl</b>).</p>
