---
title: "gbw3(1)"
name: "gbw3"
section: "1"
letter: "g"
url: "/docs/linux/man/1-gbw3/"
description: "gbs3 – GAMBAS Scripter"
---

<p>gbs3 – GAMBAS Scripter</p>
 <h2>SYNOPSIS</h2>
<pre><code>gbs3 [options] [--] [&lt;script file&gt; | -]
gbs3 --convert-project &lt;source project directory&gt; &lt;destination script directory&gt;</code></pre> <h2>DESCRIPTION</h2>
<p>Gambas is a free development environment based on a Basic interpreter with object extensions, a mix of Java(tm) and Visual Basic(tm). With Gambas, you can quickly design your program GUI with Qt or GTK+, access database systems like MySQL, PostgreSQL, SQlite or ODBC databases, pilot applications with DBus, translate your program into many languages, create GStreamer, OpenGL or SDL applications, and so on...</p>
<p><b>gbs3</b> is the interpreter that allows you to compile and execute a Gambas script. <br/> <b>gbs3</b> may also be used to convert a gambas project to a script</p>
 <h2>OPTIONS</h2>
<dl> 
<dt><b>-b, --buildonly</b></dt> 
<dd>process and compile the script without executing it</dd> 
<dt><b>-c, --nocache</b></dt> 
<dd>force the script compilation (do not check cache)</dd> 
<dt><b>-e</b></dt> 
<dd>execute the source code provided by the command line ( ':' separator )</dd> 
<dt><b>-f, --fast</b></dt> 
<dd>use just-in-time compiler TP <b>-g, --debug</b> add debugging information to application</dd> 
<dt><b>-h, --help</b></dt> 
<dd>display help and exit</dd> 
<dt><b>-l, --list</b></dt> 
<dd>display a list of available Components or Libraries, '-l component' or '-l library'</dd> 
<dt><b>-L, --license</b></dt> 
<dd>display license</dd> 
<dt><b>-S --strict</b></dt> 
<dd>fail if 'Public' or 'Sub' are defined without a 'main' function otherwise create main()</dd> 
<dt><b>-t, --trace</b></dt> 
<dd>turn on tracing option during execution</dd> 
<dt><b>-T, --terse</b></dt> 
<dd>only print a very terse error report on compile errors</dd> 
<dt><b>-u, --use</b></dt> 
<dd>load component or libraries ('comp1,comp2,lib1...')</dd> 
<dt><b>-v, --verbose</b></dt> 
<dd>be verbose</dd> 
<dt><b>-V, --version</b></dt> 
<dd>display version</dd> 
<dt><b>-w, --warnings</b></dt> 
<dd>display warnings during compilation</dd> 
<dt><b>--convert-project</b></dt> 
<dd>convert a simple project to a script  </dd>
</dl> <h2>PROJECT CONVERSION</h2>
<p><b>gbs3</b> can convert a gambas project to an executable script file using the --convert-project option. <br/> The input project directory is used to createthe script which is written to the output script directory. <br/> The script is created and named the same as the originating project.</p>
<p><b>gbs3</b> MyProjectDirectory DestinationScriptDirectory</p>
 <h2>EXAMPLE</h2>
<p>#!/usr/bin/env gbs3 <br/> for i as integer = 0 to 10 <br/> print i;; <br/> next</p>
 <h2>AVAILABILITY</h2>
<p>The latest version of Gambas can always be obtained from <b>gambas.sourceforge.net</b>, documentation about the language is at <b>http://gambaswiki.org/wiki</b>.</p>
 <h2>REPORTING BUGS</h2>
<p>Report bugs to <b>http://gambaswiki.org/bugtracker</b></p>
 <h2>COPYRIGHT</h2>
<p>Copyright© Benoît Minisini &lt;benoit.minisini@gambas-basic.org&gt;;</p>
<p>This is free software; see the source for copying conditions. There is NO warranty; not even for MERCHANTABILITY or FITNESS FOR A PARTICULAR PURPOSE.</p>
