---
title: "loggerAppender(3)"
name: "loggerappender"
section: "3"
letter: "l"
url: "/docs/linux/man/3-loggerappender/"
description: "logger::appender – Collection of predefined appenders for logger"
---

<p>logger::appender – Collection of predefined appenders for logger</p> <h2>SYNOPSIS</h2>
<p>package require Tcl 8.5 9</p><p>package require logger::appender ?1.4?</p><p>::logger::appender::console -level level -service service ?options...?</p><p>::logger::appender::colorConsole -level level -service service ?options...?</p><pre><code></code></pre><h2>DESCRIPTION</h2>
<p>This package provides a predefined set of logger templates.</p>
<dl> 
<dt><b>::logger::appender::console</b> <b>-level</b> <i>level</i> <b>-service</b> <i>service</i> ?<i>options</i>...?</dt> 

</dl> <dl> 
<dt><b>-level</b> level</dt> 
<dd>Name of the level to fill in as &quot;priority&quot; in the log procedure.</dd> 
<dt><b>-service</b> service</dt> 
<dd>Name of the service to fill in as &quot;category&quot; in the log procedure.</dd> 
<dt><b>-appenderArgs</b> appenderArgs</dt> 
<dd>Any additional arguments for the log procedure in list form</dd> 
<dt><b>-conversionPattern</b> conversionPattern</dt> 
<dd>The log pattern to use (see <b>logger::utils::createLogProc</b> for the allowed substitutions).</dd> 
<dt><b>-procName</b> procName</dt> 
<dd>Explicitly set the name of the created procedure.</dd> 
<dt><b>-procNameVar</b> procNameVar</dt> 
<dd>Name of the variable to set in the calling context. This variable will contain the name of the procedure.</dd>
</dl> <dl> 
<dt><b>::logger::appender::colorConsole</b> <b>-level</b> <i>level</i> <b>-service</b> <i>service</i> ?<i>options</i>...?</dt> 
<dd>See <b>::logger::appender::colorConsole</b> for a description of the applicable options.</dd>
</dl> <h2>BUGS, IDEAS, FEEDBACK</h2>
<p>This document, and the package it describes, will undoubtedly contain bugs and other problems. Please report such in the category <i>logger</i> of the <i>Tcllib Trackers</i> [http://core.tcl.tk/tcllib/reportlist]. Please also report any ideas for enhancements you may have for either package and/or documentation.</p>
<p>When proposing code changes, please provide <i>unified diffs</i>, i.e the output of <b>diff -u</b>.</p>
<p>Note further that <i>attachments</i> are strongly preferred over inlined patches. Attachments can be made by going to the <b>Edit</b> form of the ticket immediately after its creation, and then using the left-most button in the secondary navigation bar.</p> <h2>KEYWORDS</h2>
<p>appender, logger</p> <h2>CATEGORY</h2>
<p>Programming tools</p> <h2>COPYRIGHT</h2>
<pre>Copyright (c) 2005 Aamer Akhter &lt;aakhter@cisco.com&gt;
</pre>
