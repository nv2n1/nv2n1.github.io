---
title: "tj3man(1)"
name: "tj3man"
section: "1"
letter: "t"
url: "/docs/linux/man/1-tj3man/"
description: "tj3man – get documentation for TaskJuggler keywords or generate user manual"
---

<p>tj3man – get documentation for TaskJuggler keywords or generate user manual</p> <h2>SYNOPSIS</h2>
<pre><code>tj3man [options]</code></pre><h2>DESCRIPTION</h2>
<p>This program can be used to generate the user manual in HTML format or to get a textual help for individual keywords.</p> <h2>OPTIONS</h2>
<dl> 
<dt><b>-c</b>, <b>--config</b> &lt;FILE&gt;</dt> 
<dd>Use the specified YAML configuration file</dd> 
<dt><b>--silent</b></dt> 
<dd>Don't show program and progress information</dd> 
<dt><b>--no-color</b></dt> 
<dd>Don't use ANSI contol sequences to color the terminal output. Colors should only be used when spooling to an ANSI terminal. In case the detection fails, you can use this option to force colors to be off.</dd> 
<dt><b>--debug</b></dt> 
<dd>Enable Ruby debug mode</dd> 
<dt><b>-d</b>, <b>--dir</b> &lt;directory&gt;</dt> 
<dd>directory to put the manual</dd> 
<dt><b>--html</b></dt> 
<dd>Show the user manual in your local web browser. By default, Firefox is used or the browser specified with the $BROWSER environment variable.</dd> 
<dt><b>--browser</b> &lt;command&gt;</dt> 
<dd>Specify the command to start your web browser. The default is 'firefox'.</dd> 
<dt><b>-m</b>, <b>--manual</b></dt> 
<dd>Generate the user manual into the current directory or the directory specified with the <b>-d</b> option.</dd> 
<dt><b>-h</b>, <b>--help</b></dt> 
<dd>Show this message</dd> 
<dt><b>--version</b></dt> 
<dd>Show version info</dd>
</dl> <h2>ENVIRONMENT</h2>
<dl> 
<dt><b>BROWSER</b></dt> 
<dd>The web browser used to display the user manual as HTML.</dd>
</dl> <h2>EXAMPLES</h2>
<p>tj3man shift <br/> tj3man --html shift.timesheet <br/> tj3man --html</p> <h2>COPYRIGHT</h2>
<p>Copyright © 2006, 2007, 2008, 2009, 2010, 2011, 2012, 2013, 2014, 2015, 2016, 2017, 2018, 2019, 2020</p>
<dl> 
 
<dd>by Chris Schlaeger &lt;cs@taskjuggler.org&gt;</dd>
</dl>
<p>This program is free software; you can redistribute it and/or modify it under the terms of version 2 of the GNU General Public License as published by the Free Software Foundation.</p>
<p>For more info about TaskJuggler see http://www.taskjuggler.org</p> <h2>SEE ALSO</h2>
<p>tj3(1)</p>
<p>The TaskJuggler manual is also available online at http://www.taskjuggler.org/tj3/manual/.</p>
