---
title: "log4c_appender_type_syslog.h(3)"
name: "log4c_appender_type_syslog-h"
section: "3"
letter: "l"
url: "/docs/linux/man/3-log4c_appender_type_syslog-h/"
description: "appender_type_syslog.h – Log4c syslog(3) appender interface."
---

<p>appender_type_syslog.h – Log4c <a href="/docs/linux/man/3-syslog/">syslog</a>(3) appender interface.</p>
 <h2>SYNOPSIS</h2>
<pre><code>#include &lt;log4c/defs.h&gt;
#include &lt;log4c/appender.h&gt;</code></pre><h3>Variables</h3><p>__LOG4C_BEGIN_DECLS const log4c_appender_type_t log4c_appender_type_syslog</p><h2>Detailed Description</h2>
<p>Log4c <a href="/docs/linux/man/3-syslog/">syslog</a>(3) appender interface.</p>
<p>The syslog appender uses the <a href="/docs/linux/man/3-syslog/">syslog</a>(3) interface for logging. The log4c priorities are mapped to the syslog priorities and the appender name is used as a syslog identifier. 1 default syslog appender is defined: &quot;syslog&quot;.</p>

<p>The following examples shows how to define and use syslog appenders.</p>

<pre>log4c_appender_t* myappender;
myappender = log4c_appender_get(&quot;myappender&quot;);
log4c_appender_set_type(myappender, &amp;log4c_appender_type_syslog);</pre> <h2>Variable Documentation</h2> <h3>__LOG4C_BEGIN_DECLS const <b>log4c_appender_type_t</b> log4c_appender_type_syslog [extern]</h3>
<p>Syslog appender type definition.</p>

<p>This should be used as a parameter to the log4c_appender_set_type() routine to set the type of the appender.</p> <h2>Author</h2>
<p>Generated automatically by Doxygen for log4c from the source code.</p>
