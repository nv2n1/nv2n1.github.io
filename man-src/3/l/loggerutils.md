---
title: "loggerUtils(3)"
name: "loggerutils"
section: "3"
letter: "l"
url: "/docs/linux/man/3-loggerutils/"
description: "logger::utils – Utilities for logger"
---

<p>logger::utils – Utilities for logger</p> <h2>SYNOPSIS</h2>
<p>package require Tcl 8.5 9</p><p>package require logger::utils ?1.3.2?</p><p>::logger::utils::createFormatCmd formatString</p><p>::logger::utils::createLogProc -procName procName ?options...?</p><p>::logger::utils::applyAppender -appender appenderType ?options...?</p><p>::logger::utils::autoApplyAppender command command-string log op args...</p><pre><code></code></pre><h2>DESCRIPTION</h2>
<p>This package adds template based <i>appenders</i>.</p>
<dl> 
<dt><b>::logger::utils::createFormatCmd</b> <i>formatString</i></dt> 
<dd>This command translates <i>formatString</i> into an expandable command string. The following strings are the known substitutions (from log4perl) allowed to occur in the <i>formatString</i>:</dd>
</dl> <dl> 
<dt>%c</dt> 
<dd>Category of the logging event</dd> 
<dt>%C</dt> 
<dd>Fully qualified name of logging event</dd> 
<dt>%d</dt> 
<dd>Current date in yyyy/MM/dd hh:mm:ss</dd> 
<dt>%H</dt> 
<dd>Hostname</dd> 
<dt>%m</dt> 
<dd>Message to be logged</dd> 
<dt>%M</dt> 
<dd>Method where logging event was issued</dd> 
<dt>%p</dt> 
<dd>Priority of logging event</dd> 
<dt>%P</dt> 
<dd>Pid of current process</dd>
</dl> <dl> 
<dt><b>::logger::utils::createLogProc</b> <b>-procName</b> <i>procName</i> ?<i>options</i>...?</dt> 
<dd>This command ...</dd>
</dl> <dl> 
<dt><b>-procName</b> procName</dt> 
<dd>The name of the procedure to create.</dd> 
<dt><b>-conversionPattern</b> pattern</dt> 
<dd>See <b>::logger::utils::createFormatCmd</b> for the substitutions allowed in the <i>pattern</i>.</dd> 
<dt><b>-category</b> category</dt> 
<dd>The category (service).</dd> 
<dt><b>-priority</b> priority</dt> 
<dd>The priority (level).</dd> 
<dt><b>-outputChannel</b> channel</dt> 
<dd>channel to output on (default stdout)</dd>
</dl> <dl> 
<dt><b>::logger::utils::applyAppender</b> <b>-appender</b> <i>appenderType</i> ?<i>options</i>...?</dt> 
<dd>This command will create an appender for the specified logger services. If no service is specified then the appender will be added as the default appender for the specified levels. If no levels are specified, then all levels are assumed.  </dd>
</dl> <dl> 
<dt><b>-service</b> loggerservices</dt> 
 
<dt><b>-serviceCmd</b> loggerserviceCmds</dt> 
<dd>Name of the logger instance to modify. <b>-serviceCmd</b> takes as input the return of <b>logger::init</b>.</dd> 
<dt><b>-appender</b> appenderType</dt> 
<dd>Type of the appender to use. One of <b>console</b>, <b>colorConsole</b>.</dd> 
<dt><b>-appenderArgs</b> appenderArgs</dt> 
<dd>Additional arguments to apply to the appender. The argument of the option is a list of options and their arguments. <p>For example</p> </dd>
</dl> <pre>logger::utils::applyAppender -serviceCmd $log -appender console -appenderArgs {-conversionPattern {\[%M\] \[%p\] - %m}}
</pre> <dl> 
 
<dd>The usual Tcl quoting rules apply.</dd>
</dl>
<dl> 
<dt><b>-levels</b> levelList</dt> 
<dd>The list of levels to apply this appender to. If not specified all levels are assumed.</dd>
</dl> <p>Example of usage:</p>
 <pre>   % set log [logger::init testLog]
   ::logger::tree::testLog
   % logger::utils::applyAppender -appender console -serviceCmd $log
   % ${log}::error &quot;this is an error&quot;
   [2005/08/22 10:14:13] [testLog] [global] [error] this is an error
</pre> <dl> 
<dt><b>::logger::utils::autoApplyAppender</b> <i>command</i> <i>command-string</i> <i>log</i> <i>op</i> <i>args</i>...</dt> 
<dd>This command is designed to be added via <b>trace leave</b> to calls of <b>logger::init</b>. It will look at preconfigured state (via <b>::logger::utils::applyAppender</b>) to autocreate appenders for newly created logger instances. It will return its argument <i>log</i>. <p>Example of usage:</p>  </dd>
</dl> <pre>  logger::utils::applyAppender -appender console
  set log [logger::init applyAppender-3]
  ${log}::error &quot;this is an error&quot;
</pre> <h2>BUGS, IDEAS, FEEDBACK</h2>
<p>This document, and the package it describes, will undoubtedly contain bugs and other problems. Please report such in the category <i>logger</i> of the <i>Tcllib Trackers</i> [http://core.tcl.tk/tcllib/reportlist]. Please also report any ideas for enhancements you may have for either package and/or documentation.</p>
<p>When proposing code changes, please provide <i>unified diffs</i>, i.e the output of <b>diff -u</b>.</p>
<p>Note further that <i>attachments</i> are strongly preferred over inlined patches. Attachments can be made by going to the <b>Edit</b> form of the ticket immediately after its creation, and then using the left-most button in the secondary navigation bar.</p> <h2>KEYWORDS</h2>
<p>appender, logger</p> <h2>CATEGORY</h2>
<p>Programming tools</p> <h2>COPYRIGHT</h2>
<pre>Copyright (c) 2005 Aamer Akhter &lt;aakhter@cisco.com&gt;
</pre>
