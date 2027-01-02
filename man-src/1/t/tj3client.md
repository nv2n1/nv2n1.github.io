---
title: "tj3client(1)"
name: "tj3client"
section: "1"
letter: "t"
url: "/docs/linux/man/1-tj3client/"
description: "tj3client – send commands and data to the TaskJuggler daemon"
---

<p>tj3client – send commands and data to the TaskJuggler daemon</p> <h2>SYNOPSIS</h2>
<pre><code>tj3client [options] &lt;command&gt; [arg1 arg2 ...]</code></pre><h2>DESCRIPTION</h2>
<p>The TaskJuggler client is used to send commands and data to the TaskJuggler daemon. The communication is done via TCP/IP.</p>
<p>The following commands are supported:</p>
<dl> 
 
<dd>status</dd> 
 
<dd>Display the status of the available projects</dd> 
 
<dd>terminate</dd> 
 
<dd>Terminate the TaskJuggler daemon</dd> 
 
<dd>add &lt;tjp file&gt; [&lt;tji file&gt; ...]</dd> 
 
<dd>Add a new project or update and existing one</dd> 
 
<dd>update</dd> 
 
<dd>Reload all projects that have modified files and are not being reloaded already</dd> 
 
<dd>remove &lt;project ID&gt; [&lt;project ID&gt; ...]</dd> 
 
<dd>Remove the project with the specified ID from the daemon</dd>
</dl>
<dl> 
<dt>report &lt;project ID&gt; &lt;report ID&gt; [&lt;report ID&gt; ...] [=</dt> 
<dd>[&lt;tji file&gt; ...]]</dd>
<dd>Generate the report with the provided ID for the project with the given ID</dd> 
 
<dd>list-reports &lt;project ID&gt; [report ID ]</dd> 
 
<dd>List all available reports of the project or those that match the provided report ID</dd> 
 
<dd>check-ts &lt;project ID&gt; &lt;time sheet&gt;</dd> 
 
<dd>Check the provided time sheet for correctness against the project with the given ID</dd> 
 
<dd>check-ss &lt;project ID&gt; &lt;status sheet&gt;</dd> 
 
<dd>Check the provided status sheet for correctness against the project with the given ID</dd></dl> <h2>OPTIONS</h2>
<dl> 
<dt><b>-c</b>, <b>--config</b> &lt;FILE&gt;</dt> 
<dd>Use the specified YAML configuration file</dd> 
<dt><b>--silent</b></dt> 
<dd>Don't show program and progress information</dd> 
<dt><b>--no-color</b></dt> 
<dd>Don't use ANSI contol sequences to color the terminal output. Colors should only be used when spooling to an ANSI terminal. In case the detection fails, you can use this option to force colors to be off.</dd> 
<dt><b>--debug</b></dt> 
<dd>Enable Ruby debug mode</dd> 
<dt><b>-p</b>, <b>--port</b> &lt;NUMBER&gt;</dt> 
<dd>Use the specified TCP/IP port</dd> 
<dt><b>--urifile</b> &lt;FILE&gt;</dt> 
<dd>If the port is 0, use this file to get the URI of the server.</dd> 
<dt><b>-r</b>, <b>--regexp</b></dt> 
<dd>The report IDs are not fixed but regular expressions that match a set of reports</dd> 
<dt><b>--unsafe</b></dt> 
<dd>Run the program without sandbox protection. This is not recommended for normal operation! It may only be used for debugging or testing purposes.</dd> 
<dt><b>--format</b> [FORMAT]</dt> 
<dd>Request the report to be generated in the specifiedformat. Use multiple options to request multiple formats. Supported formats are csv, html, niku and tjp. By default, the formats specified in the report definition are used.</dd> 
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
</dl> <h2>EXAMPLES</h2>
<dl> 
<dt>Load a project:</dt> 
<dd>tj3client add yourproject.tjp</dd> 
<dt>List available reports for a project:</dt> 
<dd>tj3client list-reports &lt;project_id&gt;</dd> 
<dt>Generate a report:</dt> 
<dd>tj3client report &lt;project_id&gt; &lt;report_id&gt;</dd> 
<dt>Terminate a running instance of the server:</dt> 
<dd>tj3client terminate</dd>
</dl> <h2>COPYRIGHT</h2>
<p>Copyright © 2006, 2007, 2008, 2009, 2010, 2011, 2012, 2013, 2014, 2015, 2016, 2017, 2018, 2019, 2020</p>
<dl> 
 
<dd>by Chris Schlaeger &lt;cs@taskjuggler.org&gt;</dd>
</dl>
<p>This program is free software; you can redistribute it and/or modify it under the terms of version 2 of the GNU General Public License as published by the Free Software Foundation.</p>
<p>For more info about TaskJuggler see http://www.taskjuggler.org</p> <h2>SEE ALSO</h2>
<p>tj3d(1)</p>
<p>The full TaskJuggler manual is available online at http://www.taskjuggler.org/tj3/manual/, or via the tj3man command.</p>
