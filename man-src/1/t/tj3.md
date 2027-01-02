---
title: "tj3(1)"
name: "tj3"
section: "1"
letter: "t"
url: "/docs/linux/man/1-tj3/"
description: "tj3 – schedules tj3 projects and generates reports"
---

<p>tj3 – schedules tj3 projects and generates reports</p> <h2>SYNOPSIS</h2>
<pre><code>tj3 [options]</code></pre><h2>DESCRIPTION</h2>
<p>This is the main application. It reads in your project files, schedules the project and generates the reports.</p> <h2>OPTIONS</h2>
<dl> 
<dt><b>--config</b> &lt;FILE&gt;</dt> 
<dd>Use the specified YAML configuration file</dd> 
<dt><b>--silent</b></dt> 
<dd>Don't show program and progress information</dd> 
<dt><b>--no-color</b></dt> 
<dd>Don't use ANSI contol sequences to color the terminal output. Colors should only be used when spooling to an ANSI terminal. In case the detection fails, you can use this option to force colors to be off.</dd> 
<dt><b>--debug</b></dt> 
<dd>Enable Ruby debug mode</dd> 
<dt><b>--debuglevel</b> N</dt> 
<dd>Verbosity of debug output</dd> 
<dt><b>--debugmodules</b> x,y,z</dt> 
<dd>Restrict debug output to a list of modules</dd> 
<dt><b>--freeze</b></dt> 
<dd>Generate or update the booking file for the project. The file will have the same base name as the project file but has a <b>-bookings</b>.tji extension.</dd> 
<dt><b>--freezedate</b> &lt;date&gt;</dt> 
<dd>Use a different date than the current momentas cut-off date for the booking file</dd> 
<dt><b>--freezebytask</b></dt> 
<dd>Group the bookings in the booking file generated during a freeze by task instead of by resource.</dd> 
<dt><b>--check-time-sheet</b> &lt;tji-file&gt;</dt> 
<dd>Check the given time sheet</dd> 
<dt><b>--check-status-sheet</b> &lt;tji-file&gt;</dt> 
<dd>Check the given status sheet</dd> 
<dt><b>--warn-ts-deltas</b></dt> 
<dd>Turn on warnings for requested changes in time sheets</dd> 
<dt><b>--check-syntax</b></dt> 
<dd>Only parse the input files and check the syntax.</dd> 
<dt><b>--no-reports</b></dt> 
<dd>Just schedule the project, but don't generate any reports.</dd> 
<dt><b>--list-reports</b> &lt;report ID regular expression&gt;</dt> 
<dd>List id, formats and file name of all the defined reports that have IDs that match the specified regular expression.</dd> 
<dt><b>--report</b> &lt;report ID&gt;</dt> 
<dd>Only generate the report with the specified ID. This option can be used multiple times.</dd> 
<dt><b>--reports</b> &lt;report ID regular expression&gt;</dt> 
<dd>Only generate the reports that have IDs that match the specified regular expression. This option can be used multiple times.</dd> 
<dt><b>-f</b>, <b>--force-reports</b></dt> 
<dd>Generate reports despite scheduling errors</dd> 
<dt><b>--add-trace</b></dt> 
<dd>Append a current data set to all trace reports.</dd> 
<dt><b>--abort-on-warnings</b></dt> 
<dd>Abort program on warnings like we do on errors.</dd> 
<dt><b>-o</b> &lt;directory&gt;,</dt> 
<dd>Directory the reports should go into</dd>
</dl>
<p><b>--output-dir</b></p>
<dl> 
<dt><b>-c</b> N</dt> 
<dd>Maximum number of CPU cores to use</dd> 
<dt><b>-h</b>, <b>--help</b></dt> 
<dd>Show this message</dd> 
<dt><b>--version</b></dt> 
<dd>Show version info</dd>
</dl> <h2>ENVIRONMENT</h2>
<dl> 
<dt><b>TASKJUGGLER_DATA_PATH</b></dt> 
<dd>Override the path to the TaskJuggler data folder. The data folder contains the css, icons and scripts for TaskJuggler reports.  </dd> 
<dt><b>TZ</b></dt> 
<dd>The POSIX Time Zone environment variable. <p>Any environment variable may be used in a TaskJuggler file using the expression $(VAR_NAME).</p> </dd>
</dl> <h2>EXAMPLES</h2>
<p>tj3 tutorial.tjp</p> <h2>COPYRIGHT</h2>
<p>Copyright © 2006, 2007, 2008, 2009, 2010, 2011, 2012, 2013, 2014, 2015, 2016, 2017, 2018, 2019, 2020</p>
<dl> 
 
<dd>by Chris Schlaeger &lt;cs@taskjuggler.org&gt;</dd>
</dl>
<p>This program is free software; you can redistribute it and/or modify it under the terms of version 2 of the GNU General Public License as published by the Free Software Foundation.</p>
<p>For more info about TaskJuggler see http://www.taskjuggler.org</p> <h2>SEE ALSO</h2>
<p>tj3client(1), tj3d(1), tj3man(1), tj3ss_receiver(1), tj3ss_sender(1), tj3ts_receiver(1), tj3ts_sender(1), tj3ts_summary(1), tj3webd(1)</p>
<p>The full TaskJuggler manual is available online at http://www.taskjuggler.org/tj3/manual/, or via the tj3man command.</p>
