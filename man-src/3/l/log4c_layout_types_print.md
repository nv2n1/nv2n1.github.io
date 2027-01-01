---
title: "log4c_layout_types_print(3)"
name: "log4c_layout_types_print"
section: "3"
letter: "l"
url: "/docs/linux/man/3-log4c_layout_types_print/"
description: "layout.h – Interface for user specific layout format of log4c_logging_event events."
---

<p>layout.h – Interface for user specific layout format of log4c_logging_event events.</p>
 <h2>SYNOPSIS</h2>
<pre><code>#include &lt;log4c/defs.h&gt;
#include &lt;log4c/logging_event.h&gt;
#include &lt;stdio.h&gt;</code></pre><h3>Data Structures</h3><p>struct log4c_layout_type log4c layout type class</p><h3>Macros</h3><pre><code>#define log4c_layout_type_define(a_type)</code></pre><h3>Typedefs</h3><pre><code>typedef struct __log4c_layout log4c_layout_t
typedef struct log4c_layout_type log4c_layout_type_t
log4c layout type class</code></pre><h3>Functions</h3><pre><code>const log4c_layout_type_t * log4c_layout_type_get (const char *a_name)
const log4c_layout_type_t * log4c_layout_type_set (const log4c_layout_type_t *a_type)
log4c_layout_t * log4c_layout_get (const char *a_name)
log4c_layout_t * log4c_layout_new (const char *a_name)
void log4c_layout_delete (log4c_layout_t *a_layout)
const char * log4c_layout_get_name (const log4c_layout_t *a_layout)
const log4c_layout_type_t * log4c_layout_get_type (const log4c_layout_t *a_layout)
const log4c_layout_type_t * log4c_layout_set_type (log4c_layout_t *a_layout, const log4c_layout_type_t *a_type)
void * log4c_layout_get_udata (const log4c_layout_t *a_layout)
void * log4c_layout_set_udata (log4c_layout_t *a_layout, void *a_udata)
const char * log4c_layout_format (const log4c_layout_t *a_layout, const log4c_logging_event_t *a_event)
void log4c_layout_print (const log4c_layout_t *a_layout, FILE *a_stream)
void log4c_layout_types_free (void)
void log4c_layout_types_print (FILE *fp)</code></pre><h2>Detailed Description</h2>
<p>Interface for user specific layout format of log4c_logging_event events.</p>

<p><b>Todo</b></p>
<p>the layout interface needs a better configuration system depending on the layout type. The udata field is a just a trick.</p>
<p><b>Todo</b></p>
<p>a pattern layout would be welcomed !!</p> <h2>Macro Definition Documentation</h2> <h3>#define log4c_layout_type_define( a_type)</h3>
<p>Helper macro to define static layout types.</p>

<p><b>Parameters</b></p>
<p><i>a_type</i> the <b>log4c_layout_type_t</b> object to define</p>
<p><b>Warning</b></p>
<p>needs GCC support: otherwise this macro does nothing</p>
<p><b>Deprecated</b></p>
<p>This macro, and the static initialialization of layouts in general, is deprecated. Use rather the <b>log4c_layout_type_set()</b> function to initialize your appenders before calling <b>log4c_init()</b></p> <h2>Typedef Documentation</h2> <h3>typedef struct __log4c_layout <b>log4c_layout_t</b></h3>
<p>log4c layout class</p> <h3>typedef struct <b>log4c_layout_type</b> <b>log4c_layout_type_t</b></h3>
<p>log4c layout type class Attributes description:</p>

<ul> <li>name layout type name</li> <li>format</li>
</ul> <h2>Function Documentation</h2> <h3>void log4c_layout_delete (<b>log4c_layout_t</b> * a_layout)</h3>
<p>Destructor for layout.</p> <h3>const char * log4c_layout_format (const <b>log4c_layout_t</b> * a_layout, const <b>log4c_logging_event_t</b> * a_event)</h3>
<p>format a log4c_logging_event events to a string.</p>

<p><b>Parameters</b></p>
<p><i>a_layout</i> the <b>log4c_layout_t</b> object
<br/>
<i>a_event</i> a logging_event_t object</p>
<p><b>Returns</b></p>
<p>an appendable string.</p> <h3><b>log4c_layout_t</b> * log4c_layout_get (const char * a_name)</h3>
<p>Get a pointer to an existing layout.</p>

<p><b>Parameters</b></p>
<p><i>a_name</i> the name of the layout to return.</p>
<p><b>Returns</b></p>
<p>a pointer to an existing layout, or NULL if no layout with the specfied name exists.</p> <h3>const char * log4c_layout_get_name (const <b>log4c_layout_t</b> * a_layout)</h3>
<p><b>Parameters</b></p>
<p><i>a_layout</i> the <b>log4c_layout_t</b> object</p>
<p><b>Returns</b></p>
<p>the layout name</p> <h3>const <b>log4c_layout_type_t</b> * log4c_layout_get_type (const <b>log4c_layout_t</b> * a_layout)</h3>
<p><b>Parameters</b></p>
<p><i>a_layout</i> the <b>log4c_layout_t</b> object</p>
<p><b>Returns</b></p>
<p>a <b>log4c_layout_type_t</b> object</p> <h3>void * log4c_layout_get_udata (const <b>log4c_layout_t</b> * a_layout)</h3>
<p><b>Parameters</b></p>
<p><i>a_layout</i> the <b>log4c_layout_t</b> object</p>
<p><b>Returns</b></p>
<p>the layout user data</p> <h3><b>log4c_layout_t</b> * log4c_layout_new (const char * a_name)</h3>
<p>Constructor for layout.</p> <h3>void log4c_layout_print (const <b>log4c_layout_t</b> * a_layout, FILE * a_stream)</h3>
<p>prints the layout on a stream</p>
<p><b>Parameters</b></p>
<p><i>a_layout</i> the <b>log4c_layout_t</b> object
<br/>
<i>a_stream</i> the stream</p> <h3>const <b>log4c_layout_type_t</b> * log4c_layout_set_type (<b>log4c_layout_t</b> * a_layout, const <b>log4c_layout_type_t</b> * a_type)</h3>
<p>sets the layout type</p>

<p><b>Parameters</b></p>
<p><i>a_layout</i> the <b>log4c_layout_t</b> object
<br/>
<i>a_type</i> the new layout type</p>
<p><b>Returns</b></p>
<p>the previous layout type</p> <h3>void * log4c_layout_set_udata (<b>log4c_layout_t</b> * a_layout, void * a_udata)</h3>
<p>sets the layout user data</p>

<p><b>Parameters</b></p>
<p><i>a_layout</i> the <b>log4c_layout_t</b> object
<br/>
<i>a_udata</i> the new layout user data</p>
<p><b>Returns</b></p>
<p>the previous layout user data</p> <h3>const <b>log4c_layout_type_t</b> * log4c_layout_type_get (const char * a_name)</h3>
<p>Get a pointer to an existing layout type.</p>

<p><b>Parameters</b></p>
<p><i>a_name</i> the name of the layout type to return.</p> <p><b>Returns</b></p>
<p>a pointer to an existing layout type, or NULL if no layout type with the specified name exists.</p> <h3>const <b>log4c_layout_type_t</b> * log4c_layout_type_set (const <b>log4c_layout_type_t</b> * a_type)</h3>
<p>Use this function to register a layout type with log4c. Once this is done you may refer to this type by name both programatically and in the log4c configuration file.</p>

<p><b>Parameters</b></p>
<p><i>a_type</i> a pointer to the new layout type to set.</p>
<p><b>Returns</b></p>
<p>a pointer to the previous layout type of same name.</p>
<p>Example code fragment:</p>

<pre>const log4c_layout_type_t log4c_layout_type_xml = {
   &quot;s13_xml&quot;,
   xml_format,
};
 
log4c_layout_type_set(&amp;log4c_layout_type_xml);
</pre> <h3>void log4c_layout_types_free (void )</h3>
<p>free all layout types</p> <h3>void log4c_layout_types_print (FILE * fp)</h3>
<p>prints all the current registered layout types on a stream</p>

<p><b>Parameters</b></p>
<p><i>fp</i> the stream</p> <h2>Author</h2>
<p>Generated automatically by Doxygen for log4c from the source code.</p>
