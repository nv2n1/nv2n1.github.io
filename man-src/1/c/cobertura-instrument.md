---
title: "cobertura-instrument(1)"
name: "cobertura-instrument"
section: "1"
letter: "c"
url: "/docs/linux/man/1-cobertura-instrument/"
description: "cobertura-instrument – add coverage instrumentation to existing classes"
---

<p>cobertura-instrument – add coverage instrumentation to existing classes</p> <h2>SYNOPSIS</h2>
<pre><code>cobertura-instrument [--basedir dir] [--datafile file] [--destination dir] [--ignore regex] classes [...]</code></pre><h2>DESCRIPTION</h2>
<p><b>cobertura-instrument</b> inserts instrumentation instructions directly into your compiled Java classes. When these instructions are encountered by the Java Virtual Machine, the inserted code increments various counters so that it is possible to tell which instructions have been encountered and which have not.</p>
 <h2>OPTIONS</h2>
<p>Classes may be specified individually, or as a directory tree containing multiple classes.</p>
<dl> 
<dt><b>--basedir dir</b> </dt> 
<dd>Specify the base directory containing the classes you want to instrument. This command line parameter should appear before any classes. If you are instrumenting classes in different directories, you should specify multiple basedirs.  </dd> 
<dt><b>--datafile file</b> </dt> 
<dd>Specify the name of the file to use for storing the metadata about your classes. This is a single file containing serialized Java classes. It contains information about the names of classes in your project, their method names, line numbers, etc. It will be updated as your tests are run, and will be referenced by the Cobertura reporting command. Default value: &quot;./cobertura.ser&quot;.  </dd> 
<dt><b>--destination dir</b> </dt> 
<dd>Specify the output directory for the instrumented classes. If no destination directory is specified, then the uninstrumented classes will be overwritten with their instrumented counterparts.  </dd> 
<dt><b>--ignore regex</b> </dt> 
<dd>Specify a regular expression to filter out certain lines of your source code. This is useful for ignoring logging statements, for example. You can have as many &lt;ignore/&gt; statements as you want. By default no files are ignored.</dd> 
<dt><b>--auxClasspath</b> </dt> 
<dd>Add any classes/jars that cobertura is unable to find during instrumentation.</dd>
</dl> <h2>SEE ALSO</h2>
<p>junit(1), cobertura-check(1), cobertura-report(1), cobertura-merge(1).</p> <h2>AUTHOR</h2>
<p>This manual page was written by Miguel Landaeta &lt;miguel@miguel.cc&gt; for the <b>Debian</b> system (but may be used by others). Permission is granted to copy, distribute and/or modify this document under the terms of the terms of GNU General Public License, Version 2 or any later version published by the Free Software Foundation.</p>

<p>On Debian systems, the complete text of the GNU General Public License can be found in /usr/share/common-licenses/GPL.</p>
