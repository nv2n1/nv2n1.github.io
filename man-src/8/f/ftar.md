---
title: "ftar(8)"
name: "ftar"
section: "8"
letter: "f"
url: "/docs/linux/man/8-ftar/"
description: "ftar – extract tar files using classes"
---

<p>ftar – extract tar files using classes</p> <h2>SYNOPSIS</h2>
<pre><code>ftar [options] SOURCE</code></pre><h2>DESCRIPTION</h2>
<p>Extract an archive from SOURCE to its target directory using classes.</p>
<p>SOURCE is a directory which contains one or more template files for the source archive to extract. Depending on the list of defined classes, one or more archives of the source directory are selected and extracted to the target. The base target directory is the name of the source directory. Template files must have suffix .tar, .tgz, .tar.gz, .tar.xz, .txz, .tbz2 or .tar.bz2 depending on the type of archive.</p>
<p>The exit code returned by ftar is mostly 0. For every successfully extracted tar file, a log message is printed to standard output.</p> <h2>OPTIONS</h2>
<dl> 
<dt>Options -c, -s, -t (or their analog variables) and a SOURCE are required.</dt> 
 
<dt><b>-1</b></dt> 
<dd>Use only one archive file matching a class name.</dd> 
<dt><b>-c </b><i>class[class]</i></dt> 
<dd>Define classes. Multiple classes must be space separated. The first class has the lowest priority. If not specified, use the classes from the file /tmp/FAI_CLASES.</dd> 
<dt><b>-d</b></dt> 
<dd>Delete all files in target directory before extracting the archive(s).</dd> 
<dt><b>-D</b></dt> 
<dd>Create debugging output.</dd> 
<dt><b>-h</b></dt> 
<dd>Show help, version and summary of options.</dd> 
<dt><b>-i</b></dt> 
<dd>Ignore warnings about no matching class and always exit with 0.</dd> 
<dt><b>-r</b></dt> 
<dd>Recursively remove files in target directory before extracting archive.</dd> 
<dt><b>-s </b><i>source_dir</i></dt> 
<dd>Look for SOURCE files relative to <i>source_dir</i>. Use $FAI/files if not specified.</dd> 
<dt><b>-t </b><i>target_dir</i></dt> 
<dd>Extract archives relative to <i>target_dir</i>. Use $FAI_ROOT if not specified.</dd> 
<dt><b>-v</b></dt> 
<dd>Be verbose. Not yet used.   </dd>
</dl> <h2>EXAMPLES</h2>
<p>Suppose the source directory /files/usr/local consists of the following files:</p>
<p>DATALESS.tar.gz ant01.tar.bz2</p>
<p>Each file is a compressed archive. If only class DATALESS is defined, the following command</p>
<p> <br/> # ftar -s /files -t /target /usr/local</p>
<p>is equal to</p>
<p> <br/> # tar -C /target/usr/local -zxf /files/usr/local/DATALESS.tar.gz</p>
<p>If additionally class ant01 is defined, the following command is also executed</p>
<p> <br/> # tar -C /target/usr/local -jxf /files/usr/local/ant01.tar.bz2</p>
<p>If only one archive should be extracted, the class with highest priority is used.</p>
 <h2>NOTES</h2>
<p>Do not create a file DEFAULT if no reasonable default configuration file can be used. It's better to exit with an error than to extract a wrong archive.</p>
<p>This command can also be used to maintain your complete directory trees on a huge number of hosts.</p> <h2>SEE ALSO</h2>
<p><i>fcopy</i>(8)</p>
<p>This program is part of FAI (Fully Automatic Installation). See the FAI manual for more information on how to use ftar. The FAI homepage is https://fai-project.org.</p>
 <h2>AUTHOR</h2>
<p>Thomas Lange &lt;lange@cs.uni-koeln.de&gt;</p>
