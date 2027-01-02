---
title: "tj3ts_summary(1)"
name: "tj3ts_summary"
section: "1"
letter: "t"
url: "/docs/linux/man/1-tj3ts_summary/"
description: "tj3ts_summary – send out individual copies and a summary of accepted time sheets"
---

<p>tj3ts_summary – send out individual copies and a summary of accepted time sheets</p> <h2>SYNOPSIS</h2>
<pre><code>tj3ts_summary [options]</code></pre><h2>DESCRIPTION</h2>
<p>This program can be used to send out individual copies and a summary of all accepted time sheets a list of email addresses. The directory structures for templates and submitted time sheets must be present. The project data will be accesses via tj3client from a running TaskJuggler server process.</p> <h2>OPTIONS</h2>
<dl> 
<dt><b>-c</b>, <b>--config</b> &lt;FILE&gt;</dt> 
<dd>Use the specified YAML configuration file</dd> 
<dt><b>--silent</b></dt> 
<dd>Don't show program and progress information</dd> 
<dt><b>--no-color</b></dt> 
<dd>Don't use ANSI contol sequences to color the terminal output. Colors should only be used when spooling to an ANSI terminal. In case the detection fails, you can use this option to force colors to be off.</dd> 
<dt><b>--debug</b></dt> 
<dd>Enable Ruby debug mode</dd> 
<dt><b>-d</b>, <b>--directory</b> &lt;DIR&gt;</dt> 
<dd>Use the specified directory as working directory</dd> 
<dt><b>--dryrun</b></dt> 
<dd>Don't send out any emails or do SCM commits</dd> 
<dt><b>-r</b>, <b>--resource</b> &lt;ID&gt;</dt> 
<dd>Only generate summary for given resource</dd> 
<dt><b>-t</b>, <b>--to</b> &lt;EMAIL&gt;</dt> 
<dd>Send all individual reports and a summary report to this email address</dd> 
<dt><b>--sheet</b> &lt;EMAIL&gt;</dt> 
<dd>Send all reports to this email address</dd> 
<dt><b>--digest</b> &lt;EMAIL&gt;</dt> 
<dd>Send a summary report to this email address</dd> 
<dt><b>-e</b>, <b>--enddate</b> &lt;DAY&gt;</dt> 
<dd>The end date of the reporting period. Either as YYYY-MM-DD or day of week. 0: Sunday, 1: Monday and so on. The default value is 2026-02-02.</dd> 
<dt><b>-h</b>, <b>--help</b></dt> 
<dd>Show this message</dd> 
<dt><b>--version</b></dt> 
<dd>Show version info</dd>
</dl> <h2>ENVIRONMENT</h2>
<dl> 
<dt><b>HOME</b></dt> 
<dd>The user's home folder. Used to search for configuration file if not specified.</dd>
</dl> <h2>FILES</h2>
<p><b>.taskjugglerrc</b> or <b>taskjuggler.rc</b> tj3d searches for a config file named .taskjugglerrc or taskjuggler.rc in the current path, the user's home path as specified by the HOME environment variable or /etc/. At a minimum the file must configure an authentication key, an e-mail delivery method, project id, sender e-mail and receipients e.g.:</p>
<p>_global: <br/> authKey: ******** <br/> smtpServer: smtp.your_company.com <br/> projectId: acso <br/> _timesheets: <br/> senderEmail: 'TaskJuggler &lt;statussheets@taskjuggler.amd.com&gt;' <br/> _summary: <br/> sheetRecipients: <br/> - team@your_company.com</p>
<p>(the user should specify their own auth key and set file permissions accordingly). An alternative config file location may be specified using the -c, --config FILE option.</p>

<dl> 
<dt><b>timesheets.log</b></dt> 
<dd>The timesheets log file, created in the working directory.  </dd> 
<dt><b>TimeSheetTemplates</b></dt> 
<dd>Base directory of the sheet templates, created in the working directory.</dd>
</dl> <h2>COPYRIGHT</h2>
<p>Copyright © 2006, 2007, 2008, 2009, 2010, 2011, 2012, 2013, 2014, 2015, 2016, 2017, 2018, 2019, 2020</p>
<dl> 
 
<dd>by Chris Schlaeger &lt;cs@taskjuggler.org&gt;</dd>
</dl>
<p>This program is free software; you can redistribute it and/or modify it under the terms of version 2 of the GNU General Public License as published by the Free Software Foundation.</p>
<p>For more info about TaskJuggler see http://www.taskjuggler.org</p> <h2>SEE ALSO</h2>
<p>tj3ts_receiver(1) tj3ts_sender(1)</p>
<p>The full TaskJuggler manual is available online at http://www.taskjuggler.org/tj3/manual/, or via the tj3man command.</p>
