---
title: "log4c_appender_types_print(3)"
name: "log4c_appender_types_print"
section: "3"
letter: "l"
url: "/docs/linux/man/3-log4c_appender_types_print/"
description: "appender.h – Implement this interface for your own strategies for printing log statements."
---

<p>appender.h – Implement this interface for your own strategies for printing log statements.</p>
 <h2>SYNOPSIS</h2>
<pre><code>#include &lt;log4c/defs.h&gt;
#include &lt;log4c/layout.h&gt;
#include &lt;stdio.h&gt;</code></pre><h3>Data Structures</h3><p>struct log4c_appender_type log4c appender type class</p><h3>Macros</h3><pre><code>#define log4c_appender_type_define(a_type)</code></pre><h3>Typedefs</h3><pre><code>typedef struct __log4c_appender log4c_appender_t
typedef struct log4c_appender_type log4c_appender_type_t
log4c appender type class</code></pre><h3>Functions</h3><pre><code>const log4c_appender_type_t * log4c_appender_type_get (const char *a_name)
const log4c_appender_type_t * log4c_appender_type_set (const log4c_appender_type_t *a_type)
log4c_appender_t * log4c_appender_get (const char *a_name)
log4c_appender_t * log4c_appender_new (const char *a_name)
void log4c_appender_delete (log4c_appender_t *a_appender)
const char * log4c_appender_get_name (const log4c_appender_t *a_appender)
const log4c_appender_type_t * log4c_appender_get_type (const log4c_appender_t *a_appender)
const log4c_layout_t * log4c_appender_get_layout (const log4c_appender_t *a_appender)
void * log4c_appender_get_udata (const log4c_appender_t *a_appender)
const log4c_appender_type_t * log4c_appender_set_type (log4c_appender_t *a_appender, const log4c_appender_type_t *a_type)
void * log4c_appender_set_udata (log4c_appender_t *a_appender, void *a_udata)
const log4c_layout_t * log4c_appender_set_layout (log4c_appender_t *a_appender, const log4c_layout_t *a_layout)
int log4c_appender_open (log4c_appender_t *a_appender)
int log4c_appender_append (log4c_appender_t *a_appender, log4c_logging_event_t *a_event)
int log4c_appender_close (log4c_appender_t *a_appender)
void log4c_appender_print (const log4c_appender_t *a_appender, FILE *a_stream)
void log4c_appender_types_free (void)
void log4c_appender_types_print (FILE *fp)</code></pre><h2>Detailed Description</h2>
<p>Implement this interface for your own strategies for printing log statements.</p>

<p><b>Todo</b></p>
<p>the appender interface needs a better configuration system depending on the layout type. The udata field is a just a trick.</p> <h2>Macro Definition Documentation</h2> <h3>#define log4c_appender_type_define( a_type)</h3>
<p>Helper macro to define static appender types.</p>

<p><b>Parameters</b></p>
<p><i>a_type</i> the <b>log4c_appender_type_t</b> object to define</p>
<p><b>Warning</b></p>
<p>needs GCC support: otherwise this macro does nothing</p>
<p><b>Deprecated</b></p>
<p>This macro, and the static initialialization of appenders in general, is deprecated. Use rather the <b>log4c_appender_type_set()</b> function to initialize your appenders before calling <b>log4c_init()</b></p> <h2>Typedef Documentation</h2> <h3>typedef struct __log4c_appender <b>log4c_appender_t</b></h3>
<p>log4c appender class</p> <h3>typedef struct <b>log4c_appender_type</b> <b>log4c_appender_type_t</b></h3>
<p>log4c appender type class Attributes description:</p>

<ul> <li>name appender type name</li> <li>open</li> <li>append</li> <li>close</li>
</ul> <h2>Function Documentation</h2> <h3>int log4c_appender_append (<b>log4c_appender_t</b> * this, <b>log4c_logging_event_t</b> * a_event)</h3>
<p>log in appender specific way.</p>

<p><b>Parameters</b></p>
<p><i>a_appender</i> the log4c_appender object
<br/>
<i>a_event</i> the <b>log4c_logging_event_t</b> object to log.</p>
<p><b>Bug</b></p>
<p>is this the right place to open an appender ?</p> <h3>int log4c_appender_close (<b>log4c_appender_t</b> * a_appender)</h3>
<p>closes the appender</p>

<p><b>Parameters</b></p>
<p><i>a_appender</i> the <b>log4c_appender_t</b> object</p>
<p><b>Returns</b></p>
<p>zero if successful, -1 otherwise</p> <h3>void log4c_appender_delete (<b>log4c_appender_t</b> * a_appender)</h3>
<p>Destructor for <b>log4c_appender_t</b>.</p> <h3><b>log4c_appender_t</b> * log4c_appender_get (const char * a_name)</h3>
<p>Get a pointer to an existing appender.</p>

<p><b>Parameters</b></p>
<p><i>a_name</i> the name of the appender to return.</p>
<p><b>Returns</b></p>
<p>a pointer to an existing appender, or NULL if no appender with the specfied name exists.</p> <h3>const <b>log4c_layout_t</b> * log4c_appender_get_layout (const <b>log4c_appender_t</b> * a_appender)</h3>
<p><b>Parameters</b></p>
<p><i>a_appender</i> the <b>log4c_appender_t</b> object</p>
<p><b>Returns</b></p>
<p>the appender layout</p> <h3>const char * log4c_appender_get_name (const <b>log4c_appender_t</b> * a_appender)</h3>
<p><b>Parameters</b></p>
<p><i>a_appender</i> the <b>log4c_appender_t</b> object</p>
<p><b>Returns</b></p>
<p>the appender name</p> <h3>const <b>log4c_appender_type_t</b> * log4c_appender_get_type (const <b>log4c_appender_t</b> * a_appender)</h3>
<p><b>Parameters</b></p>
<p><i>a_appender</i> the <b>log4c_appender_t</b> object</p>
<p><b>Returns</b></p>
<p>the appender operations</p> <h3>void * log4c_appender_get_udata (const <b>log4c_appender_t</b> * a_appender)</h3>
<p><b>Parameters</b></p>
<p><i>a_appender</i> the <b>log4c_appender_t</b> object</p>
<p><b>Returns</b></p>
<p>the appender user data</p> <h3><b>log4c_appender_t</b> * log4c_appender_new (const char * a_name)</h3>
<p>Constructor for <b>log4c_appender_t</b>.</p> <h3>int log4c_appender_open (<b>log4c_appender_t</b> * a_appender)</h3>
<p>opens the appender.</p>

<p><b>Parameters</b></p>
<p><i>a_appender</i> the <b>log4c_appender_t</b> object</p> <h3>void log4c_appender_print (const <b>log4c_appender_t</b> * a_appender, FILE * a_stream)</h3>
<p>prints the appender on a stream</p>

<p><b>Parameters</b></p>
<p><i>a_appender</i> the <b>log4c_appender_t</b> object
<br/>
<i>a_stream</i> the stream</p> <h3>const <b>log4c_layout_t</b> * log4c_appender_set_layout (<b>log4c_appender_t</b> * a_appender, const <b>log4c_layout_t</b> * a_layout)</h3>
<p>sets the appender layout</p>

<p><b>Parameters</b></p>
<p><i>a_appender</i> the <b>log4c_appender_t</b> object
<br/>
<i>a_layout</i> the new appender layout</p>
<p><b>Returns</b></p>
<p>the previous appender layout</p> <h3>const <b>log4c_appender_type_t</b> * log4c_appender_set_type (<b>log4c_appender_t</b> * a_appender, const <b>log4c_appender_type_t</b> * a_type)</h3>
<p>sets the appender type</p>

<p><b>Parameters</b></p>
<p><i>a_appender</i> the <b>log4c_appender_t</b> object
<br/>
<i>a_type</i> the new appender type</p>
<p><b>Returns</b></p>
<p>the previous appender type</p> <h3>void * log4c_appender_set_udata (<b>log4c_appender_t</b> * a_appender, void * a_udata)</h3>
<p>sets the appender user data</p>

<p><b>Parameters</b></p>
<p><i>a_appender</i> the <b>log4c_appender_t</b> object
<br/>
<i>a_udata</i> the new appender user data</p>
<p><b>Returns</b></p>
<p>the previous appender user data</p> <h3>const <b>log4c_appender_type_t</b> * log4c_appender_type_get (const char * a_name)</h3>
<p>Get a pointer to an existing appender type.</p>

<p><b>Parameters</b></p>
<p><i>a_name</i> the name of the appender type to return.</p> <p><b>Returns</b></p>
<p>a pointer to an existing appender type, or NULL if no appender type with the specified name exists.</p> <h3>const <b>log4c_appender_type_t</b> * log4c_appender_type_set (const <b>log4c_appender_type_t</b> * a_type)</h3>
<p>Use this function to register an appender type with log4c. Once this is done you may refer to this type by name both programmatically and in the log4c configuration file.</p>

<p><b>Parameters</b></p>
<p><i>a_type</i> a pointer to the new appender type to set.</p>
<p><b>Returns</b></p>
<p>a pointer to the previous appender type of same name.</p>
<p>Example code fragment:</p>

<pre>const log4c_appender_type_t log4c_appender_type_s13_file = {
  &quot;s13_file&quot;,
  s13_file_open,
  s13_file_append,
  s13_file_close,
};
 
 log4c_appender_type_set(&amp;log4c_appender_type_s13_file);
</pre> <h3>void log4c_appender_types_free (void )</h3>
<p>free all appender types</p> <h3>void log4c_appender_types_print (FILE * fp)</h3>
<p>prints all the current registered appender types on a stream</p>

<p><b>Parameters</b></p>
<p><i>fp</i> the stream</p> <h2>Author</h2>
<p>Generated automatically by Doxygen for log4c from the source code.</p>
