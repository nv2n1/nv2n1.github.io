---
title: "log4c_LOG4C_PRIORITY_UNKNOWN(3)"
name: "log4c_log4c_priority_unknown"
section: "3"
letter: "l"
url: "/docs/linux/man/3-log4c_log4c_priority_unknown/"
description: "priority.h – The priority class provides importance levels with which one can categorize log messages."
---

<p>priority.h – The priority class provides importance levels with which one can categorize log messages.</p>
 <h2>SYNOPSIS</h2>
<pre><code>#include &lt;log4c/defs.h&gt;</code></pre><h3>Enumerations</h3><p>enum log4c_priority_level_t { LOG4C_PRIORITY_FATAL = 000, LOG4C_PRIORITY_ALERT = 100, LOG4C_PRIORITY_CRIT = 200, LOG4C_PRIORITY_ERROR = 300, LOG4C_PRIORITY_WARN = 400, LOG4C_PRIORITY_NOTICE = 500, LOG4C_PRIORITY_INFO = 600, LOG4C_PRIORITY_DEBUG = 700, LOG4C_PRIORITY_TRACE = 800, LOG4C_PRIORITY_NOTSET = 900, LOG4C_PRIORITY_UNKNOWN = 1000 }</p><h3>Functions</h3><pre><code>const char * log4c_priority_to_string (int a_priority)
int log4c_priority_to_int (const char *a_priority_name)</code></pre><h2>Detailed Description</h2>
<p>The priority class provides importance levels with which one can categorize log messages.</p>

 <h2>Enumeration Type Documentation</h2> <h3>enum <b>log4c_priority_level_t</b></h3>
<p>Predefined Levels of priorities. These correspond to the priority levels used by <a href="/docs/linux/man/3-syslog/">syslog</a>(3).</p>
<p><b>Enumerator</b> <br/>
</p>
<dl> 
<dt><b><i>LOG4C_PRIORITY_FATAL </i></b></dt> 
<dd>fatal</dd> 
<dt><b><i>LOG4C_PRIORITY_ALERT </i></b></dt> 
<dd>alert</dd> 
<dt><b><i>LOG4C_PRIORITY_CRIT </i></b></dt> 
<dd>crit</dd> 
<dt><b><i>LOG4C_PRIORITY_ERROR </i></b></dt> 
<dd>error</dd> 
<dt><b><i>LOG4C_PRIORITY_WARN </i></b></dt> 
<dd>warn</dd> 
<dt><b><i>LOG4C_PRIORITY_NOTICE </i></b></dt> 
<dd>notice</dd> 
<dt><b><i>LOG4C_PRIORITY_INFO </i></b></dt> 
<dd>info</dd> 
<dt><b><i>LOG4C_PRIORITY_DEBUG </i></b></dt> 
<dd>debug</dd> 
<dt><b><i>LOG4C_PRIORITY_TRACE </i></b></dt> 
<dd>trace</dd> 
<dt><b><i>LOG4C_PRIORITY_NOTSET </i></b></dt> 
<dd>notset</dd> 
<dt><b><i>LOG4C_PRIORITY_UNKNOWN </i></b></dt> 
<dd>unknown</dd>
</dl> <h2>Function Documentation</h2> <h3>int log4c_priority_to_int (const char * a_priority_name)</h3>
<p><b>Parameters</b></p>
<p><i>a_priority_name</i> a priority string name.</p>
<p><b>Returns</b></p>
<p>the given numeric value of the priority.</p>
<p>References <b>LOG4C_PRIORITY_UNKNOWN</b>.</p> <h3>const char * log4c_priority_to_string (int a_priority)</h3>
<p><b>Parameters</b></p>
<p><i>a_priority</i> a numeric value of the priority.</p>
<p><b>Returns</b></p>
<p>the given priority string name.</p> <h2>Author</h2>
<p>Generated automatically by Doxygen for log4c from the source code.</p>
