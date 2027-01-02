---
title: "tj3d(1)"
name: "tj3d"
section: "1"
letter: "t"
url: "/docs/linux/man/1-tj3d/"
description: "tjd3 – the TaskJuggler daemon"
---

<p>tjd3 – the TaskJuggler daemon</p> <h2>SYNOPSIS</h2>
<pre><code>tj3d [options] [&lt;tjp file&gt; [&lt;tji file&gt; ...] ...]</code></pre><h2>DESCRIPTION</h2>
<p>The TaskJuggler daemon can be used to quickly generate reports for a number of scheduled projects that are resident in memory. Once the daemon has been started tj3client can be used to control it.</p> <h2>OPTIONS</h2>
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
<dd>Use the specified TCP/IP port to serve tj3client requests (Default: 8474).</dd> 
<dt><b>--logfile</b> &lt;FILE NAME&gt;</dt> 
<dd>Log daemon messages to the specified file.</dd> 
<dt><b>--urifile</b> &lt;FILE NAME&gt;</dt> 
<dd>If the port is 0, use this file to store the URI of the server.</dd> 
<dt><b>-w</b>, <b>--webserver</b></dt> 
<dd>Start a web server that serves the reports of the loaded projects.</dd> 
<dt><b>--webserver-port</b> &lt;NUMBER&gt;</dt> 
<dd>Use the specified TCP/IP port to serve web browser requests (Default: 8080).</dd> 
<dt><b>-h</b>, <b>--help</b></dt> 
<dd>Show this message</dd> 
<dt><b>--version</b></dt> 
<dd>Show version info</dd>
</dl> <h2>SECURITY</h2>
<p>The author advises: &quot;the daemon has not received any kind of security review ... only use the daemon in a trusted environment with only trusted users!&quot;</p> <h2>ENVIRONMENT</h2>
<dl> 
<dt><b>HOME</b></dt> 
<dd>The user's home folder. Used to search for configuration file if not specified.</dd>
</dl> <h2>FILES</h2>
<dl> 
<dt><b>.taskjugglerrc</b> or <b>taskjuggler.rc</b></dt> 
<dd>tj3d searches for a config file named .taskjugglerrc or taskjuggler.rc in the current path, the user's home path as specified by the HOME environment variable or /etc/. At a minimum the file must contain: <p>_global: <br/> authKey: ********</p> <p>(the user should specify their own auth key and set file permissions accordingly). An alternative config file location may be specified using the -c, --config FILE option.</p>  </dd> 
<dt><b>tj3d.log</b></dt> 
<dd> <p>The tj3d log file, created in the working directory. Location can be overridden using the --logfile FILE option.</p> </dd>
</dl> <h2>COPYRIGHT</h2>
<p>Copyright © 2006, 2007, 2008, 2009, 2010, 2011, 2012, 2013, 2014, 2015, 2016, 2017, 2018, 2019, 2020</p>
<dl> 
 
<dd>by Chris Schlaeger &lt;cs@taskjuggler.org&gt;</dd>
</dl>
<p>This program is free software; you can redistribute it and/or modify it under the terms of version 2 of the GNU General Public License as published by the Free Software Foundation.</p>
<p>For more info about TaskJuggler see http://www.taskjuggler.org</p> <h2>SEE ALSO</h2>
<p>tj3client(1)</p>
<p>The full TaskJuggler manual is available online at http://www.taskjuggler.org/tj3/manual/, or via the tj3man command.</p>
