---
title: "log4c_category_is_priority_enabled(3)"
name: "log4c_category_is_priority_enabled"
section: "3"
letter: "l"
url: "/docs/linux/man/3-log4c_category_is_priority_enabled/"
description: "category.h – central class in the log4c package."
---

<p>category.h – central class in the log4c package.</p>
 <h2>SYNOPSIS</h2>
<pre><code>#include &lt;stdio.h&gt;
#include &lt;stdarg.h&gt;
#include &lt;log4c/defs.h&gt;
#include &lt;log4c/priority.h&gt;
#include &lt;log4c/location_info.h&gt;</code></pre><h3>Macros</h3><pre><code>#define log4c_category_define(a_category, a_name)</code></pre><h3>Typedefs</h3><pre><code>typedef struct __log4c_category log4c_category_t</code></pre><h3>Functions</h3><pre><code>log4c_category_t * log4c_category_get (const char *a_name)
int log4c_category_list (log4c_category_t **a_cats, int a_ncats)
log4c_category_t * log4c_category_new (const char *a_name)
void log4c_category_delete (log4c_category_t *a_category)
const char * log4c_category_get_name (const log4c_category_t *a_category)
const struct __log4c_appender * log4c_category_get_appender (const log4c_category_t *a_category)
int log4c_category_get_additivity (const log4c_category_t *a_category)
int log4c_category_get_priority (const log4c_category_t *a_category)
int log4c_category_get_chainedpriority (const log4c_category_t *a_category)
const struct __log4c_appender * log4c_category_set_appender (log4c_category_t *a_category, struct __log4c_appender *a_appender)
int log4c_category_set_priority (log4c_category_t *a_category, int a_priority)
int log4c_category_set_additivity (log4c_category_t *a_category, int a_additivity)
void log4c_category_print (const log4c_category_t *a_category, FILE *a_stream)
static int log4c_category_is_priority_enabled (const log4c_category_t *a_category, int a_priority)
static int log4c_category_is_fatal_enabled (const log4c_category_t *a_category)
static int log4c_category_is_alert_enabled (const log4c_category_t *a_category)
static int log4c_category_is_crit_enabled (const log4c_category_t *a_category)
static int log4c_category_is_error_enabled (const log4c_category_t *a_category)
static int log4c_category_is_warn_enabled (const log4c_category_t *a_category)
static int log4c_category_is_notice_enabled (const log4c_category_t *a_category)
static int log4c_category_is_info_enabled (const log4c_category_t *a_category)
static int log4c_category_is_debug_enabled (const log4c_category_t *a_category)
static int log4c_category_is_trace_enabled (const log4c_category_t *a_category)
static LOG4C_INLINE void log4c_category_log (const log4c_category_t *a_category, int a_priority, const char *a_format,...)
static LOG4C_INLINE void log4c_category_log_locinfo (const log4c_category_t *a_category, const log4c_location_info_t *a_locinfo, int a_priority, const char *a_format,...)
static LOG4C_INLINE void log4c_category_fatal (const log4c_category_t *a_category, const char *a_format,...)
static LOG4C_INLINE void log4c_category_alert (const log4c_category_t *a_category, const char *a_format,...)
static LOG4C_INLINE void log4c_category_crit (const log4c_category_t *a_category, const char *a_format,...)
static LOG4C_INLINE void log4c_category_error (const log4c_category_t *a_category, const char *a_format,...)
static LOG4C_INLINE void log4c_category_warn (const log4c_category_t *a_category, const char *a_format,...)
static LOG4C_INLINE void log4c_category_notice (const log4c_category_t *a_category, const char *a_format,...)
static LOG4C_INLINE void log4c_category_info (const log4c_category_t *a_category, const char *a_format,...)
static LOG4C_INLINE void log4c_category_debug (const log4c_category_t *a_category, const char *a_format,...)
static LOG4C_INLINE void __log4c_category_trace (const log4c_category_t *a_category, const char *a_format,...)</code></pre><h2>Detailed Description</h2>
<p>central class in the log4c package.</p>
<p>One of the distintive features of log4j (and hence log4c) are hierarchical categories and their evaluation.</p> <h2>Macro Definition Documentation</h2> <h3>#define log4c_category_define( a_category, a_name)</h3>
<p>Helper macro to define static categories.</p>

<p><b>Parameters</b></p>
<p><i>a_category</i> the <b>log4c_category_t</b> pointer name
<br/>
<i>a_name</i> the category name</p> <h2>Typedef Documentation</h2> <h3>typedef struct __log4c_category <b>log4c_category_t</b></h3>
<p>log4c category class</p> <h2>Function Documentation</h2> <h3>LOG4C_INLINE void __log4c_category_trace (const <b>log4c_category_t</b> * a_category, const char * a_format, ...) [static]</h3>
<p>Log a message with trace priority.</p>
<p><b>Parameters</b></p>
<p><i>a_category</i> the <b>log4c_category_t</b> object
<br/>
<i>a_format</i> Format specifier for the string to write in the log file.
<br/>
<i>...</i> The arguments for a_format</p>
<p>References <b>__log4c_category_trace()</b>, <b>log4c_category_is_priority_enabled()</b>, and <b>LOG4C_PRIORITY_TRACE</b>.</p> <h3>LOG4C_INLINE void log4c_category_alert (const <b>log4c_category_t</b> * a_category, const char * a_format, ...) [static]</h3>
<p>Log a message with alert priority.</p>
<p><b>Parameters</b></p>
<p><i>a_category</i> the <b>log4c_category_t</b> object
<br/>
<i>a_format</i> Format specifier for the string to write in the log file.
<br/>
<i>...</i> The arguments for a_format</p>
<p>References <b>log4c_category_alert()</b>, <b>log4c_category_is_priority_enabled()</b>, and <b>LOG4C_PRIORITY_ALERT</b>.</p> <h3>LOG4C_INLINE void log4c_category_crit (const <b>log4c_category_t</b> * a_category, const char * a_format, ...) [static]</h3>
<p>Log a message with crit priority.</p>
<p><b>Parameters</b></p>
<p><i>a_category</i> the <b>log4c_category_t</b> object
<br/>
<i>a_format</i> Format specifier for the string to write in the log file.
<br/>
<i>...</i> The arguments for a_format</p>
<p>References <b>log4c_category_crit()</b>, <b>log4c_category_is_priority_enabled()</b>, and <b>LOG4C_PRIORITY_CRIT</b>.</p> <h3>LOG4C_INLINE void log4c_category_debug (const <b>log4c_category_t</b> * a_category, const char * a_format, ...) [static]</h3>
<p>Log a message with debug priority.</p>
<p><b>Parameters</b></p>
<p><i>a_category</i> the <b>log4c_category_t</b> object
<br/>
<i>a_format</i> Format specifier for the string to write in the log file.
<br/>
<i>...</i> The arguments for a_format</p>
<p>References <b>log4c_category_debug()</b>, <b>log4c_category_is_priority_enabled()</b>, and <b>LOG4C_PRIORITY_DEBUG</b>.</p> <h3>void log4c_category_delete (<b>log4c_category_t</b> * a_category)</h3>
<p>Destructor for a <b>log4c_category_t</b>.</p>

<p><b>Parameters</b></p>
<p><i>a_category</i> the <b>log4c_category_t</b> object</p> <h3>LOG4C_INLINE void log4c_category_error (const <b>log4c_category_t</b> * a_category, const char * a_format, ...) [static]</h3>
<p>Log a message with error priority.</p>
<p><b>Parameters</b></p>
<p><i>a_category</i> the <b>log4c_category_t</b> object
<br/>
<i>a_format</i> Format specifier for the string to write in the log file.
<br/>
<i>...</i> The arguments for a_format</p>
<p>References <b>log4c_category_error()</b>, <b>log4c_category_is_priority_enabled()</b>, and <b>LOG4C_PRIORITY_ERROR</b>.</p> <h3>LOG4C_INLINE void log4c_category_fatal (const <b>log4c_category_t</b> * a_category, const char * a_format, ...) [static]</h3>
<p>Log a message with fatal priority.</p>
<p><b>Parameters</b></p>
<p><i>a_category</i> the <b>log4c_category_t</b> object
<br/>
<i>a_format</i> Format specifier for the string to write in the log file.
<br/>
<i>...</i> The arguments for a_format</p>
<p>References <b>log4c_category_fatal()</b>, <b>log4c_category_is_priority_enabled()</b>, and <b>LOG4C_PRIORITY_FATAL</b>.</p> <h3><b>log4c_category_t</b> * log4c_category_get (const char * a_name)</h3>
<p>Instantiate a <b>log4c_category_t</b> with name <i>name</i>. This method does not set priority of the category which is by default LOG4C_PRIORITY_NOTSET.</p>

<p><b>Parameters</b></p>
<p><i>a_name</i> The name of the category to retrieve.</p>
<p><b>Bug</b></p>
<p>the root category name should be &quot;&quot; not &quot;root&quot;. *</p> <h3>int log4c_category_get_additivity (const <b>log4c_category_t</b> * a_category)</h3>
<p>Get the additivity flag for this <b>log4c_category_t</b>..</p>

<p><b>Parameters</b></p>
<p><i>a_category</i> the <b>log4c_category_t</b> object</p>
<p><b>Returns</b></p>
<p>the category additivity</p> <h3>const struct __log4c_appender * log4c_category_get_appender (const <b>log4c_category_t</b> * a_category)</h3>
<p>Returns the Appender for this <b>log4c_category_t</b>, or NULL if no Appender has been set.</p>
<p><b>Parameters</b></p>
<p><i>a_category</i> the <b>log4c_category_t</b> object</p>
<p><b>Returns</b></p>
<p>The Appender.</p> <h3>int log4c_category_get_chainedpriority (const <b>log4c_category_t</b> * a_category)</h3>
<p>Starting from this category, search the category hierarchy for a set priority and return it. Otherwise, return the priority of the root category.</p>

<p><b>Parameters</b></p>
<p><i>a_category</i> the <b>log4c_category_t</b> object</p>
<p><b>Todo</b></p>
<p>the <b>log4c_category_t</b> is designed so that this method executes as quickly as possible. It could even be faster if the set priority was propagated through the children hierarchy of a category.</p>
<p>References <b>LOG4C_PRIORITY_NOTSET</b>, and <b>LOG4C_PRIORITY_UNKNOWN</b>.</p> <h3>const char * log4c_category_get_name (const <b>log4c_category_t</b> * a_category)</h3>
<p>Return the category name.</p>
<p><b>Parameters</b></p>
<p><i>a_category</i> the <b>log4c_category_t</b> object</p>
<p><b>Returns</b></p>
<p>the category name.</p> <h3>int log4c_category_get_priority (const <b>log4c_category_t</b> * a_category)</h3>
<p>Returns the assigned Priority, if any, for this <b>log4c_category_t</b>.</p>
<p><b>Parameters</b></p>
<p><i>a_category</i> the <b>log4c_category_t</b> object</p>
<p><b>Returns</b></p>
<p>Priority - the assigned Priority, can be LOG4C_PRIORITY_NOTSET</p>
<p>References <b>LOG4C_PRIORITY_UNKNOWN</b>.</p> <h3>LOG4C_INLINE void log4c_category_info (const <b>log4c_category_t</b> * a_category, const char * a_format, ...) [static]</h3>
<p>Log a message with info priority.</p>
<p><b>Parameters</b></p>
<p><i>a_category</i> the <b>log4c_category_t</b> object
<br/>
<i>a_format</i> Format specifier for the string to write in the log file.
<br/>
<i>...</i> The arguments for a_format</p>
<p>References <b>log4c_category_info()</b>, <b>log4c_category_is_priority_enabled()</b>, and <b>LOG4C_PRIORITY_INFO</b>.</p> <h3>int log4c_category_is_alert_enabled (const <b>log4c_category_t</b> * a_category) [inline], [static]</h3>
<p>Return true if the category will log messages with priority LOG4C_PRIORITY_ALERT.</p>

<p><b>Parameters</b></p>
<p><i>a_category</i> the <b>log4c_category_t</b> object</p>
<p><b>Returns</b></p>
<p>Whether the category will log.</p>
<p>References <b>log4c_category_is_priority_enabled()</b>, and <b>LOG4C_PRIORITY_ALERT</b>.</p> <h3>int log4c_category_is_crit_enabled (const <b>log4c_category_t</b> * a_category) [inline], [static]</h3>
<p>Return true if the category will log messages with priority LOG4C_PRIORITY_CRIT.</p>

<p><b>Parameters</b></p>
<p><i>a_category</i> the <b>log4c_category_t</b> object</p>
<p><b>Returns</b></p>
<p>Whether the category will log.</p>
<p>References <b>log4c_category_is_priority_enabled()</b>, and <b>LOG4C_PRIORITY_CRIT</b>.</p> <h3>int log4c_category_is_debug_enabled (const <b>log4c_category_t</b> * a_category) [inline], [static]</h3>
<p>Return true if the category will log messages with priority LOG4C_PRIORITY_DEBUG.</p>

<p><b>Parameters</b></p>
<p><i>a_category</i> the <b>log4c_category_t</b> object</p>
<p><b>Returns</b></p>
<p>Whether the category will log.</p>
<p>References <b>log4c_category_is_priority_enabled()</b>, and <b>LOG4C_PRIORITY_DEBUG</b>.</p> <h3>int log4c_category_is_error_enabled (const <b>log4c_category_t</b> * a_category) [inline], [static]</h3>
<p>Return true if the category will log messages with priority LOG4C_PRIORITY_ERROR.</p>

<p><b>Parameters</b></p>
<p><i>a_category</i> the <b>log4c_category_t</b> object</p>
<p><b>Returns</b></p>
<p>Whether the category will log.</p>
<p>References <b>log4c_category_is_priority_enabled()</b>, and <b>LOG4C_PRIORITY_ERROR</b>.</p> <h3>int log4c_category_is_fatal_enabled (const <b>log4c_category_t</b> * a_category) [inline], [static]</h3>
<p>Return true if the category will log messages with priority LOG4C_PRIORITY_FATAL.</p>

<p><b>Parameters</b></p>
<p><i>a_category</i> the <b>log4c_category_t</b> object</p>
<p><b>Returns</b></p>
<p>Whether the category will log.</p>
<p>References <b>log4c_category_is_priority_enabled()</b>, and <b>LOG4C_PRIORITY_FATAL</b>.</p> <h3>int log4c_category_is_info_enabled (const <b>log4c_category_t</b> * a_category) [inline], [static]</h3>
<p>Return true if the category will log messages with priority LOG4C_PRIORITY_INFO.</p>

<p><b>Parameters</b></p>
<p><i>a_category</i> the <b>log4c_category_t</b> object</p>
<p><b>Returns</b></p>
<p>Whether the category will log.</p>
<p>References <b>log4c_category_is_priority_enabled()</b>, and <b>LOG4C_PRIORITY_INFO</b>.</p> <h3>int log4c_category_is_notice_enabled (const <b>log4c_category_t</b> * a_category) [inline], [static]</h3>
<p>Return true if the category will log messages with priority LOG4C_PRIORITY_NOTICE.</p>

<p><b>Parameters</b></p>
<p><i>a_category</i> the <b>log4c_category_t</b> object</p>
<p><b>Returns</b></p>
<p>Whether the category will log.</p>
<p>References <b>log4c_category_is_priority_enabled()</b>, and <b>LOG4C_PRIORITY_NOTICE</b>.</p> <h3>int log4c_category_is_priority_enabled (const <b>log4c_category_t</b> * a_category, int a_priority) [inline], [static]</h3>
<p>Returns true if the chained priority of the <b>log4c_category_t</b> is equal to or higher than given priority.</p>
<p><b>Parameters</b></p>
<p><i>a_category</i> the <b>log4c_category_t</b> object
<br/>
<i>a_priority</i> The priority to compare with.</p>
<p><b>Returns</b></p>
<p>whether logging is enable for this priority.</p>
<p>References <b>log4c_category_get_chainedpriority()</b>.</p> <h3>int log4c_category_is_trace_enabled (const <b>log4c_category_t</b> * a_category) [inline], [static]</h3>
<p>Return true if the category will log messages with priority LOG4C_PRIORITY_TRACE.</p>

<p><b>Parameters</b></p>
<p><i>a_category</i> the <b>log4c_category_t</b> object</p>
<p><b>Returns</b></p>
<p>Whether the category will log.</p>
<p>References <b>log4c_category_is_priority_enabled()</b>, and <b>LOG4C_PRIORITY_TRACE</b>.</p> <h3>int log4c_category_is_warn_enabled (const <b>log4c_category_t</b> * a_category) [inline], [static]</h3>
<p>Return true if the category will log messages with priority LOG4C_PRIORITY_WARN.</p>

<p><b>Parameters</b></p>
<p><i>a_category</i> the <b>log4c_category_t</b> object</p>
<p><b>Returns</b></p>
<p>Whether the category will log.</p>
<p>References <b>log4c_category_is_priority_enabled()</b>, and <b>LOG4C_PRIORITY_WARN</b>.</p> <h3>int log4c_category_list (<b>log4c_category_t</b> ** a_cats, int a_ncats)</h3>
<p>Fill in an array with the log4c categories.</p>

<p><b>Parameters</b></p>
<p><i>a_cats</i> array of categories that will be filled
<br/>
<i>a_ncats</i> number of categories in the array</p>
<p><b>Returns</b></p>
<p>-1 if it fails or the number of available categories in log4c.</p> <h3>LOG4C_INLINE void log4c_category_log (const <b>log4c_category_t</b> * a_category, int a_priority, const char * a_format, ...) [static]</h3>
<p>Log a message with the specified priority.</p>
<p><b>Parameters</b></p>
<p><i>a_category</i> the <b>log4c_category_t</b> object
<br/>
<i>a_priority</i> The priority of this log message.
<br/>
<i>a_format</i> Format specifier for the string to write in the log file.
<br/>
<i>...</i> The arguments for a_format</p>
<p>References <b>log4c_category_is_priority_enabled()</b>, and <b>log4c_category_log()</b>.</p> <h3>LOG4C_INLINE void log4c_category_log_locinfo (const <b>log4c_category_t</b> * a_category, const <b>log4c_location_info_t</b> * a_locinfo, int a_priority, const char * a_format, ...) [static]</h3>
<p>Log a message with the specified priority and a user location info.</p>
<p><b>Parameters</b></p>
<p><i>a_category</i> the <b>log4c_category_t</b> object
<br/>
<i>a_locinfo</i> a user location info
<br/>
<i>a_priority</i> The priority of this log message.
<br/>
<i>a_format</i> Format specifier for the string to write in the log file.
<br/>
<i>...</i> The arguments for a_format</p>
<p>References <b>log4c_category_is_priority_enabled()</b>, and <b>log4c_category_log_locinfo()</b>.</p> <h3><b>log4c_category_t</b> * log4c_category_new (const char * a_name)</h3>
<p>Constructor for a <b>log4c_category_t</b>.</p>

<p><b>Parameters</b></p>
<p><i>a_name</i> the category name</p>
<p><b>Returns</b></p>
<p>a log4c_category object</p>
<p><b>Warning</b></p>
<p>this method should not be called directly. You should use the <b>log4c_category_get()</b> method in order to preserve the categories hierarchy.</p>
<p>References <b>LOG4C_PRIORITY_NOTSET</b>.</p> <h3>LOG4C_INLINE void log4c_category_notice (const <b>log4c_category_t</b> * a_category, const char * a_format, ...) [static]</h3>
<p>Log a message with notice priority.</p>
<p><b>Parameters</b></p>
<p><i>a_category</i> the <b>log4c_category_t</b> object
<br/>
<i>a_format</i> Format specifier for the string to write in the log file.
<br/>
<i>...</i> The arguments for a_format</p>
<p>References <b>log4c_category_is_priority_enabled()</b>, <b>log4c_category_notice()</b>, and <b>LOG4C_PRIORITY_NOTICE</b>.</p> <h3>void log4c_category_print (const <b>log4c_category_t</b> * a_category, FILE * a_stream)</h3>
<p>prints the <b>log4c_category_t</b> object on a stream</p>

<p><b>Parameters</b></p>
<p><i>a_category</i> the <b>log4c_category_t</b> object
<br/>
<i>a_stream</i> The stream</p> <h3>int log4c_category_set_additivity (<b>log4c_category_t</b> * a_category, int a_additivity)</h3>
<p>Sets a new additivity flag for this category.</p>

<p><b>Parameters</b></p>
<p><i>a_category</i> the <b>log4c_category_t</b> object
<br/>
<i>a_additivity</i> the new category additivity</p>
<p><b>Returns</b></p>
<p>the previous category additivity</p> <h3>const struct __log4c_appender * log4c_category_set_appender (<b>log4c_category_t</b> * this, <b>log4c_appender_t</b> * a_appender)</h3>
<p>Sets a new appender for this category.</p>

<p><b>Parameters</b></p>
<p><i>a_category</i> the <b>log4c_category_t</b> object
<br/>
<i>a_appender</i> the new category appender</p>
<p><b>Returns</b></p>
<p>the previous category appender</p>
<p><b>Todo</b></p>
<p>need multiple appenders per category</p> <h3>int log4c_category_set_priority (<b>log4c_category_t</b> * a_category, int a_priority)</h3>
<p>Sets a new priority of this category.</p>

<p><b>Parameters</b></p>
<p><i>a_category</i> the <b>log4c_category_t</b> object
<br/>
<i>a_priority</i> the new priority to set. Use LOG4C_PRIORITY_NOTSET to let the category use its parents priority as effective priority.</p>
<p><b>Returns</b></p>
<p>the previous category priority</p>
<p>References <b>LOG4C_PRIORITY_UNKNOWN</b>.</p> <h3>LOG4C_INLINE void log4c_category_warn (const <b>log4c_category_t</b> * a_category, const char * a_format, ...) [static]</h3>
<p>Log a message with warn priority.</p>
<p><b>Parameters</b></p>
<p><i>a_category</i> the <b>log4c_category_t</b> object
<br/>
<i>a_format</i> Format specifier for the string to write in the log file.
<br/>
<i>...</i> The arguments for a_format</p>
<p>References <b>log4c_category_is_priority_enabled()</b>, <b>log4c_category_warn()</b>, and <b>LOG4C_PRIORITY_WARN</b>.</p> <h2>Author</h2>
<p>Generated automatically by Doxygen for log4c from the source code.</p>
