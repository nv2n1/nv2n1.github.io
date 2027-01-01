---
title: "log4c_appender_type_stream.h(3)"
name: "log4c_appender_type_stream-h"
section: "3"
letter: "l"
url: "/docs/linux/man/3-log4c_appender_type_stream-h/"
description: "appender_type_stream.h – Log4c stream appender interface."
---

<p>appender_type_stream.h – Log4c stream appender interface.</p>
 <h2>SYNOPSIS</h2>
<pre><code>#include &lt;log4c/defs.h&gt;
#include &lt;log4c/appender.h&gt;</code></pre><h3>Variables</h3><p>__LOG4C_BEGIN_DECLS const log4c_appender_type_t log4c_appender_type_stream</p><h2>Detailed Description</h2>
<p>Log4c stream appender interface.</p>
<p>The stream appender uses a file handle FILE* for logging. The appender's name is used as the file name which will be opened at first log. An appender can also be associated to an opened file handle using the log4c_appender_set_udata() method to update the appender user data field. In this last case, the appender name has no meaning. 2 default stream appenders are defined: &quot;stdout&quot; and &quot;stderr&quot;.</p>

<p>The following examples shows how to define and use stream appenders.</p>

<dl> 
<dt>•</dt> 
<dd>the simple way</dd>
</dl>

<pre>log4c_appender_t* myappender;
myappender = log4c_appender_get(&quot;myfile.log&quot;);
log4c_appender_set_type(myappender, &amp;log4c_appender_type_stream);
</pre>

<dl> 
<dt>•</dt> 
<dd>the sophisticated way</dd>
</dl>

<pre>log4c_appender_t* myappender;
myappender = log4c_appender_get(&quot;myappender&quot;);
   
log4c_appender_set_type(myappender, &amp;log4c_appender_type_stream);
log4c_appender_set_udata(myappender, fopen(&quot;myfile.log&quot;, &quot;w&quot;));
</pre> <h2>Variable Documentation</h2> <h3>__LOG4C_BEGIN_DECLS const <b>log4c_appender_type_t</b> log4c_appender_type_stream [extern]</h3>
<p>Stream appender type definition.</p>

<p>This should be used as a parameter to the log4c_appender_set_type() routine to set the type of the appender.</p> <h2>Author</h2>
<p>Generated automatically by Doxygen for log4c from the source code.</p>
