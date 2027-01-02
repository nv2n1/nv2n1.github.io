---
title: "tj3webd(1)"
name: "tj3webd"
section: "1"
letter: "t"
url: "/docs/linux/man/1-tj3webd/"
description: "tj3webd – TaskJuggler reports web server"
---

<p>tj3webd – TaskJuggler reports web server</p> <h2>SYNOPSIS</h2>
<pre><code>tj3webd [options]</code></pre><h2>DESCRIPTION</h2>
<p>The TaskJuggler web server can be used to serve the HTTP reports of TaskJuggler projects to be viewed by any HTML5 compliant web browser. It uses the TaskJuggler daemon (tj3d) for data hosting and report generation.</p> <h2>OPTIONS</h2>
<dl> 
<dt><b>-c</b>, <b>--config</b> &lt;FILE&gt;</dt> 
<dd>Use the specified YAML configuration file</dd> 
<dt><b>--silent</b></dt> 
<dd>Don't show program and progress information</dd> 
<dt><b>--no-color</b></dt> 
<dd>Don't use ANSI contol sequences to color the terminal output. Colors should only be used when spooling to an ANSI terminal. In case the detection fails, you can use this option to force colors to be off.</dd> 
<dt><b>--debug</b></dt> 
<dd>Enable Ruby debug mode</dd> 
<dt><b>-d</b>, <b>--dont-daemonize</b></dt> 
<dd>Don't put program into daemon mode. Keep it connected to the terminal and show debug output.</dd> 
<dt><b>-p</b>, <b>--port</b> &lt;NUMBER&gt;</dt> 
<dd>Use the specified TCP/IP port to connect to the TaskJuggler daemon (Default: 8474).</dd> 
<dt><b>--pidfile</b> &lt;FILE NAME&gt;</dt> 
<dd>Write the process ID of the daemon to the specified file.</dd> 
<dt><b>--logfile</b> &lt;FILE NAME&gt;</dt> 
<dd>Log daemon messages to the specified file.</dd> 
<dt><b>--urifile</b> &lt;FILE NAME&gt;</dt> 
<dd>If the port is 0, use this file to read the URI of the TaskJuggler daemon.</dd> 
<dt><b>--webserver-port</b> &lt;NUMBER&gt;</dt> 
<dd>Use the specified TCP/IP port to serve web browser requests (Default: 8080).</dd> 
<dt><b>-h</b>, <b>--help</b></dt> 
<dd>Show this message</dd> 
<dt><b>--version</b></dt> 
<dd>Show version info</dd>
</dl> <h2>ENVIRONMENT</h2>
<dl> 
<dt><b>HOME</b></dt> 
<dd>The user's home folder. Used to search for configuration file if not specified.</dd>
</dl> <h2>FILES</h2>
<dl> 
<dt><b>.taskjugglerrc</b> or <b>taskjuggler.rc</b></dt> 
<dd>tj3d searches for a config file named .taskjugglerrc or taskjuggler.rc in the current path, the user's home path as specified by the HOME environment variable or /etc/. At a minimum the file must contain: <p>_global: <br/> authKey: ********</p> <p>(the user should specify their own auth key and set file permissions accordingly). An alternative config file location may be specified using the -c, --config FILE option.</p> </dd>
</dl> <h2>COPYRIGHT</h2>
<p>Copyright © 2006, 2007, 2008, 2009, 2010, 2011, 2012, 2013, 2014, 2015, 2016, 2017, 2018, 2019, 2020</p>
<dl> 
 
<dd>by Chris Schlaeger &lt;cs@taskjuggler.org&gt;</dd>
</dl>
<p>This program is free software; you can redistribute it and/or modify it under the terms of version 2 of the GNU General Public License as published by the Free Software Foundation.</p>
<p>For more info about TaskJuggler see http://www.taskjuggler.org</p> <h2>SEE ALSO</h2>
<p>tj3d(1)</p>
<p>The full TaskJuggler manual is available online at http://www.taskjuggler.org/tj3/manual/, or via the tj3man command.</p>
