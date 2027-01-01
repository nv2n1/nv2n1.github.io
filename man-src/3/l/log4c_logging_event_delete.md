---
title: "log4c_logging_event_delete(3)"
name: "log4c_logging_event_delete"
section: "3"
letter: "l"
url: "/docs/linux/man/3-log4c_logging_event_delete/"
description: "logging_event.h – the internal representation of logging events."
---

<p>logging_event.h – the internal representation of logging events.</p>
 <h2>SYNOPSIS</h2>
<pre><code>#include &lt;log4c/defs.h&gt;
#include &lt;log4c/buffer.h&gt;
#include &lt;log4c/location_info.h&gt;
#include &lt;sys/time.h&gt;</code></pre><h3>Data Structures</h3><p>struct log4c_logging_event_t logging event object</p><h3>Functions</h3><pre><code>log4c_logging_event_t * log4c_logging_event_new (const char *a_category, int a_priority, const char *a_message)
void log4c_logging_event_delete (log4c_logging_event_t *a_event)</code></pre><h2>Detailed Description</h2>
<p>the internal representation of logging events.</p>
<p>When a affirmative logging decision is made a log4c_logging_event instance is created. This instance is passed around the different log4c components.</p> <h2>Function Documentation</h2> <h3>void log4c_logging_event_delete (<b>log4c_logging_event_t</b> * a_event)</h3>
<p>Destructor for a logging event.</p>
<p><b>Parameters</b></p>
<p><i>a_event</i> the logging event object</p> <h3><b>log4c_logging_event_t</b> * log4c_logging_event_new (const char * a_category, int a_priority, const char * a_message)</h3>
<p>Constructor for a logging event.</p>

<p><b>Parameters</b></p>
<p><i>a_category</i> the category name
<br/>
<i>a_priority</i> the category initial priority
<br/>
<i>a_message</i> the message of this event</p>
<p><b>Todo</b></p>
<p>need to handle multi-threading (NDC)</p> <h2>Author</h2>
<p>Generated automatically by Doxygen for log4c from the source code.</p>
