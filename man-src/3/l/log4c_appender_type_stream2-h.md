---
title: "log4c_appender_type_stream2.h(3)"
name: "log4c_appender_type_stream2-h"
section: "3"
letter: "l"
url: "/docs/linux/man/3-log4c_appender_type_stream2-h/"
description: "appender_type_stream2.h – Log4c stream2 appender interface."
---

<p>appender_type_stream2.h – Log4c stream2 appender interface.</p>
 <h2>SYNOPSIS</h2>
<pre><code>#include &lt;log4c/defs.h&gt;
#include &lt;log4c/appender.h&gt;</code></pre><h3>Functions</h3><pre><code>void log4c_stream2_set_fp (log4c_appender_t *a_this, FILE *fp)
FILE * log4c_stream2_get_fp (log4c_appender_t *a_this)
void log4c_stream2_set_flags (log4c_appender_t *a_this, int flags)
int log4c_stream2_get_flags (log4c_appender_t *a_this)</code></pre><h3>Variables</h3><p>__LOG4C_BEGIN_DECLS const log4c_appender_type_t log4c_appender_type_stream2</p><h2>Detailed Description</h2>
<p>Log4c stream2 appender interface.</p>
<p>The stream2 appender uses a file handle FILE* for logging. It can be used with stdout, stderr or a normal file. It is pretty primitive as it does not do file rotation, or have a maximum configurable file size etc. It improves on the stream appender in a few ways that make it a better starting point for new stream based appenders.</p>

<p>It enhances the stream appender by allowing the default file pointer to be used in buffered or unbuffered mode. Also when you set the file pointer stream2 will not attempt to close it on exit which avoids it fighting with the owner of the file pointer. stream2 is configured via setter functions--the udata is not exposed directly. This means that new options (eg. configure the open mode ) could be added to stream2 while maintaining backward compatability.</p>

<p>The appender can be used with default values, for example as follows:</p>

<pre>log4c_appender_t* myappender;
myappender = log4c_appender_get(&quot;/var/logs/mylog.log&quot;);
log4c_appender_set_type(myappender,log4c_appender_type_get(&quot;stream2&quot;));</pre>
<p>In this case the appender will be configured automatically with default values:</p>
<ul> <li>the filename is the same as the name of the appender, &quot;/var/logs/mymlog.log&quot;</li> <li>the file is opened in &quot;w+&quot; mode</li> <li>the default system buffer is used (cf; setbuf() ) in buffered mode</li>
</ul>
<p>The stream2 appender can be configured by passing it a file pointer to use. In this case you manage the file pointer yourself--open, option setting, closing. If you set the file pointer log4c will not close the file on exiting--you must do this:</p>

<pre>log4c_appender_t* myappender;
FILE * fp = fopen(&quot;myfile.log&quot;, &quot;w&quot;);
myappender = log4c_appender_get(&quot;myappender&quot;);
log4c_appender_set_type(myappender, log4c_appender_type_get(&quot;stream2&quot;));
log4c_stream2_set_fp(stream2_appender,myfp);</pre>
<p>The default file pointer can be configured to use unbuffered mode. Buffered mode is typically 25%-50% faster than unbuffered mode but unbuffered mode is useful if your preference is for a more synchronized log file:</p>

<pre> log4c_appender_t* myappender;
myappender = log4c_appender_get(&quot;/var/logs/mylog.log&quot;);
log4c_appender_set_type(myappender,log4c_appender_type_get(&quot;stream2&quot;));
log4c_stream2_set_flags(myappender, LOG4C_STREAM2_UNBUFFERED);</pre> <h2>Function Documentation</h2> <h3>int log4c_stream2_get_flags (<b>log4c_appender_t</b> * a_this)</h3>
<p>Get the flags for this appender.</p>
<p><b>Parameters</b></p>
<p><i>this</i> a pointer to the appender</p>
<p><b>Returns</b></p>
<p>the flags for this appender. returns -1 if there was a problem.</p> <h3>FILE * log4c_stream2_get_fp (<b>log4c_appender_t</b> * a_this)</h3>
<p>Get the file pointer for this appender.</p>
<p><b>Parameters</b></p>
<p><i>this</i> a pointer to the appender</p>
<p><b>Returns</b></p>
<p>the file pointer for this appender. If there's a problem returns NULL.</p> <h3>void log4c_stream2_set_flags (<b>log4c_appender_t</b> * a_this, int flags)</h3>
<p>Set the flags for this appender.</p>
<p><b>Parameters</b></p>
<p><i>this</i> a pointer to the appender
<br/>
<i>flags</i> ar teh flags to set. These will overwrite the existing flags. Currently supported flags: LOG4C_STREAM2_UNBUFFERED</p> <h3>void log4c_stream2_set_fp (<b>log4c_appender_t</b> * a_this, FILE * fp)</h3>
<p>Set the file pointer for this appender.</p>
<p><b>Parameters</b></p>
<p><i>this</i> a pointer to the appender
<br/>
<i>fp</i> the file pointer this appender will use. The caller is responsible for managing the file pointer (open, option setting, closing).</p> <h2>Variable Documentation</h2> <h3>__LOG4C_BEGIN_DECLS const <b>log4c_appender_type_t</b> log4c_appender_type_stream2</h3>
<p>Stream2 appender type definition.</p>

<p>This should be used as a parameter to the log4c_appender_set_type() routine to set the type of the appender.</p> <h2>Author</h2>
<p>Generated automatically by Doxygen for log4c from the source code.</p>
