---
title: "ant(1)"
name: "ant"
section: "1"
letter: "a"
url: "/docs/linux/man/1-ant/"
description: "ant – a Java based make tool."
---

<p>ant – a Java based make tool.</p>
 <h2>SYNOPSIS</h2>
<pre><code>ant [OPTIONS] [TARGET [TARGET2 [TARGET3] ...]]</code></pre><h2>DESCRIPTION</h2>
<p>Like <b>make</b> <b>ant</b> is a tool by which projects can be build. But unlike it, <b>ant</b> is based on Java which means it will run on every platform for which a Java Virtual Machine is available. This makes it a great tool for building Java software.</p>
<p>By default it takes information from <b>build.xml</b> which describes the targets.</p>

<dl> 
<dt><b>-help, -h</b></dt> 
<dd>print help on the command line options</dd> 
<dt><b>-projecthelp, -p</b></dt> 
<dd>print project help information</dd> 
<dt><b>-version</b></dt> 
<dd>print the version information</dd> 
<dt><b>-diagnostics</b></dt> 
<dd>print information that might be helpful to diagnose or report problems</dd> 
<dt><b>-quiet, -q</b></dt> 
<dd>be extra quiet</dd> 
<dt><b>-silent, -S</b></dt> 
<dd>print nothing but task outputs and build failures</dd> 
<dt><b>-verbose, -v</b></dt> 
<dd>be extra verbose</dd> 
<dt><b>-debug, -d</b></dt> 
<dd>print debugging information</dd> 
<dt><b>-emacs, -e</b></dt> 
<dd>produce logging information without adornments</dd> 
<dt><b>-lib</b> &lt;<i>path</i>&gt;</dt> 
<dd>specifies a path to search for jars and classes</dd> 
<dt><b>-logfile</b> &lt;<i>file</i>&gt;</dt> 
<dd>use the given file to output log to</dd> 
<dt><b>-logger</b> &lt;<i>classname</i>&gt;</dt> 
<dd>use the given class to perform logging</dd> 
<dt><b>-listener</b> &lt;<i>classname</i>&gt;</dt> 
<dd>add an instance of the given class as a project listener</dd> 
<dt><b>-noinput</b></dt> 
<dd>do not allow interactive input</dd> 
<dt><b>-buildfile, -file, -f</b> &lt;<i>file</i>&gt;</dt> 
<dd>use the given buildfile instead of the default <b>build.xml</b> file. This is the <b>ant</b> equivalent of <b>Makefile</b></dd> 
<dt><b>-D</b>&lt;<i>property</i>&gt;=&lt;<i>value</i>&gt;</dt> 
<dd>use value for the given property</dd> 
<dt><b>-keep-going, -k</b></dt> 
<dd>execute all targets that do not depend on failed target(s)</dd> 
<dt><b>-propertyfile</b> &lt;<i>name</i>&gt;</dt> 
<dd>load all properties from file with -D properties taking precedence</dd> 
<dt><b>-inputhandler</b> &lt;<i>class</i>&gt;</dt> 
<dd>the class which will handle input requests</dd> 
<dt><b>-find, -s</b> &lt;<i>file</i>&gt;</dt> 
<dd>search for buildfile towards the root of the filesystem and use it</dd> 
<dt><b>-nice</b> &lt;<i>number</i>&gt;</dt> 
<dd>A niceness value for the main thread: 1 (lowest) to 10 (highest); 5 is the default</dd> 
<dt><b>-nouserlib</b></dt> 
<dd>Run ant without using the jar files from ${user.home}/.ant/lib</dd> 
<dt><b>-noclasspath</b></dt> 
<dd>Run ant without using CLASSPATH</dd> 
<dt><b>-autoproxy</b></dt> 
<dd>Java 5 or later : use the OS proxy settings</dd> 
<dt><b>-main</b> &lt;<i>class</i>&gt;</dt> 
<dd>Override Ant's normal entry point  </dd>
</dl> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/1-make/">make</a></b>(1) <b><a href="/docs/linux/man/1-mvn/">mvn</a></b>(1)</p>
 <h2>AUTHOR</h2>
<p>This manpage is written by Egon Willighagen &lt;egonw@sci.kun.nl&gt;</p>
