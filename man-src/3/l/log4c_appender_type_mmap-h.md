---
title: "log4c_appender_type_mmap.h(3)"
name: "log4c_appender_type_mmap-h"
section: "3"
letter: "l"
url: "/docs/linux/man/3-log4c_appender_type_mmap-h/"
description: "appender_type_mmap.h – Log4c mmap(2) appender interface."
---

<p>appender_type_mmap.h – Log4c <a href="/docs/linux/man/2-mmap/">mmap</a>(2) appender interface.</p>
 <h2>SYNOPSIS</h2>
<pre><code>#include &lt;log4c/defs.h&gt;
#include &lt;log4c/appender.h&gt;</code></pre><h3>Variables</h3><p>__LOG4C_BEGIN_DECLS const log4c_appender_type_t log4c_appender_type_mmap</p><h2>Detailed Description</h2>
<p>Log4c <a href="/docs/linux/man/2-mmap/">mmap</a>(2) appender interface.</p>
<p>The mmap appender uses a fixed length memory mapped file for logging. The appender's name is used as the file name which will be opened and mapped to memory at first use. The memory mapped file is then used as a rotating buffer in which logging events are written.</p>

<p>The following examples shows how to define and use mmap appenders.</p>

<pre>log4c_appender_t* myappender;
myappender = log4c_appender_get(&quot;myfile.log&quot;);
log4c_appender_set_type(myappender, &amp;log4c_appender_type_mmap);</pre>
<p><b>Warning</b></p>
<p>the file is not created at first use. It should already exist and have a reasonable size, a mutilple of a page size.</p> <h2>Variable Documentation</h2> <h3>__LOG4C_BEGIN_DECLS const <b>log4c_appender_type_t</b> log4c_appender_type_mmap [extern]</h3>
<p>Mmap appender type definition.</p>

<p>This should be used as a parameter to the log4c_appender_set_type() routine to set the type of the appender.</p> <h2>Author</h2>
<p>Generated automatically by Doxygen for log4c from the source code.</p>
