---
title: "gbs3.gambas(1)"
name: "gbs3-gambas"
section: "1"
letter: "g"
url: "/docs/linux/man/1-gbs3-gambas/"
description: "gbs3 – GAMBAS Scripter."
---

<p><b>gbs3 - GAMBAS Scripter.</b></p>
 <h2>SYNOPSIS</h2>
<pre><code>gbs3 [options] [--] [&lt;script file&gt; | &lt;project directory&gt; | -]
gbs3 --convert-project &lt;source project directory&gt; &lt;destination script directory&gt;
gbs3 --convert-script &lt;script file&gt; [&lt;Destination where project directory is created&gt;]
gbs3 [-p | --plugin] &lt;script file&gt; [&lt;Destination directory where plugin is created&gt;]</code></pre><h2>DESCRIPTION</h2>
<p>Gambas is a free development environment based on a Basic interpreter with object extensions, a mix of Java(tm) and Visual Basic(tm). With Gambas, you can quickly design your program GUI with Qt or GTK+, access database systems like MySQL, PostgreSQL, SQlite or ODBC databases, pilot applications with DBus, translate your program into many languages, create GStreamer, OpenGL or SDL applications, and so on...</p>
<p><b>gbs3</b> is the interpreter that allows you to compile and execute a Gambas script. <br/> <b>gbs3</b> may also be used to convert a Gambas project to a script or a script back to a project.</p>
 <h2>OPTIONS</h2>
<dl> 
<dt><b>-b, --buildonly</b></dt> 
<dd>process and compile the script without executing it</dd> 
<dt><b>-c, --nocache</b></dt> 
<dd>force the script compilation (do not check cache)</dd> 
<dt><b>--convert-project</b></dt> 
<dd>convert a Gambas project into an executable Gambas script file</dd> 
<dt><b>--convert-script</b></dt> 
<dd>convert a Gambas script file into a Gambas project</dd> 
<dt><b>-e</b></dt> 
<dd>execute the source code provided by the command line ( ':' separator )</dd> 
<dt><b>-f, --fast</b></dt> 
<dd>use just-in-time compiler</dd> 
<dt><b>-g, --debug</b></dt> 
<dd>add debugging information to application</dd> 
<dt><b>-h, --help</b></dt> 
<dd>display help and exit</dd> 
<dt><b>-l, --list</b></dt> 
<dd>display a list of available Components or Libraries, '-l component' or '-l library'</dd> 
<dt><b>-L, --license</b></dt> 
<dd>display license</dd> 
<dt><b>-p, --plugin</b></dt> 
<dd>generate a plugin executable that can be loaded by other scripts</dd> 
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
<dd>display warnings during compilation  </dd>
</dl> <h2>PROJECT CONVERSION</h2>
<p><b>gbs3</b> can convert a Gambas project into an executable script file using the --convert-project option. The input project directory is used to create the script which is written to the output script directory. The script is created and named the same as the originating project. <br/> <b>gbs3</b> MyProjectDirectory DestinationScriptDirectory</p>

 <h2>SCRIPT CONVERSION</h2>
<p><b>gbs3</b> can convert a script file to a full Gambas project using the --convert-script option. <br/> The input script is translated into a project by the same basename as the script and is created in the specified directory. In the case in which no output directory is specified, the environment variable PWD is used as the location to create the Gambas project. <br/> <b>gbs3</b> MyScript.gbs ~/Projects <br/> This created the project 'MyScript' directory in the users 'Projects' directory.</p>
 <h2>PLUGINS</h2>
<p><b>gbs3</b> can create plugins that can be used by other scripts or Gambas applications after being built using the --plugin or -p option. Plugins are created in a user-selected directory and are also executed and cached in this directory, unlike a normal script, in which executables are created in the temp directory and are executed from there. This allows plugins to persist after the scripter exits. <br/> If no output destination is specified, then the plugin is created in the ~/.local/lib/gambas directory. and may be loaded from there using the component.load() function. <br/> <b>gbs3</b> MyPluginScript [Plugin Destination Directory]</p>
 <h2>EXAMPLE</h2>
<p>#!/usr/bin/env gbs3 <br/> for i as integer = 0 to 10 <br/> print i;; <br/> next</p>
 <h2>AVAILABILITY</h2>
<p>The latest version of Gambas can always be obtained from <br/> <b>gambas.sourceforge.net</b>, <br/> documentation about the language is at <br/> <b>http://gambaswiki.org/wiki</b>.</p>
 <h2>REPORTING BUGS</h2>
<p>Report bugs to <b>http://gambaswiki.org/bugtracker</b></p>
 <h2>COPYRIGHT</h2>
<p>Copyright© Benoît Minisini &lt;benoit.minisini@gambas-basic.org&gt;;</p>
<p>This is free software; see the source for copying conditions. There is NO warranty; not even for MERCHANTABILITY or FITNESS FOR A PARTICULAR PURPOSE.</p>
