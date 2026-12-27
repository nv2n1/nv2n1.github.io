---
title: "mongoc_reference(3)"
name: "mongoc_reference"
section: "3"
letter: "m"
url: "/docs/linux/man/3-mongoc_reference/"
description: "mongoc_reference"
---

<h2>LIBMONGOC - API</h2>
<p>A Cross Platform MongoDB Client Library for C</p>
<p>This site documents the API. For tutorials, guides, and explainers, see MongoDB C Driver &lt;https://www.mongodb.com/docs/languages/c/c-driver/current/&gt;.</p> <h3>Introduction</h3>
<p>The MongoDB C Driver, also known as &quot;libmongoc&quot;, is a library for using MongoDB from C applications, and for writing MongoDB drivers in higher-level languages.</p>
<p>It depends on libbson &lt;https://www.mongoc.org/libbson/current/index.html&gt; to generate and parse BSON documents, the native data format of MongoDB.</p> <h3>API Reference</h3> <h3>Initialization and cleanup</h3> <h3>Synopsis</h3>
<p>Initialize the MongoDB C Driver by calling mongoc_init() exactly once at the beginning of your program. It is responsible for initializing global state such as process counters, SSL, and threading primitives.</p>
<p>Exception to this is <b>mongoc_log_set_handler()</b>, which should be called before <b>mongoc_init()</b> or some log traces would not use your log handling function. See Custom Log Handlers for a detailed example.</p>
<p>Call mongoc_cleanup() exactly once at the end of your program to release all memory and other resources allocated by the driver. You must not call any other MongoDB C Driver functions after mongoc_cleanup(). Note that mongoc_init() does <b>not</b> reinitialize the driver after mongoc_cleanup().</p>
<p>Changed in version 2.0.0: Versions prior to 2.0.0 supported a non-portable automatic initialization and cleanup with the CMake option <b>ENABLE_AUTOMATIC_INIT_AND_CLEANUP</b>. This was removed in 2.0.0. Ensure your application call mongoc_init() and mongoc_cleanup().</p>
 <h3>Logging</h3>
<p>The MongoDB C driver has two different types of logging available:</p> <ul> <li>The original <b>mongoc_log</b> facility supports freeform string messages that originate from the driver itself or from application code. This has been retroactively termed &quot;unstructured logging&quot;.</li> <li>A new <b>mongoc_structured_log</b> facility reports messages from the driver itself using a BSON format defined across driver implementations by the MongoDB Logging Specification &lt;https://specifications.readthedocs.io/en/latest/logging/logging/&gt;.</li>
</ul><p>These two systems are configured and used independently.</p> <h3>Unstructured Logging</h3>
<p>This is the original logging facility that supports freeform string messages originating from the driver itself or from application code. This has been retroactively termed &quot;unstructured logging&quot;. See Structured Logging for the newer standardized logging facility.</p> 
<pre>typedef enum {
   MONGOC_LOG_LEVEL_ERROR,
   MONGOC_LOG_LEVEL_CRITICAL,
   MONGOC_LOG_LEVEL_WARNING,
   MONGOC_LOG_LEVEL_MESSAGE,
   MONGOC_LOG_LEVEL_INFO,
   MONGOC_LOG_LEVEL_DEBUG,
   MONGOC_LOG_LEVEL_TRACE,
} mongoc_log_level_t;
#define MONGOC_ERROR(...)
#define MONGOC_CRITICAL(...)
#define MONGOC_WARNING(...)
#define MONGOC_MESSAGE(...)
#define MONGOC_INFO(...)
#define MONGOC_DEBUG(...)
typedef void (*mongoc_log_func_t) (mongoc_log_level_t log_level,
                                   const char *log_domain,
                                   const char *message,
                                   void *user_data);
void
mongoc_log_set_handler (mongoc_log_func_t log_func, void *user_data);
void
mongoc_log (mongoc_log_level_t log_level,
            const char *log_domain,
            const char *format,
            ...);
const char *
mongoc_log_level_str (mongoc_log_level_t log_level);
void
mongoc_log_default_handler (mongoc_log_level_t log_level,
                            const char *log_domain,
                            const char *message,
                            void *user_data);
void
mongoc_log_trace_enable (void);
void
mongoc_log_trace_disable (void);
</pre>
<p>This abstraction can be used for logging in your application, or you can integrate the driver with an existing logging system.</p> <h3>Macros</h3>
<p>To make logging a little less painful, various helper macros are provided. See the following example.</p> 
<pre>#undef MONGOC_LOG_DOMAIN
#define MONGOC_LOG_DOMAIN &quot;my-custom-domain&quot;
MONGOC_WARNING (&quot;An error occurred: %s&quot;, strerror (errno));
</pre>
<h3>Custom Log Handlers</h3>
<p>The default log handler prints a timestamp and the log message to <b>stdout</b>, or to <b>stderr</b> for warnings, critical messages, and errors. You can override the handler with <b>mongoc_log_set_handler()</b>. Your handler function is called in a mutex for thread safety.</p>
<p>For example, you could register a custom handler to suppress messages at INFO level and below:</p> 
<pre>void
my_logger (mongoc_log_level_t log_level,
           const char *log_domain,
           const char *message,
           void *user_data)
{
   /* smaller values are more important */
   if (log_level &lt; MONGOC_LOG_LEVEL_INFO) {
      mongoc_log_default_handler (log_level, log_domain, message, user_data);
   }
}
int
main (int argc, char *argv[])
{
   mongoc_log_set_handler (my_logger, NULL);
   mongoc_init ();
   /* ... your code ...  */
   mongoc_cleanup ();
   return 0;
}
</pre>
<p>Note that in the example above <b>mongoc_log_set_handler()</b> is called before <b>mongoc_init()</b>. Otherwise, some log traces could not be processed by the log handler.</p>
<p>To restore the default handler:</p> 
<pre>mongoc_log_set_handler (mongoc_log_default_handler, NULL);
</pre>
<h3>Disable logging</h3>
<p>To disable all logging, including warnings, critical messages and errors, provide an empty log handler:</p> 
<pre>mongoc_log_set_handler (NULL, NULL);
</pre>
<h3>Tracing</h3>
<p>If compiling your own copy of the MongoDB C driver, consider configuring with <b>-DENABLE_TRACING=ON</b> to enable function tracing and hex dumps of network packets to <b>STDERR</b> and <b>STDOUT</b> during development and debugging.</p>
<p>This is especially useful when debugging what may be going on internally in the driver.</p>
<p>Trace messages can be enabled and disabled by calling <b>mongoc_log_trace_enable()</b> and <b>mongoc_log_trace_disable()</b></p>
<p><b>Note:</b></p> <p>Compiling the driver with <b>-DENABLE_TRACING=ON</b> will affect its performance. Disabling tracing with <b>mongoc_log_trace_disable()</b> significantly reduces the overhead, but cannot remove it completely.</p><h3>Structured Logging</h3>
<p>This document describes a newer &quot;structured&quot; logging facility which reports messages from the driver itself using a BSON format defined across driver implementations by the MongoDB Logging Specification &lt;https://specifications.readthedocs.io/en/latest/logging/logging/&gt;. See Unstructured Logging for the original freeform logging facility.</p>
<p>These two systems are configured and used independently.</p>
<p>Unstructured logging is global to the entire process, but structured logging is configured separately for each mongoc_client_t or mongoc_client_pool_t. See mongoc_client_set_structured_log_opts() and mongoc_client_pool_set_structured_log_opts().</p> <h3>Options</h3>
<p>Structured log settings are tracked explicitly by a mongoc_structured_log_opts_t instance.</p>
<p>Like other drivers supporting structured logging, we take default settings from environment variables and offer additional optional programmatic configuration. Environment variables are captured during mongoc_structured_log_opts_new(), refer there for a full list of the supported variables.</p>
<p>Normally environment variables provide defaults that can be overridden programmatically. To request the opposite behavior, where your programmatic defaults can be overridden by the environment, see mongoc_structured_log_opts_set_max_levels_from_env().</p>
<p>Structured log messages may be filtered in arbitrary ways by the handler, but as both a performance optimization and a convenience, a built-in filter limits the maximum log level of reported messages with a per-component setting.</p> <h3>mongoc_structured_log_opts_t</h3> <h3>Synopsis</h3> 
<pre>typedef struct mongoc_structured_log_opts_t mongoc_structured_log_opts_t;
</pre>
<p><b>mongoc_structured_log_opts_t</b> is an opaque type that contains options for the structured logging subsystem: per-component log levels, a maximum logged document length, and a handler function.</p>
<p>Create a <b>mongoc_structured_log_opts_t</b> with mongoc_structured_log_opts_new(), set options and a callback on it, then pass it to mongoc_client_set_structured_log_opts() or mongoc_client_pool_set_structured_log_opts(). Must be destroyed by calling mongoc_structured_log_opts_destroy().</p> <h3>Functions</h3> <h3>mongoc_structured_log_opts_new()</h3> <h3>Synopsis</h3> 
<pre>mongoc_structured_log_opts_t *
mongoc_structured_log_opts_new (void);
</pre>
<p>Creates a new mongoc_structured_log_opts_t, filled with defaults captured from the current environment.</p>
<p>Sets a default log handler which would write a text representation of each log message to <b>stderr</b>, <b>stdout</b>, or another file configurable using <b>MONGODB_LOG_PATH</b>. This setting has no effect if the default handler is replaced using mongoc_structured_log_opts_set_handler().</p>
<p>Environment variable errors are non-fatal, and result in one-time warnings delivered as an unstructured log.</p>
<p>Per-component maximum levels are initialized equivalently to:</p> 
<pre>mongoc_structured_log_opts_set_max_level_for_all_components(opts, MONGOC_STRUCTURED_LOG_LEVEL_WARNING);
mongoc_structured_log_opts_set_max_levels_from_env(opts);
</pre>
<h3>Environment Variables</h3>
<p>This is a full list of the captured environment variables.</p> <ul> <li><b>MONGODB_LOG_MAX_DOCUMENT_LENGTH</b>: Maximum length for JSON-serialized documents that appear within a log message. It may be a number, in bytes, or <b>unlimited</b> (case insensitive) to choose an implementation-specific value near the maximum representable length. By default, the limit is 1000 bytes. This limit affects interior documents like commands and replies, not the total length of a structured log message.</li> <li><b>MONGODB_LOG_PATH</b>: A file path or one of the special strings <b>stderr</b> or <b>stdout</b> (case insensitive) specifying the destination for structured logs seen by the default handler. By default, it writes to <b>stderr</b>. This path will be captured during <b>mongoc_structured_log_opts_new()</b>, but it will not immediately be opened. If the file can't be opened, a warning is then written to the unstructured log and the handler writes structured logs to <b>stderr</b> instead. <p><b>Warning:</b></p> </li>
</ul> <p>When a file path is given for <b>MONGODB_LOG_PATH</b>, each log instance (one stand-alone client or pool) will separately open this file for append. The results are operating system specific. On UNIX-like platforms each instance's output will be interleaved, in most cases without splitting individual log messages. Notably on Windows the file will be opened in exclusive mode by the first instance and subsequent instances will fail, falling back on the default of <b>stderr</b>. Applications that use multiple processes or multiple client pools will likely want to supply a log handler that annotates each message with information about its originating log instance.</p><ul> <li><b>MONGODB_LOG_COMMAND</b>: A log level name to set as the maximum for <b>MONGOC_STRUCTURED_LOG_COMPONENT_COMMAND</b>.</li> <li><b>MONGODB_LOG_TOPOLOGY</b>: A log level name to set as the maximum for <b>MONGOC_STRUCTURED_LOG_COMPONENT_TOPOLOGY</b>.</li> <li><b>MONGODB_LOG_SERVER_SELECTION</b>: A log level name to set as the maximum for <b>MONGOC_STRUCTURED_LOG_COMPONENT_SERVER_SELECTION</b>.</li> <li><b>MONGODB_LOG_CONNECTION</b>: A log level name to set as the maximum for <b>MONGOC_STRUCTURED_LOG_COMPONENT_CONNECTION</b>.</li> <li><b>MONGODB_LOG_ALL</b>: A log level name applied to all components not otherwise specified.</li>
</ul><p>Note that log level names are always case insensitive. This is a full list of recognized names, including allowed aliases:</p> <ul> <li><b>emergency</b>, <b>off</b></li> <li><b>alert</b></li> <li><b>critical</b></li> <li><b>error</b></li> <li><b>warning</b>, <b>warn</b></li> <li><b>notice</b></li> <li><b>informational</b>, <b>info</b></li> <li><b>debug</b></li> <li><b>trace</b></li>
</ul><h3>Returns</h3>
<p>A newly allocated mongoc_structured_log_opts_t.</p> <h3>mongoc_structured_log_opts_destroy()</h3> <h3>Synopsis</h3> 
<pre>void
mongoc_structured_log_opts_destroy (mongoc_structured_log_opts_t *opts);
</pre>
<h3>Parameters</h3> <dl> 
<dt>•</dt> 
<dd><b>opts</b>: Pointer to a mongoc_structured_log_opts_t allocated with mongoc_structured_log_opts_new(), or NULL.</dd>
</dl><h3>Description</h3>
<p>This function releases all resources associated with a mongoc_structured_log_opts_t. Does nothing if <b>opts</b> is NULL.</p> <h3>mongoc_structured_log_opts_set_handler()</h3> <h3>Synopsis</h3> 
<pre>void
mongoc_structured_log_opts_set_handler (mongoc_structured_log_opts_t *opts,
                                        mongoc_structured_log_func_t log_func,
                                        void *user_data);
</pre>
<p>Sets the function to be called to handle structured log messages, as a mongoc_structured_log_func_t.</p>
<p>The callback is given a mongoc_structured_log_entry_t as a handle for obtaining additional information about the log message. This entry pointer is only valid during a callback, because it's a low cost reference to temporary data.</p>
<p>Structured log handlers must be thread-safe if they will be used with mongoc_client_pool_t. Handlers must avoid unbounded recursion, preferably by avoiding the use of any <b>libmongoc</b> client or pool which uses the same handler.</p>
<p>This function always replaces the default log handler from mongoc_structured_log_opts_new(), if it was still set. If the <b>log_func</b> is set to NULL, structured logging will be disabled.</p> <h3>Parameters</h3> <ul> <li><b>opts</b>: Structured log options, allocated with mongoc_structured_log_opts_new().</li> <li><b>log_func</b>: The handler to install, a mongoc_structured_log_func_t, or NULL to disable structured logging.</li> <li><b>user_data</b>: Optional user data, passed on to the handler.</li>
</ul><p><b>See also:</b></p> <pre>Structured Logging</pre>

<h3>mongoc_structured_log_opts_set_max_level_for_component()</h3> <h3>Synopsis</h3> 
<pre>bool
mongoc_structured_log_opts_set_max_level_for_component (mongoc_structured_log_opts_t *opts,
                                                        mongoc_structured_log_component_t component,
                                                        mongoc_structured_log_level_t level);
</pre>
<p>Sets the maximum log level per-component. Only log messages at or below this severity level will be passed to mongoc_structured_log_func_t.</p>
<p>By default, each component's log level may come from environment variables. See mongoc_structured_log_opts_set_max_levels_from_env().</p> <h3>Parameters</h3> <ul> <li><b>opts</b>: Structured log options, allocated with mongoc_structured_log_opts_new().</li> <li><b>component</b>: The component to set a max log level. for, as a mongoc_structured_log_component_t.</li> <li><b>level</b>: The new max log level for this component, as a mongoc_structured_log_level_t.</li>
</ul><h3>Returns</h3>
<p>Returns <b>true</b> on success, or <b>false</b> if the supplied parameters were incorrect.</p>
<p><b>See also:</b></p> <pre>Structured Logging</pre>

<h3>mongoc_structured_log_opts_set_max_level_for_all_components()</h3> <h3>Synopsis</h3> 
<pre>bool
mongoc_structured_log_opts_set_max_level_for_all_components (mongoc_structured_log_opts_t *opts,
                                                             mongoc_structured_log_level_t level);
</pre>
<p>Sets all per-component maximum log levels to the same value. Only log messages at or below this severity level will be passed to mongoc_structured_log_func_t. Effective even for logging components not known at compile-time.</p> <h3>Parameters</h3> <ul> <li><b>opts</b>: Structured log options, allocated with mongoc_structured_log_opts_new().</li> <li><b>level</b>: The max log level for all components, as a mongoc_structured_log_level_t.</li>
</ul><h3>Returns</h3>
<p>Returns <b>true</b> on success, or <b>false</b> if the supplied parameters were incorrect.</p>
<p><b>See also:</b></p> <pre>Structured Logging</pre>

<h3>mongoc_structured_log_opts_set_max_levels_from_env()</h3> <h3>Synopsis</h3> 
<pre>bool
mongoc_structured_log_opts_set_max_levels_from_env (mongoc_structured_log_opts_t *opts);
</pre>
<p>Sets any maximum log levels requested by environment variables: <b>MONGODB_LOG_ALL</b> for all components, followed by per-component log levels <b>MONGODB_LOG_COMMAND</b>, <b>MONGODB_LOG_CONNECTION</b>, <b>MONGODB_LOG_TOPOLOGY</b>, and <b>MONGODB_LOG_SERVER_SELECTION</b>.</p>
<p>Expects the value to be recognizable by mongoc_structured_log_get_named_level(). Parse errors may cause a warning message, delivered via unstructured logging.</p>
<p>Component levels with no valid environment variable setting will be left unmodified.</p>
<p>This happens automatically when mongoc_structured_log_opts_new() establishes defaults. Any subsequent programmatic modifications to the mongoc_structured_log_opts_t will override the environment variable settings. For applications that desire the opposite behavior, where environment variables may override programmatic settings, they may call <b>mongoc_structured_log_opts_set_max_levels_from_env()</b> after calling mongoc_structured_log_opts_set_max_level_for_component() and mongoc_structured_log_opts_set_max_level_for_all_components(). This will process the environment a second time, allowing it to override customized defaults.</p> <h3>Returns</h3>
<p>Returns <b>true</b> on success. If warnings are encountered in the environment, returns <b>false</b> and may log additional information to the unstructured logging facility. Note that, by design, these errors are by default non-fatal. When mongoc_structured_log_opts_new() internally calls this function, it ignores the return value.</p>
<p><b>See also:</b></p> <pre>Structured Logging</pre>

<h3>mongoc_structured_log_opts_get_max_level_for_component()</h3> <h3>Synopsis</h3> 
<pre>mongoc_structured_log_level_t
mongoc_structured_log_opts_get_max_level_for_component (const mongoc_structured_log_opts_t *opts,
                                                        mongoc_structured_log_component_t component);
</pre>
<h3>Parameters</h3> <ul> <li><b>opts</b>: Structured log options, allocated with mongoc_structured_log_opts_new().</li> <li><b>component</b>: Log component as a mongoc_structured_log_component_t.</li>
</ul><h3>Returns</h3>
<p>Returns the configured maximum log level for a specific component, as a mongoc_structured_log_level_t. This may be the last value set with mongoc_structured_log_opts_set_max_level_for_component() or mongoc_structured_log_opts_set_max_level_for_all_components(), or it may be the default obtained from environment variables. If an invalid or unknown component enum is given, returns the lowest log level.</p>
<p><b>See also:</b></p> <pre>Structured Logging</pre>

<h3>mongoc_structured_log_opts_set_max_document_length()</h3> <h3>Synopsis</h3> 
<pre>bool
mongoc_structured_log_opts_set_max_document_length (mongoc_structured_log_opts_t *opts,
                                                    size_t max_document_length);
</pre>
<p>Sets a maximum length for BSON documents that appear serialized in JSON form as part of a structured log message.</p>
<p>Serialized JSON will be truncated at this limit, interpreted as a count of UTF-8 encoded bytes. Truncation will be indicated with a <b>...</b> suffix, the length of which is not included in the max document length. If truncation at the exact indicated length would split a valid UTF-8 sequence, we instead truncate the document earlier at the nearest boundary between code points.</p> <h3>Parameters</h3> <ul> <li><b>opts</b>: Structured log options, allocated with mongoc_structured_log_opts_new().</li> <li><b>max_document_length</b>: Maximum length for each embedded JSON document, in bytes, not including an ellipsis (<b>...</b>) added to indicate truncation. Values near or above <b>INT_MAX</b> will be rejected.</li>
</ul><h3>Returns</h3>
<p>Returns <b>true</b> on success, or <b>false</b> if the supplied maximum length is too large.</p>
<p><b>See also:</b></p> <pre>Structured Logging
mongoc_structured_log_opts_set_max_document_length_from_env()</pre>

<h3>mongoc_structured_log_opts_set_max_document_length_from_env()</h3> <h3>Synopsis</h3> 
<pre>bool
mongoc_structured_log_opts_set_max_document_length_from_env (mongoc_structured_log_opts_t *opts);
</pre>
<p>Sets a maximum document length from the <b>MONGODB_LOG_MAX_DOCUMENT_LENGTH</b> environment variable, if a valid setting is found. See mongoc_structured_log_opts_new() for a description of the supported environment variable formats.</p>
<p>Parse errors may cause a warning message, delivered via unstructured logging.</p>
<p>This happens automatically when mongoc_structured_log_opts_new() establishes defaults. Any subsequent programmatic modifications to the mongoc_structured_log_opts_t will override the environment variable settings. For applications that desire the opposite behavior, where environment variables may override programmatic settings, they may call <b>mongoc_structured_log_opts_set_max_document_length_from_env()</b> after calling mongoc_structured_log_opts_set_max_document_length(). This will process the environment a second time, allowing it to override customized defaults.</p> <h3>Returns</h3>
<p>Returns <b>true</b> on success: either a valid environment setting was found, or the value is unset and <b>opts</b> will not be modified. If warnings are encountered in the environment, returns <b>false</b> and may log additional information to the unstructured logging facility. Note that, by design, these errors are by default non-fatal. When mongoc_structured_log_opts_new() internally calls this function, it ignores the return value.</p>
<p><b>See also:</b></p> <pre>Structured Logging</pre>

<h3>mongoc_structured_log_opts_get_max_document_length()</h3> <h3>Synopsis</h3> 
<pre>size_t
mongoc_structured_log_opts_get_max_document_length (const mongoc_structured_log_opts_t *opts);
</pre>
<h3>Parameters</h3> <dl> 
<dt>•</dt> 
<dd><b>opts</b>: Structured log options, allocated with mongoc_structured_log_opts_new().</dd>
</dl><h3>Returns</h3>
<p>Returns the current maximum document length set in <b>opts</b>, as a <b>size_t</b>.</p>
<p><b>See also:</b></p> <pre>Structured Logging</pre>

<p><b>See also:</b></p> <pre>Structured Logging</pre>

<h3>Levels and Components</h3>
<p>Log levels and components are defined as mongoc_structured_log_level_t and mongoc_structured_log_component_t enumerations. Utilities are provided to convert between these values and their standard string representations. The string values are case-insensitive.</p> 
<pre>typedef enum {
  MONGOC_STRUCTURED_LOG_LEVEL_EMERGENCY = 0,  // &quot;Emergency&quot; (&quot;off&quot; also accepted)
  MONGOC_STRUCTURED_LOG_LEVEL_ALERT = 1,      // &quot;Alert&quot;
  MONGOC_STRUCTURED_LOG_LEVEL_CRITICAL = 2,   // &quot;Critical&quot;
  MONGOC_STRUCTURED_LOG_LEVEL_ERROR = 3,      // &quot;Error&quot;
  MONGOC_STRUCTURED_LOG_LEVEL_WARNING = 4,    // &quot;Warning&quot; (&quot;warn&quot; also accepted)
  MONGOC_STRUCTURED_LOG_LEVEL_NOTICE = 5,     // &quot;Notice&quot;
  MONGOC_STRUCTURED_LOG_LEVEL_INFO = 6,       // &quot;Informational&quot; (&quot;info&quot; also accepted)
  MONGOC_STRUCTURED_LOG_LEVEL_DEBUG = 7,      // &quot;Debug&quot;
  MONGOC_STRUCTURED_LOG_LEVEL_TRACE = 8,      // &quot;Trace&quot;
} mongoc_structured_log_level_t;
typedef enum {
  MONGOC_STRUCTURED_LOG_COMPONENT_COMMAND = 0,           // &quot;command&quot;
  MONGOC_STRUCTURED_LOG_COMPONENT_TOPOLOGY = 1,          // &quot;topology&quot;
  MONGOC_STRUCTURED_LOG_COMPONENT_SERVER_SELECTION = 2,  // &quot;serverSelection&quot;
  MONGOC_STRUCTURED_LOG_COMPONENT_CONNECTION = 3,        // &quot;connection&quot;
} mongoc_structured_log_component_t;
</pre>
<h3>mongoc_structured_log_level_t</h3> <h3>Synopsis</h3> 
<pre>typedef enum {
   MONGOC_STRUCTURED_LOG_LEVEL_EMERGENCY = 0,
   MONGOC_STRUCTURED_LOG_LEVEL_ALERT = 1,
   MONGOC_STRUCTURED_LOG_LEVEL_CRITICAL = 2,
   MONGOC_STRUCTURED_LOG_LEVEL_ERROR = 3,
   MONGOC_STRUCTURED_LOG_LEVEL_WARNING = 4,
   MONGOC_STRUCTURED_LOG_LEVEL_NOTICE = 5,
   MONGOC_STRUCTURED_LOG_LEVEL_INFO = 6,
   MONGOC_STRUCTURED_LOG_LEVEL_DEBUG = 7,
   MONGOC_STRUCTURED_LOG_LEVEL_TRACE = 8,
} mongoc_structured_log_level_t;
</pre>
<p><b>mongoc_structured_log_level_t</b> enumerates the available log levels for use with structured logging.</p> <h3>Functions</h3> <h3>mongoc_structured_log_get_level_name()</h3> <h3>Synopsis</h3> 
<pre>const char *
mongoc_structured_log_get_level_name (mongoc_structured_log_level_t level);
</pre>
<h3>Parameters</h3> <dl> 
<dt>•</dt> 
<dd><b>level</b>: Log level as a mongoc_structured_log_level_t.</dd>
</dl><h3>Returns</h3>
<p>If the level is known, returns a pointer to a constant string that should not be freed. If the level has no known name, returns NULL.</p>
<p><b>See also:</b></p> <pre>Structured Logging</pre>

<h3>mongoc_structured_log_get_named_level()</h3> <h3>Synopsis</h3> 
<pre>bool
mongoc_structured_log_get_named_level (const char *name, mongoc_structured_log_level_t *out);
</pre>
<p>Look up a log level by name. Case insensitive.</p> <h3>Parameters</h3> <ul> <li><b>name</b>: A name to look up as a log level.</li> <li><b>out</b>: On success, the corresponding mongoc_structured_log_level_t is written here.</li>
</ul><h3>Returns</h3>
<p>If the level name is known, returns <b>true</b> and writes the level enum to <b>*out</b>. If the level name is not known, returns <b>false</b> and does not write <b>*out</b>.</p>
<p><b>See also:</b></p> <pre>Structured Logging</pre>

<p><b>See also:</b></p> <pre>Structured Logging</pre>

<h3>mongoc_structured_log_component_t</h3> <h3>Synopsis</h3> 
<pre>typedef enum {
   MONGOC_STRUCTURED_LOG_COMPONENT_COMMAND = 0,
   MONGOC_STRUCTURED_LOG_COMPONENT_TOPOLOGY = 1,
   MONGOC_STRUCTURED_LOG_COMPONENT_SERVER_SELECTION = 2,
   MONGOC_STRUCTURED_LOG_COMPONENT_CONNECTION = 3,
} mongoc_structured_log_component_t;
</pre>
<p><b>mongoc_structured_log_component_t</b> enumerates the structured logging components. Applications should never rely on having an exhaustive list of all log components. Instead, use mongoc_structured_log_opts_set_max_level_for_all_components() to set a default level if needed.</p> <h3>Functions</h3> <h3>mongoc_structured_log_get_component_name()</h3> <h3>Synopsis</h3> 
<pre>const char *
mongoc_structured_log_get_component_name (mongoc_structured_log_component_t component);
</pre>
<h3>Parameters</h3> <dl> 
<dt>•</dt> 
<dd><b>component</b>: Log component as a mongoc_structured_log_component_t.</dd>
</dl><h3>Returns</h3>
<p>If the component is known, returns a pointer to a constant string that should not be freed. If the component has no known name, returns NULL.</p>
<p><b>See also:</b></p> <pre>Structured Logging</pre>

<h3>mongoc_structured_log_get_named_component()</h3> <h3>Synopsis</h3> 
<pre>bool
mongoc_structured_log_get_named_component (const char *name, mongoc_structured_log_component_t *out);
</pre>
<p>Look up a component by name. Case insensitive.</p> <h3>Parameters</h3> <ul> <li><b>name</b>: A name to look up as a log component.</li> <li><b>out</b>: On success, the corresponding mongoc_structured_log_component_t is written here.</li>
</ul><h3>Returns</h3>
<p>If the component name is known, returns <b>true</b> and writes the component enum to <b>*out</b>. If the component name is not known, returns <b>false</b> and does not write <b>*out</b>.</p>
<p><b>See also:</b></p> <pre>Structured Logging</pre>

<p><b>See also:</b></p> <pre>Structured Logging</pre>

<p><b>See also:</b></p> <p>mongoc_structured_log_get_level_name mongoc_structured_log_get_named_level mongoc_structured_log_get_component_name mongoc_structured_log_get_named_component</p><h3>Log Handlers</h3>
<p>Each mongoc_client_pool_t or standalone mongoc_client_t has its own instance of the structured logging subsystem, with its own settings and handler.</p>
<p>When using mongoc_client_pool_t, the pooled clients all share a common logging instance. Handlers must be thread-safe.</p>
<p>The handler is called for each log entry with a level no greater than its component's maximum. A mongoc_structured_log_entry_t pointer provides access to further details, during the handler only.</p>
<p>Handlers must take care not to re-enter <b>libmongoc</b> with the same mongoc_client_t or mongoc_client_pool_t that the handler has been called by.</p> <h3>mongoc_structured_log_func_t</h3> <h3>Synopsis</h3> 
<pre>typedef void (*mongoc_structured_log_func_t)
(const mongoc_structured_log_entry_t *entry, void *user_data);
</pre>
<p>Callback function for mongoc_structured_log_opts_set_handler(). Structured log handlers must be thread-safe if they will be used with mongoc_client_pool_t. Handlers must avoid unbounded recursion, preferably by avoiding the use of any <b>libmongoc</b> client or pool which uses the same handler.</p> <h3>Parameters</h3> <ul> <li><b>entry</b>: A mongoc_structured_log_entry_t pointer, only valid during the handler invocation.</li> <li><b>user_data</b>: Optional user data from mongoc_structured_log_opts_set_handler().</li>
</ul><p><b>See also:</b></p> <pre>Structured Logging</pre>

<h3>Log Entries</h3>
<p>Each log entry is represented within the handler by a short-lived mongoc_structured_log_entry_t pointer. During the handler, this pointer can be used to access the individual properties of an entry: its level, component, and message.</p>
<p>The message will be assembled as a <b>bson_t</b> &lt;https://www.mongoc.org/libbson/current/bson_t.html&gt; only when explicitly requested by a call to mongoc_structured_log_entry_message_as_bson(). This results in a standalone document that may be retained for any amount of time and must be explicitly destroyed.</p> <h3>mongoc_structured_log_entry_t</h3> <h3>Synopsis</h3> 
<pre>typedef struct mongoc_structured_log_entry_t mongoc_structured_log_entry_t;
</pre>
<p><b>mongoc_structured_log_entry_t</b> is an opaque structure which represents the temporary state of an in-progress log entry. It can only be used during a mongoc_structured_log_func_t, it is not valid after the log handler returns. Use the functions below to query individual aspects of the log entry.</p> <h3>Functions</h3> <h3>mongoc_structured_log_entry_get_component()</h3> <h3>Synopsis</h3> 
<pre>mongoc_structured_log_component_t
mongoc_structured_log_entry_get_component (const mongoc_structured_log_entry_t *entry);
</pre>
<h3>Parameters</h3> <dl> 
<dt>•</dt> 
<dd><b>entry</b>: A mongoc_structured_log_entry_t pointer.</dd>
</dl><h3>Returns</h3>
<p>The mongoc_structured_log_component_t associated with this log entry.</p>
<p><b>See also:</b></p> <pre>Structured Logging</pre>

<h3>mongoc_structured_log_entry_get_level()</h3> <h3>Synopsis</h3> 
<pre>mongoc_structured_log_level_t
mongoc_structured_log_entry_get_level (const mongoc_structured_log_entry_t *entry);
</pre>
<h3>Parameters</h3> <dl> 
<dt>•</dt> 
<dd><b>entry</b>: A mongoc_structured_log_entry_t pointer.</dd>
</dl><h3>Returns</h3>
<p>The mongoc_structured_log_level_t associated with this log entry.</p>
<p><b>See also:</b></p> <pre>Structured Logging</pre>

<h3>mongoc_structured_log_entry_get_message_string()</h3> <h3>Synopsis</h3> 
<pre>const char *
mongoc_structured_log_entry_get_message_string (const mongoc_structured_log_entry_t *entry);
</pre>
<h3>Parameters</h3> <dl> 
<dt>•</dt> 
<dd><b>entry</b>: A mongoc_structured_log_entry_t pointer.</dd>
</dl><h3>Returns</h3>
<p>A string, guaranteed to be valid only during the lifetime of the structured log handler. It should not be freed or modified.</p>
<p>Identical to the value of the <b>message</b> key in the document returned by mongoc_structured_log_entry_message_as_bson().</p>
<p>This is not a complete string representation of the structured log, but rather a standardized identifier for a particular log event.</p>
<p><b>See also:</b></p> <pre>Structured Logging</pre>

<h3>mongoc_structured_log_entry_message_as_bson()</h3> <h3>Synopsis</h3> 
<pre>bson_t *
mongoc_structured_log_entry_message_as_bson (const mongoc_structured_log_entry_t *entry);
</pre>
<p>Make a new copy, as a <b>bson_t</b> &lt;https://www.mongoc.org/libbson/current/bson_t.html&gt;, of the log entry's standardized BSON representation. When possible, a log handler should avoid serializing log messages that will be discarded. Each call allocates an independent copy of the message that must be freed.</p> <h3>Parameters</h3> <dl> 
<dt>•</dt> 
<dd><b>entry</b>: A mongoc_structured_log_entry_t pointer.</dd>
</dl><h3>Returns</h3>
<p>A new allocated <b>bson_t</b> &lt;https://www.mongoc.org/libbson/current/bson_t.html&gt; that must be freed with a call to <b>bson_destroy()</b> &lt;https://www.mongoc.org/libbson/current/bson_destroy.html&gt;.</p>
<p><b>See also:</b></p> <pre>Structured Logging</pre>

<p><b>See also:</b></p> <pre>Structured Logging</pre>

<h3>Example</h3>
<p>example-structured-log.c</p> 
<pre>/* gcc example-structured-log.c -o example-structured-log \
 *     $(pkg-config --cflags --libs libmongoc-1.0) */
#include &lt;mongoc/mongoc.h&gt;
#include &lt;pthread.h&gt;
#include &lt;stdio.h&gt;
#include &lt;stdlib.h&gt;
static pthread_mutex_t handler_mutex;
static void
example_handler(const mongoc_structured_log_entry_t *entry, void *user_data)
{
   (void)user_data;
   mongoc_structured_log_component_t component = mongoc_structured_log_entry_get_component(entry);
   mongoc_structured_log_level_t level = mongoc_structured_log_entry_get_level(entry);
   const char *message_string = mongoc_structured_log_entry_get_message_string(entry);
   /*
    * With a single-threaded mongoc_client_t, handlers will always be called
    * by the thread that owns the client. On a mongoc_client_pool_t, handlers
    * are shared by multiple threads and must be reentrant.
    *
    * Note that unstructured logging includes a global mutex in the API,
    * but structured logging allows applications to avoid lock contention
    * even when multiple threads are issuing commands simultaneously.
    *
    * Simple apps like this example can achieve thread safety by adding their
    * own global mutex. For other apps, this would be a performance bottleneck
    * and it would be more appropriate for handlers to process their log
    * messages concurrently.
    *
    * In this example, our mutex protects access to a global log counter.
    * In a real application, you may need to protect access to a shared stream
    * or queue.
    */
   pthread_mutex_lock(&amp;handler_mutex);
   static unsigned log_serial_number = 0;
   printf(&quot;%u. Log entry with component=%s level=%s message_string='%s'\n&quot;,
          ++log_serial_number,
          mongoc_structured_log_get_component_name(component),
          mongoc_structured_log_get_level_name(level),
          message_string);
   /*
    * At this point, the handler might make additional filtering decisions
    * before asking for a bson_t. As an example, let's log the component and
    * level for all messages but only show contents for command logs.
    */
   if (component == MONGOC_STRUCTURED_LOG_COMPONENT_COMMAND) {
      bson_t *message = mongoc_structured_log_entry_message_as_bson(entry);
      char *json = bson_as_relaxed_extended_json(message, NULL);
      printf(&quot;Full log message, as json: %s\n&quot;, json);
      bson_destroy(message);
      bson_free(json);
   }
   pthread_mutex_unlock(&amp;handler_mutex);
}
int
main(void)
{
   const char *uri_string = &quot;mongodb://localhost:27017&quot;;
   int result = EXIT_FAILURE;
   bson_error_t error;
   mongoc_uri_t *uri = NULL;
   mongoc_structured_log_opts_t *log_opts = NULL;
   mongoc_client_t *client = NULL;
   mongoc_client_pool_t *pool = NULL;
   /*
    * Note that structured logging only applies per-client or per-pool,
    * and it won't be used during or before mongoc_init.
    */
   mongoc_init();
   /*
    * Logging options are represented by a mongoc_structured_log_opts_t,
    * which can be copied into a mongoc_client_t or mongoc_client_pool_t
    * using mongoc_client_set_structured_log_opts() or
    * mongoc_client_pool_set_structured_log_opts(), respectively.
    *
    * Default settings are captured from the environment into
    * this structure when it's constructed.
    */
   log_opts = mongoc_structured_log_opts_new();
   /*
    * For demonstration purposes, set up a handler that receives all possible log messages.
    */
   pthread_mutex_init(&amp;handler_mutex, NULL);
   mongoc_structured_log_opts_set_max_level_for_all_components(log_opts, MONGOC_STRUCTURED_LOG_LEVEL_TRACE);
   mongoc_structured_log_opts_set_handler(log_opts, example_handler, NULL);
   /*
    * By default libmongoc processes log options from the environment first,
    * and then allows you to apply programmatic overrides. To request the
    * opposite behavior, allowing the environment to override programmatic
    * defaults, you can ask for the environment to be re-read after setting
    * your own defaults.
    */
   mongoc_structured_log_opts_set_max_levels_from_env(log_opts);
   /*
    * Create a MongoDB URI object. This example assumes a local server.
    */
   uri = mongoc_uri_new_with_error(uri_string, &amp;error);
   if (!uri) {
      fprintf(stderr, &quot;URI parse error: %s\n&quot;, error.message);
      goto done;
   }
   /*
    * Create a new client pool.
    */
   pool = mongoc_client_pool_new(uri);
   if (!pool) {
      goto done;
   }
   /*
    * Set the client pool's log options.
    * This must happen only once, and only before the first mongoc_client_pool_pop.
    * There's no need to keep log_opts after this point.
    */
   mongoc_client_pool_set_structured_log_opts(pool, log_opts);
   /*
    * Check out a client, and do some work that we'll see logs from.
    * This example just sends a 'ping' command.
    */
   client = mongoc_client_pool_pop(pool);
   if (!client) {
      goto done;
   }
   bson_t *command = BCON_NEW(&quot;ping&quot;, BCON_INT32(1));
   bson_t reply;
   bool command_ret = mongoc_client_command_simple(client, &quot;admin&quot;, command, NULL, &amp;reply, &amp;error);
   bson_destroy(command);
   bson_destroy(&amp;reply);
   mongoc_client_pool_push(pool, client);
   if (!command_ret) {
      fprintf(stderr, &quot;Command error: %s\n&quot;, error.message);
      goto done;
   }
   result = EXIT_SUCCESS;
done:
   mongoc_uri_destroy(uri);
   mongoc_structured_log_opts_destroy(log_opts);
   mongoc_client_pool_destroy(pool);
   mongoc_cleanup();
   return result;
}
</pre>
<p><b>See also:</b></p> <p>mongoc_structured_log_entry_get_component mongoc_structured_log_entry_get_level mongoc_structured_log_entry_message_as_bson</p><p><br/>
« libmongoc - API</p><h3>Error Reporting</h3> <h3>Description</h3>
<p>Many C Driver functions report errors by returning <b>false</b> or -1 and filling out a <b>bson_error_t</b> &lt;https://www.mongoc.org/libbson/current/bson_error_t.html&gt; structure with an error domain, error code, and message. Use <b>domain</b> to determine which subsystem generated the error, and <b>code</b> for the specific error. <b>message</b> is a human-readable error description.</p>
<p><b>See also:</b></p> <pre>Handling Errors in libbson &lt;https://www.mongodb.com/docs/languages/c/c-driver/current/libbson/tutorials/errors/&gt;.</pre>

<table style="border-style: solid;"> <tr style="border-bottom-style: solid;"> <td style="border-right-style: solid;">Code</td> <td style="border-right-style: solid;">Description</td> <td></td> </tr> <tr style="border-bottom-style: solid;"> <td style="border-right-style: solid;"><b>MONGOC_ERROR_CLIENT</b></td> <td style="border-right-style: solid;"><b>MONGOC_ERROR_CLIENT_TOO_BIG</b></td> <td>You tried to send a message larger than the server's max message size.</td> </tr> <tr style="border-bottom-style: solid;"> <td style="border-right-style: solid;"></td> <td style="border-right-style: solid;"><b>MONGOC_ERROR_CLIENT_AUTHENTICATE</b></td> <td>Wrong credentials, or failure sending or receiving authentication messages.</td> </tr> <tr style="border-bottom-style: solid;"> <td style="border-right-style: solid;"></td> <td style="border-right-style: solid;"><b>MONGOC_ERROR_CLIENT_NO_ACCEPTABLE_PEER</b></td> <td>You tried an TLS connection but the driver was not built with TLS.</td> </tr> <tr style="border-bottom-style: solid;"> <td style="border-right-style: solid;"></td> <td style="border-right-style: solid;"><b>MONGOC_ERROR_CLIENT_IN_EXHAUST</b></td> <td>You began iterating an exhaust cursor, then tried to begin another operation with the same mongoc_client_t.</td> </tr> <tr style="border-bottom-style: solid;"> <td style="border-right-style: solid;"></td> <td style="border-right-style: solid;"><b>MONGOC_ERROR_CLIENT_SESSION_FAILURE</b></td> <td>Failure related to creating or using a logical session.</td> </tr> <tr style="border-bottom-style: solid;"> <td style="border-right-style: solid;"></td> <td style="border-right-style: solid;"><b>MONGOC_ERROR_CLIENT_INVALID_ENCRYPTION_ARG</b></td> <td>Failure related to arguments passed when initializing In-Use Encryption.</td> </tr> <tr style="border-bottom-style: solid;"> <td style="border-right-style: solid;"></td> <td style="border-right-style: solid;"><b>MONGOC_ERROR_CLIENT_INVALID_ENCRYPTION_STATE</b></td> <td>Failure related to In-Use Encryption.</td> </tr> <tr style="border-bottom-style: solid;"> <td style="border-right-style: solid;"></td> <td style="border-right-style: solid;"><b>MONGOC_ERROR_CLIENT_INVALID_LOAD_BALANCER</b></td> <td>You attempted to connect to a MongoDB server behind a load balancer, but the server does not advertize load balanced support.</td> </tr> <tr style="border-bottom-style: solid;"> <td style="border-right-style: solid;"></td> <td style="border-right-style: solid;"><b>MONGOC_ERROR_CLIENT_NOT_READY</b></td> <td>You attempted to create a client but did not previously call mongoc_init()</td> </tr> <tr style="border-bottom-style: solid;"> <td style="border-right-style: solid;"><b>MONGOC_ERROR_STREAM</b></td> <td style="border-right-style: solid;"><b>MONGOC_ERROR_STREAM_NAME_RESOLUTION</b></td> <td>DNS failure.</td> </tr> <tr style="border-bottom-style: solid;"> <td style="border-right-style: solid;"></td> <td style="border-right-style: solid;"><b>MONGOC_ERROR_STREAM_SOCKET</b></td> <td>Timeout communicating with server, or connection closed.</td> </tr> <tr style="border-bottom-style: solid;"> <td style="border-right-style: solid;"></td> <td style="border-right-style: solid;"><b>MONGOC_ERROR_STREAM_CONNECT</b></td> <td>Failed to connect to server.</td> </tr> <tr style="border-bottom-style: solid;"> <td style="border-right-style: solid;"><b>MONGOC_ERROR_PROTOCOL</b></td> <td style="border-right-style: solid;"><b>MONGOC_ERROR_PROTOCOL_INVALID_REPLY</b></td> <td>Corrupt response from server.</td> </tr> <tr style="border-bottom-style: solid;"> <td style="border-right-style: solid;"></td> <td style="border-right-style: solid;"><b>MONGOC_ERROR_PROTOCOL_BAD_WIRE_VERSION</b></td> <td>The server version is too old or too new to communicate with the driver.</td> </tr> <tr style="border-bottom-style: solid;"> <td style="border-right-style: solid;"><b>MONGOC_ERROR_CURSOR</b></td> <td style="border-right-style: solid;"><b>MONGOC_ERROR_CURSOR_INVALID_CURSOR</b></td> <td>You passed bad arguments to mongoc_collection_find_with_opts(), or you called mongoc_cursor_next() on a completed or failed cursor, or the cursor timed out on the server.</td> </tr> <tr style="border-bottom-style: solid;"> <td style="border-right-style: solid;"></td> <td style="border-right-style: solid;"><b>MONGOC_ERROR_CHANGE_STREAM_NO_RESUME_TOKEN</b></td> <td>A resume token was not returned in a document found with mongoc_change_stream_next()</td> </tr> <tr style="border-bottom-style: solid;"> <td style="border-right-style: solid;"><b>MONGOC_ERROR_QUERY</b></td> <td style="border-right-style: solid;"><b>MONGOC_ERROR_QUERY_FAILURE</b></td> <td>Error API Version 1: Server error from command or query. The server error message is in <b>message</b>.</td> </tr> <tr style="border-bottom-style: solid;"> <td style="border-right-style: solid;"><b>MONGOC_ERROR_SERVER</b></td> <td style="border-right-style: solid;"><b>MONGOC_ERROR_QUERY_FAILURE</b></td> <td>Error API Version 2: Server error from command or query. The server error message is in <b>message</b>.</td> </tr> <tr style="border-bottom-style: solid;"> <td style="border-right-style: solid;"><b>MONGOC_ERROR_SASL</b></td> <td style="border-right-style: solid;">A SASL error code.</td> <td><b>man sasl_errors</b> for a list of codes.</td> </tr> <tr style="border-bottom-style: solid;"> <td style="border-right-style: solid;"><b>MONGOC_ERROR_BSON</b></td> <td style="border-right-style: solid;"><b>MONGOC_ERROR_BSON_INVALID</b></td> <td>You passed an invalid or oversized BSON document as a parameter or the server reply was corrupt.</td> </tr> <tr style="border-bottom-style: solid;"> <td style="border-right-style: solid;"><b>MONGOC_ERROR_NAMESPACE</b></td> <td style="border-right-style: solid;"><b>MONGOC_ERROR_NAMESPACE_INVALID</b></td> <td>You tried to create a collection with an invalid name.</td> </tr> <tr style="border-bottom-style: solid;"> <td style="border-right-style: solid;"><b>MONGOC_ERROR_COMMAND</b></td> <td style="border-right-style: solid;"><b>MONGOC_ERROR_COMMAND_INVALID_ARG</b></td> <td>Many functions set this error code when passed bad parameters. Print the error message for details.</td> </tr> <tr style="border-bottom-style: solid;"> <td style="border-right-style: solid;"></td> <td style="border-right-style: solid;"><b>MONGOC_ERROR_PROTOCOL_BAD_WIRE_VERSION</b></td> <td>You tried to use a command option the server does not support.</td> </tr> <tr style="border-bottom-style: solid;"> <td style="border-right-style: solid;"></td> <td style="border-right-style: solid;"><b>MONGOC_ERROR_DUPLICATE_KEY</b></td> <td>An insert or update failed because because of a duplicate <b>_id</b> or other unique-index violation.</td> </tr> <tr style="border-bottom-style: solid;"> <td style="border-right-style: solid;"></td> <td style="border-right-style: solid;"><b>MONGOC_ERROR_MAX_TIME_MS_EXPIRED</b></td> <td>The operation failed because maxTimeMS expired.</td> </tr> <tr style="border-bottom-style: solid;"> <td style="border-right-style: solid;"></td> <td style="border-right-style: solid;"><b>MONGOC_ERROR_SERVER_SELECTION_INVALID_ID</b></td> <td>The <b>serverId</b> option for an operation conflicts with the pinned server for that operation's client session (denoted by the <b>sessionId</b> option).</td> </tr> <tr style="border-bottom-style: solid;"> <td style="border-right-style: solid;"><b>MONGOC_ERROR_COMMAND</b></td> <td style="border-right-style: solid;">Error code from server &lt;https://github.com/mongodb/mongo/blob/master/src/mongo/base/error_codes.yml&gt;.</td> <td>Error API Version 1: Server error from a command. The server error message is in <b>message</b>.</td> </tr> <tr style="border-bottom-style: solid;"> <td style="border-right-style: solid;"><b>MONGOC_ERROR_SERVER</b></td> <td style="border-right-style: solid;">Error code from server &lt;https://github.com/mongodb/mongo/blob/master/src/mongo/base/error_codes.yml&gt;.</td> <td>Error API Version 2: Server error from a command. The server error message is in <b>message</b>.</td> </tr> <tr style="border-bottom-style: solid;"> <td style="border-right-style: solid;"><b>MONGOC_ERROR_COLLECTION</b></td> <td style="border-right-style: solid;"><b>MONGOC_ERROR_COLLECTION_INSERT_FAILED</b>, <b>MONGOC_ERROR_COLLECTION_UPDATE_FAILED</b>, <b>MONGOC_ERROR_COLLECTION_DELETE_FAILED</b>.</td> <td>Invalid or empty input to mongoc_collection_insert_one(), mongoc_collection_insert_many(), mongoc_collection_update_one(), mongoc_collection_update_many(), mongoc_collection_replace_one(), mongoc_collection_delete_one(), or mongoc_collection_delete_many().</td> </tr> <tr style="border-bottom-style: solid;"> <td style="border-right-style: solid;"><b>MONGOC_ERROR_COLLECTION</b></td> <td style="border-right-style: solid;">Error code from server &lt;https://github.com/mongodb/mongo/blob/master/src/mongo/base/error_codes.yml&gt;.</td> <td>Error API Version 1: Server error from mongoc_collection_insert_one(), mongoc_collection_insert_many(), mongoc_collection_update_one(), mongoc_collection_update_many(), mongoc_collection_replace_one(),</td> </tr> <tr style="border-bottom-style: solid;"> <td style="border-right-style: solid;"><b>MONGOC_ERROR_SERVER</b></td> <td style="border-right-style: solid;">Error code from server &lt;https://github.com/mongodb/mongo/blob/master/src/mongo/base/error_codes.yml&gt;.</td> <td>Error API Version 2: Server error from mongoc_collection_insert_one(), mongoc_collection_insert_many(), mongoc_collection_update_one(), mongoc_collection_update_many(), mongoc_collection_replace_one(),</td> </tr> <tr style="border-bottom-style: solid;"> <td style="border-right-style: solid;"><b>MONGOC_ERROR_GRIDFS</b></td> <td style="border-right-style: solid;"><b>MONGOC_ERROR_GRIDFS_CHUNK_MISSING</b></td> <td>The GridFS file is missing a document in its <b>chunks</b> collection.</td> </tr> <tr style="border-bottom-style: solid;"> <td style="border-right-style: solid;"></td> <td style="border-right-style: solid;"><b>MONGOC_ERROR_GRIDFS_CORRUPT</b></td> <td>A data inconsistency was detected in GridFS.</td> </tr> <tr style="border-bottom-style: solid;"> <td style="border-right-style: solid;"></td> <td style="border-right-style: solid;"><b>MONGOC_ERROR_GRIDFS_INVALID_FILENAME</b></td> <td>You passed a NULL filename to mongoc_gridfs_remove_by_filename().</td> </tr> <tr style="border-bottom-style: solid;"> <td style="border-right-style: solid;"></td> <td style="border-right-style: solid;"><b>MONGOC_ERROR_GRIDFS_PROTOCOL_ERROR</b></td> <td>You called mongoc_gridfs_file_set_id() after mongoc_gridfs_file_save(), or tried to write on a closed GridFS stream.</td> </tr> <tr style="border-bottom-style: solid;"> <td style="border-right-style: solid;"></td> <td style="border-right-style: solid;"><b>MONGOC_ERROR_GRIDFS_BUCKET_FILE_NOT_FOUND</b></td> <td>A GridFS file is missing from <b>files</b> collection.</td> </tr> <tr style="border-bottom-style: solid;"> <td style="border-right-style: solid;"></td> <td style="border-right-style: solid;"><b>MONGOC_ERROR_GRIDFS_BUCKET_STREAM</b></td> <td>An error occurred on a stream created from a GridFS operation like mongoc_gridfs_bucket_upload_from_stream().</td> </tr> <tr style="border-bottom-style: solid;"> <td style="border-right-style: solid;"><b>MONGOC_ERROR_SCRAM</b></td> <td style="border-right-style: solid;"><b>MONGOC_ERROR_SCRAM_PROTOCOL_ERROR</b></td> <td>Failure in SCRAM-SHA-1 or SCRAM-SHA-256 authentication.</td> </tr> <tr style="border-bottom-style: solid;"> <td style="border-right-style: solid;"><b>MONGOC_ERROR_SERVER_SELECTION</b></td> <td style="border-right-style: solid;"><b>MONGOC_ERROR_SERVER_SELECTION_FAILURE</b></td> <td>No replica set member or mongos is available, or none matches your read preference, or you supplied an invalid mongoc_read_prefs_t.</td> </tr> <tr style="border-bottom-style: solid;"> <td style="border-right-style: solid;"><b>MONGOC_ERROR_WRITE_CONCERN</b></td> <td style="border-right-style: solid;">Error code from server &lt;https://github.com/mongodb/mongo/blob/master/src/mongo/base/error_codes.yml&gt;.</td> <td>There was a write concern error or timeout from the server.</td> </tr> <tr style="border-bottom-style: solid;"> <td style="border-right-style: solid;"><b>MONGOC_ERROR_TRANSACTION</b></td> <td style="border-right-style: solid;"><b>MONGOC_ERROR_TRANSACTION_INVALID</b></td> <td>You attempted to start a transaction when one is already in progress, or commit or abort when there is no transaction.</td> </tr> <tr style="border-bottom-style: solid;"> <td style="border-right-style: solid;"><b>MONGOC_ERROR_CLIENT_SIDE_ENCRYPTION</b></td> <td style="border-right-style: solid;">Error code produced by libmongocrypt.</td> <td>An error occurred in the library responsible for In-Use Encryption</td> </tr> <tr style="border-bottom-style: solid;"> <td style="border-right-style: solid;"><b>MONGOC_ERROR_AZURE</b></td> <td style="border-right-style: solid;"><b>MONGOC_ERROR_KMS_SERVER_HTTP</b></td> <td>An Azure HTTP service responded with an error status</td> </tr> <tr style="border-bottom-style: solid;"> <td style="border-right-style: solid;"></td> <td style="border-right-style: solid;"><b>MONGOC_ERROR_KMS_SERVER_BAD_JSON</b></td> <td>An Azure service responded with invalid JSON data</td> </tr> <tr style="border-bottom-style: solid;"> <td style="border-right-style: solid;"><b>MONGOC_ERROR_GCP</b></td> <td style="border-right-style: solid;"><b>MONGOC_ERROR_KMS_SERVER_HTTP</b></td> <td>A GCP HTTP service responded with an error status</td> </tr> <tr> <td style="border-right-style: solid;"></td> <td style="border-right-style: solid;"><b>MONGOC_ERROR_KMS_SERVER_BAD_JSON</b></td> <td>A GCP service responded with invalid JSON data</td> </tr>
</table> <h3>Error Labels</h3>
<p>In some cases your application must make decisions based on what category of error the driver has returned, but these categories do not correspond perfectly to an error domain or code. In such cases, error <i>labels</i> provide a reliable way to determine how your application should respond to an error.</p>
<p>Any C Driver function that has a <b>bson_t</b> &lt;https://www.mongoc.org/libbson/current/bson_t.html&gt; out-parameter named <b>reply</b> may include error labels to the reply, in the form of a BSON field named &quot;errorLabels&quot; containing an array of strings:</p> 
<pre>{ &quot;errorLabels&quot;: [ &quot;TransientTransactionError&quot; ] }
</pre>
<p>Use mongoc_error_has_label() to test if a reply contains a specific label. See mongoc_client_session_start_transaction() for example code that demonstrates the use of error labels in application logic.</p>
<p>The following error labels are currently defined. Future versions of MongoDB may introduce new labels.</p> <h3>TransientTransactionError</h3>
<p>Within a multi-document transaction, certain errors can leave the transaction in an unknown or aborted state. These include write conflicts, primary stepdowns, and network errors. In response, the application should abort the transaction and try the same sequence of operations again in a new transaction.</p> <h3>UnknownTransactionCommitResult</h3>
<p>When mongoc_client_session_commit_transaction() encounters a network error or certain server errors, it is not known whether the transaction was committed. Applications should attempt to commit the transaction again until: the commit succeeds, the commit fails with an error <i>not</i> labeled &quot;UnknownTransactionCommitResult&quot;, or the application chooses to give up.</p> <h3>Setting the Error API Version</h3>
<p>The driver's error reporting began with a design flaw: when the error <i>domain</i> is <b>MONGOC_ERROR_COLLECTION</b>, <b>MONGOC_ERROR_QUERY</b>, or <b>MONGOC_ERROR_COMMAND</b>, the error <i>code</i> might originate from the server or the driver. An application cannot always know where an error originated, and therefore cannot tell what the code means.</p>
<p>For example, if mongoc_collection_update_one() sets the error's domain to <b>MONGOC_ERROR_COLLECTION</b> and its code to 24, the application cannot know whether 24 is the generic driver error code <b>MONGOC_ERROR_COLLECTION_UPDATE_FAILED</b> or the specific server error code &quot;LockTimeout&quot;.</p>
<p>To fix this flaw while preserving backward compatibility, the C Driver 1.4 introduces &quot;Error API Versions&quot;. Version 1, the default Error API Version, maintains the flawed behavior. Version 2 adds a new error domain, <b>MONGOC_ERROR_SERVER</b>. In Version 2, error codes originating on the server always have error domain <b>MONGOC_ERROR_SERVER</b> or <b>MONGOC_ERROR_WRITE_CONCERN</b>. When the driver uses Version 2 the application can always determine the origin and meaning of error codes. New applications should use Version 2, and existing applications should be updated to use Version 2 as well.</p>
<table style="border-style: solid;"> <tr style="border-bottom-style: solid;"> <td style="border-right-style: solid;">Error Source</td> <td style="border-right-style: solid;">API Version 1</td> <td>API Version 2</td> </tr> <tr style="border-bottom-style: solid;"> <td style="border-right-style: solid;">mongoc_cursor_error()</td> <td style="border-right-style: solid;"><b>MONGOC_ERROR_QUERY</b></td> <td><b>MONGOC_ERROR_SERVER</b></td> </tr> <tr style="border-bottom-style: solid;"> <td style="border-right-style: solid;">mongoc_client_command_with_opts(), mongoc_database_command_with_opts(), and other command functions</td> <td style="border-right-style: solid;"><b>MONGOC_ERROR_QUERY</b></td> <td><b>MONGOC_ERROR_SERVER</b></td> </tr> <tr style="border-bottom-style: solid;"> <td style="border-right-style: solid;">mongoc_client_get_database_names_with_opts() and other command helper functions</td> <td style="border-right-style: solid;"><b>MONGOC_ERROR_QUERY</b></td> <td><b>MONGOC_ERROR_SERVER</b></td> </tr> <tr style="border-bottom-style: solid;"> <td style="border-right-style: solid;">mongoc_collection_insert_one() mongoc_collection_insert_many() mongoc_collection_update_one() mongoc_collection_update_many() mongoc_collection_replace_one() mongoc_collection_delete_one() mongoc_collection_delete_many()</td> <td style="border-right-style: solid;"><b>MONGOC_ERROR_COMMAND</b></td> <td><b>MONGOC_ERROR_SERVER</b></td> </tr> <tr style="border-bottom-style: solid;"> <td style="border-right-style: solid;">mongoc_bulk_operation_execute()</td> <td style="border-right-style: solid;"><b>MONGOC_ERROR_COMMAND</b></td> <td><b>MONGOC_ERROR_SERVER</b></td> </tr> <tr> <td style="border-right-style: solid;">Write-concern timeout</td> <td style="border-right-style: solid;"><b>MONGOC_ERROR_WRITE_CONCERN</b></td> <td><b>MONGOC_ERROR_WRITE_CONCERN</b></td> </tr>
</table>
<p>The Error API Versions are defined with <b>MONGOC_ERROR_API_VERSION_LEGACY</b> and <b>MONGOC_ERROR_API_VERSION_2</b>. Set the version with mongoc_client_set_error_api() or mongoc_client_pool_set_error_api().</p>
<p><b>See also:</b></p> <pre>MongoDB Server Error Codes &lt;https://github.com/mongodb/mongo/blob/master/src/mongo/base/error_codes.yml&gt;</pre>

<h3>Object Lifecycle</h3>
<p>This page documents the order of creation and destruction for libmongoc's main struct types.</p> <h3>Clients and pools</h3>
<p>Call mongoc_init() once, before calling any other libmongoc functions, and call mongoc_cleanup() once before your program exits.</p>
<p>A program that uses libmongoc from multiple threads should create a mongoc_client_pool_t with mongoc_client_pool_new(). Each thread acquires a mongoc_client_t from the pool with mongoc_client_pool_pop() and returns it with mongoc_client_pool_push() when the thread is finished using it. To destroy the pool, first return all clients, then call mongoc_client_pool_destroy().</p>
<p>If your program uses libmongoc from only one thread, create a mongoc_client_t directly with mongoc_client_new() or mongoc_client_new_from_uri(). Destroy it with mongoc_client_destroy().</p> <h3>Databases, collections, and related objects</h3>
<p>You can create a mongoc_database_t or mongoc_collection_t from a mongoc_client_t, and create a mongoc_cursor_t or mongoc_bulk_operation_t from a mongoc_collection_t.</p>
<p>Each of these objects must be destroyed before the client they were created from, but their lifetimes are otherwise independent.</p> <h3>GridFS objects</h3>
<p>You can create a mongoc_gridfs_t from a mongoc_client_t, create a mongoc_gridfs_file_t or mongoc_gridfs_file_list_t from a mongoc_gridfs_t, create a mongoc_gridfs_file_t from a mongoc_gridfs_file_list_t, and create a mongoc_stream_t from a mongoc_gridfs_file_t.</p>
<p>Each of these objects depends on the object it was created from. Always destroy GridFS objects in the reverse of the order they were created. The sole exception is that a mongoc_gridfs_file_t need not be destroyed before the mongoc_gridfs_file_list_t it was created from.</p> <h3>GridFS bucket objects</h3>
<p>Create mongoc_gridfs_bucket_t with a mongoc_database_t derived from a mongoc_client_t. The mongoc_database_t is independent from the mongoc_gridfs_bucket_t. But the mongoc_client_t must outlive the mongoc_gridfs_bucket_t.</p>
<p>A mongoc_stream_t may be created from the mongoc_gridfs_bucket_t. The mongoc_gridfs_bucket_t must outlive the mongoc_stream_t.</p> <h3>Sessions</h3>
<p>Start a session with mongoc_client_start_session(), use the session for a sequence of operations and multi-document transactions, then free it with mongoc_client_session_destroy(). Any mongoc_cursor_t or mongoc_change_stream_t using a session must be destroyed before the session, and a session must be destroyed before the mongoc_client_t it came from.</p>
<p>By default, sessions are causally consistent &lt;https://www.mongodb.com/docs/manual/core/read-isolation-consistency-recency/#causal-consistency&gt;. To disable causal consistency, before starting a session create a mongoc_session_opt_t with mongoc_session_opts_new() and call mongoc_session_opts_set_causal_consistency(), then free the struct with mongoc_session_opts_destroy().</p>
<p>Unacknowledged writes are prohibited with sessions.</p>
<p>A mongoc_client_session_t must be used by only one thread at a time. Due to session pooling, mongoc_client_start_session() may return a session that has been idle for some time and is about to be closed after its idle timeout. Use the session within one minute of acquiring it to refresh the session and avoid a timeout.</p> <h3>Client Side Encryption</h3>
<p>When configuring a mongoc_client_t for automatic encryption via mongoc_client_enable_auto_encryption(), if a separate key vault client is set in the options (via mongoc_auto_encryption_opts_set_keyvault_client()) the key vault client must outlive the encrypted client.</p>
<p>When configuring a mongoc_client_pool_t for automatic encryption via mongoc_client_pool_enable_auto_encryption(), if a separate key vault client pool is set in the options (via mongoc_auto_encryption_opts_set_keyvault_client_pool()) the key vault client pool must outlive the encrypted client pool.</p>
<p>When creating a mongoc_client_encryption_t, the configured key vault client (set via mongoc_client_encryption_opts_set_keyvault_client()) must outlive the mongoc_client_encryption_t.</p> <h3>GridFS</h3>
<p>The C driver includes two APIs for GridFS.</p>
<p>The older API consists of mongoc_gridfs_t and its derivatives. It contains deprecated API, does not support read preferences, and is not recommended in new applications. It does not conform to the MongoDB GridFS specification &lt;https://github.com/mongodb/specifications/blob/master/source/gridfs/gridfs-spec.md&gt;.</p>
<p>The newer API consists of mongoc_gridfs_bucket_t and allows uploading/downloading through derived mongoc_stream_t objects. It conforms to the MongoDB GridFS specification &lt;https://github.com/mongodb/specifications/blob/master/source/gridfs/gridfs-spec.md&gt;.</p>
<p>There is not always a straightforward upgrade path from an application built with mongoc_gridfs_t to mongoc_gridfs_bucket_t (e.g. a mongoc_gridfs_file_t provides functions to seek but mongoc_stream_t does not). But users are encouraged to upgrade when possible.</p> <h3>mongoc_auto_encryption_opts_t</h3>
<p>Options for enabling automatic encryption and decryption for In-Use Encryption &lt;https://www.mongodb.com/docs/languages/c/c-driver/current/security/in-use-encryption&gt;.</p> <h3>Synopsis</h3> 
<pre>typedef struct _mongoc_auto_encryption_opts_t mongoc_auto_encryption_opts_t;
</pre>
<p><b>See also:</b></p> <pre>In-Use Encryption &lt;https://www.mongodb.com/docs/languages/c/c-driver/current/security/in-use-encryption&gt;</pre>

<h3>mongoc_bulkwrite_t</h3> <h3>Synopsis</h3> 
<pre>typedef struct _mongoc_bulkwrite_t mongoc_bulkwrite_t;
</pre>
<h3>Description</h3>
<p>mongoc_bulkwrite_t provides an abstraction for submitting multiple write operations as a single batch.</p>
<p>After adding all of the write operations to the mongoc_bulkwrite_t, call mongoc_bulkwrite_execute() to execute the operation.</p>
<p><b>Warning:</b></p> <p>It is only valid to call mongoc_bulkwrite_execute() once. The mongoc_bulkwrite_t must be destroyed afterwards.</p><p><b>Note:</b></p> <p>If using MongoDB server 8.0+, prefer mongoc_bulkwrite_t over mongoc_bulk_operation_t to reduce network round trips.</p><p>mongoc_bulkwrite_t uses the <b>bulkWrite</b> server command introduced in MongoDB server 8.0. <b>bulkWrite</b> command supports insert, update, and delete operations in the same payload. <b>bulkWrite</b> supports use of multiple collection namespaces in the same payload.</p>
<p>mongoc_bulk_operation_t uses the <b>insert</b>, <b>update</b> and <b>delete</b> server commands available in all current MongoDB server versions. Write operations are grouped by type (insert, update, delete) and sent in separate commands. Only one collection may be specified per bulk write.</p>
<h3>mongoc_bulkwriteopts_t</h3> <h3>Synopsis</h3> 
<pre>typedef struct _mongoc_bulkwriteopts_t mongoc_bulkwriteopts_t;
</pre>
<h3>mongoc_bulkwriteresult_t</h3> <h3>Synopsis</h3> 
<pre>typedef struct _mongoc_bulkwriteresult_t mongoc_bulkwriteresult_t;
</pre>
<h3>mongoc_bulkwriteexception_t</h3> <h3>Synopsis</h3> 
<pre>typedef struct _mongoc_bulkwriteexception_t mongoc_bulkwriteexception_t;
</pre>
<h3>mongoc_bulkwrite_check_acknowledged_t</h3> <h3>Synopsis</h3> 
<pre>typedef struct {
   bool is_ok;           // true if no error
   bool is_acknowledged; // true if the previous call to `mongoc_bulkwrite_execute` used an acknowledged write concern
} mongoc_bulkwrite_check_acknowledged_t;
</pre>
<h3>Description</h3>
<p>mongoc_bulkwrite_check_acknowledged_t is returned by mongoc_bulkwrite_check_acknowledged().</p>
<p><b>is_ok</b> is <b>false</b> if there was no previous call to mongoc_bulkwrite_execute() or if execution failed before the write concern could be determined.</p>
<p><b>is_acknowledged</b> is <b>true</b> if the previous mongoc_bulkwrite_execute() call used an acknowledged write concern.</p> <h3>mongoc_bulkwrite_serverid_t</h3> <h3>Synopsis</h3> 
<pre>typedef struct {
   bool is_ok;        // true if no error
   uint32_t serverid; // the server ID last used in `mongoc_bulkwrite_execute`
} mongoc_bulkwrite_serverid_t;
</pre>
<h3>Description</h3>
<p>mongoc_bulkwrite_serverid_t is returned by mongoc_bulkwrite_serverid().</p>
<p><b>is_ok</b> is <b>false</b> if there was no previous call to mongoc_bulkwrite_execute() or if execution failed.</p>
<p><b>serverid</b> is the server ID last used in mongoc_bulkwrite_execute().</p> <h3>mongoc_bulk_operation_t</h3>
<p>Bulk Write Operations</p> <h3>Synopsis</h3> 
<pre>typedef struct _mongoc_bulk_operation_t mongoc_bulk_operation_t;
</pre>
<h3>Description</h3>
<p>mongoc_bulk_operation_t provides an abstraction for submitting multiple write operations as a single batch.</p>
<p>After adding all of the write operations to the mongoc_bulk_operation_t, call mongoc_bulk_operation_execute() to execute the operation.</p>
<p><b>Warning:</b></p> <p>It is only valid to call mongoc_bulk_operation_execute() once. The <b>mongoc_bulk_operation_t</b> must be destroyed afterwards.</p><p><b>See also:</b></p> <pre>Bulk Write Operations &lt;https://www.mongodb.com/docs/languages/c/c-driver/current/libmongoc/guides/bulk/&gt;
mongoc_bulkwrite_t</pre>

<p><b>Note:</b></p> <p>If using MongoDB server 8.0+, prefer mongoc_bulkwrite_t over mongoc_bulk_operation_t to reduce network round trips.</p><p>mongoc_bulkwrite_t uses the <b>bulkWrite</b> server command introduced in MongoDB server 8.0. <b>bulkWrite</b> command supports insert, update, and delete operations in the same payload. <b>bulkWrite</b> supports use of multiple collection namespaces in the same payload.</p>
<p>mongoc_bulk_operation_t uses the <b>insert</b>, <b>update</b> and <b>delete</b> server commands available in all current MongoDB server versions. Write operations are grouped by type (insert, update, delete) and sent in separate commands. Only one collection may be specified per bulk write.</p>
<h3>mongoc_change_stream_t</h3> <h3>Synopsis</h3> 
<pre>#include &lt;mongoc/mongoc.h&gt;
typedef struct _mongoc_change_stream_t mongoc_change_stream_t;
</pre>
<p>mongoc_change_stream_t is a handle to a change stream. A collection change stream can be obtained using mongoc_collection_watch().</p>
<p>It is recommended to use a mongoc_change_stream_t and its functions instead of a raw aggregation with a <b>$changeStream</b> stage. For more information see the MongoDB Manual Entry on Change Streams &lt;https://www.mongodb.com/docs/manual/changeStreams&gt;.</p> <h3>Example</h3>
<p>example-collection-watch.c</p> 
<pre>#include &lt;mongoc/mongoc.h&gt;
int
main(void)
{
   bson_t empty = BSON_INITIALIZER;
   const bson_t *doc;
   bson_t *to_insert = BCON_NEW(&quot;x&quot;, BCON_INT32(1));
   const bson_t *err_doc;
   bson_error_t error;
   const char *uri_string;
   mongoc_uri_t *uri;
   mongoc_client_t *client;
   mongoc_collection_t *coll;
   mongoc_change_stream_t *stream;
   mongoc_write_concern_t *wc = mongoc_write_concern_new();
   bson_t opts = BSON_INITIALIZER;
   bool r;
   mongoc_init();
   uri_string = &quot;mongodb://&quot;
                &quot;localhost:27017,localhost:27018,localhost:&quot;
                &quot;27019/db?replicaSet=rs0&quot;;
   uri = mongoc_uri_new_with_error(uri_string, &amp;error);
   if (!uri) {
      fprintf(stderr,
              &quot;failed to parse URI:\n&quot;
              &quot;error message: %s\n&quot;,
              error.message);
      return EXIT_FAILURE;
   }
   client = mongoc_client_new_from_uri(uri);
   if (!client) {
      return EXIT_FAILURE;
   }
   coll = mongoc_client_get_collection(client, &quot;db&quot;, &quot;coll&quot;);
   stream = mongoc_collection_watch(coll, &amp;empty, NULL);
   mongoc_write_concern_set_wmajority(wc, 10000);
   mongoc_write_concern_append(wc, &amp;opts);
   r = mongoc_collection_insert_one(coll, to_insert, &amp;opts, NULL, &amp;error);
   if (!r) {
      fprintf(stderr, &quot;Error: %s\n&quot;, error.message);
      return EXIT_FAILURE;
   }
   while (mongoc_change_stream_next(stream, &amp;doc)) {
      char *as_json = bson_as_relaxed_extended_json(doc, NULL);
      fprintf(stderr, &quot;Got document: %s\n&quot;, as_json);
      bson_free(as_json);
   }
   if (mongoc_change_stream_error_document(stream, &amp;error, &amp;err_doc)) {
      if (!bson_empty(err_doc)) {
         fprintf(stderr, &quot;Server Error: %s\n&quot;, bson_as_relaxed_extended_json(err_doc, NULL));
      } else {
         fprintf(stderr, &quot;Client Error: %s\n&quot;, error.message);
      }
      return EXIT_FAILURE;
   }
   bson_destroy(to_insert);
   mongoc_write_concern_destroy(wc);
   bson_destroy(&amp;opts);
   mongoc_change_stream_destroy(stream);
   mongoc_collection_destroy(coll);
   mongoc_uri_destroy(uri);
   mongoc_client_destroy(client);
   mongoc_cleanup();
   return EXIT_SUCCESS;
}
</pre>
<h3>Starting and Resuming</h3>
<p>All <b>watch</b> functions accept several options to indicate where a change stream should start returning changes from: <b>resumeAfter</b>, <b>startAfter</b>, and <b>startAtOperationTime</b>.</p>
<p>All changes returned by mongoc_change_stream_next() include a resume token in the <b>_id</b> field. MongoDB 4.2 also includes an additional resume token in each &quot;aggregate&quot; and &quot;getMore&quot; command response, which points to the end of that response's batch. The current token is automatically cached by libmongoc. In the event of an error, libmongoc attempts to recreate the change stream starting where it left off by passing the cached resume token. libmongoc only attempts to resume once, but client applications can access the cached resume token with mongoc_change_stream_get_resume_token() and use it for their own resume logic by passing it as either the <b>resumeAfter</b> or <b>startAfter</b> option.</p>
<p>Additionally, change streams can start returning changes at an operation time by using the <b>startAtOperationTime</b> field. This can be the timestamp returned in the <b>operationTime</b> field of a command reply.</p>
<p><b>resumeAfter</b>, <b>startAfter</b>, and <b>startAtOperationTime</b> are mutually exclusive options. Setting more than one will result in a server error.</p>
<p>The following example implements custom resuming logic, persisting the resume token in a file.</p>
<p>example-resume.c</p> 
<pre>#include &lt;mongoc/mongoc.h&gt;
/* An example implementation of custom resume logic in a change stream.
 * example-resume starts a client-wide change stream and persists the resume
 * token in a file &quot;resume-token.json&quot;. On restart, if &quot;resume-token.json&quot;
 * exists, the change stream starts watching after the persisted resume token.
 *
 * This behavior allows a user to exit example-resume, and restart it later
 * without missing any change events.
 */
#include &lt;unistd.h&gt;
static const char *RESUME_TOKEN_PATH = &quot;resume-token.json&quot;;
static bool
_save_resume_token(const bson_t *doc)
{
   FILE *file_stream;
   bson_iter_t iter;
   bson_t resume_token_doc;
   char *as_json = NULL;
   size_t as_json_len;
   const bson_value_t *resume_token;
   if (!bson_iter_init_find(&amp;iter, doc, &quot;_id&quot;)) {
      fprintf(stderr, &quot;reply does not contain operationTime.&quot;);
      return false;
   }
   resume_token = bson_iter_value(&amp;iter);
   /* store the resume token in a document, { resumeAfter: &lt;resume token&gt; }
    * which we can later append easily. */
   file_stream = fopen(RESUME_TOKEN_PATH, &quot;w+&quot;);
   if (!file_stream) {
      fprintf(stderr, &quot;failed to open %s for writing\n&quot;, RESUME_TOKEN_PATH);
      return false;
   }
   bson_init(&amp;resume_token_doc);
   BSON_APPEND_VALUE(&amp;resume_token_doc, &quot;resumeAfter&quot;, resume_token);
   as_json = bson_as_canonical_extended_json(&amp;resume_token_doc, &amp;as_json_len);
   bson_destroy(&amp;resume_token_doc);
   size_t n_written = 0;
   while (n_written &lt; as_json_len) {
      ssize_t r = fwrite((void *)(as_json + n_written), sizeof(char), as_json_len - n_written, file_stream);
      if (r == -1) {
         fprintf(stderr, &quot;failed to write to %s\n&quot;, RESUME_TOKEN_PATH);
         bson_free(as_json);
         fclose(file_stream);
         return false;
      }
      n_written += r;
   }
   bson_free(as_json);
   fclose(file_stream);
   return true;
}
bool
_load_resume_token(bson_t *opts)
{
   bson_error_t error;
   bson_json_reader_t *reader;
   bson_t doc;
   /* if the file does not exist, skip. */
   if (-1 == access(RESUME_TOKEN_PATH, R_OK)) {
      return true;
   }
   reader = bson_json_reader_new_from_file(RESUME_TOKEN_PATH, &amp;error);
   if (!reader) {
      fprintf(stderr, &quot;failed to open %s for reading: %s\n&quot;, RESUME_TOKEN_PATH, error.message);
      return false;
   }
   bson_init(&amp;doc);
   if (-1 == bson_json_reader_read(reader, &amp;doc, &amp;error)) {
      fprintf(stderr, &quot;failed to read doc from %s\n&quot;, RESUME_TOKEN_PATH);
      bson_destroy(&amp;doc);
      bson_json_reader_destroy(reader);
      return false;
   }
   printf(&quot;found cached resume token in %s, resuming change stream.\n&quot;, RESUME_TOKEN_PATH);
   bson_concat(opts, &amp;doc);
   bson_destroy(&amp;doc);
   bson_json_reader_destroy(reader);
   return true;
}
int
main(void)
{
   int exit_code = EXIT_FAILURE;
   const char *uri_string;
   mongoc_uri_t *uri = NULL;
   bson_error_t error;
   mongoc_client_t *client = NULL;
   bson_t pipeline = BSON_INITIALIZER;
   bson_t opts = BSON_INITIALIZER;
   mongoc_change_stream_t *stream = NULL;
   const bson_t *doc;
   const int max_time = 30; /* max amount of time, in seconds, that
                               mongoc_change_stream_next can block. */
   mongoc_init();
   uri_string = &quot;mongodb://localhost:27017/db?replicaSet=rs0&quot;;
   uri = mongoc_uri_new_with_error(uri_string, &amp;error);
   if (!uri) {
      fprintf(stderr,
              &quot;failed to parse URI:\n&quot;
              &quot;error message: %s\n&quot;,
              error.message);
      goto cleanup;
   }
   client = mongoc_client_new_from_uri(uri);
   if (!client) {
      goto cleanup;
   }
   if (!_load_resume_token(&amp;opts)) {
      goto cleanup;
   }
   BSON_APPEND_INT64(&amp;opts, &quot;maxAwaitTimeMS&quot;, max_time * 1000);
   printf(&quot;listening for changes on the client (max %d seconds).\n&quot;, max_time);
   stream = mongoc_client_watch(client, &amp;pipeline, &amp;opts);
   while (mongoc_change_stream_next(stream, &amp;doc)) {
      char *as_json;
      as_json = bson_as_canonical_extended_json(doc, NULL);
      printf(&quot;change received: %s\n&quot;, as_json);
      bson_free(as_json);
      if (!_save_resume_token(doc)) {
         goto cleanup;
      }
   }
   exit_code = EXIT_SUCCESS;
cleanup:
   mongoc_uri_destroy(uri);
   bson_destroy(&amp;pipeline);
   bson_destroy(&amp;opts);
   mongoc_change_stream_destroy(stream);
   mongoc_client_destroy(client);
   mongoc_cleanup();
   return exit_code;
}
</pre>
<p>The following example shows using <b>startAtOperationTime</b> to synchronize a change stream with another operation.</p>
<p>example-start-at-optime.c</p> 
<pre>/* An example of starting a change stream with startAtOperationTime. */
#include &lt;mongoc/mongoc.h&gt;
int
main(void)
{
   int exit_code = EXIT_FAILURE;
   const char *uri_string;
   mongoc_uri_t *uri = NULL;
   bson_error_t error;
   mongoc_client_t *client = NULL;
   mongoc_collection_t *coll = NULL;
   bson_t pipeline = BSON_INITIALIZER;
   bson_t opts = BSON_INITIALIZER;
   mongoc_change_stream_t *stream = NULL;
   bson_iter_t iter;
   const bson_t *doc;
   bson_value_t cached_operation_time = {0};
   int i;
   bool r;
   mongoc_init();
   uri_string = &quot;mongodb://localhost:27017/db?replicaSet=rs0&quot;;
   uri = mongoc_uri_new_with_error(uri_string, &amp;error);
   if (!uri) {
      fprintf(stderr,
              &quot;failed to parse URI:\n&quot;
              &quot;error message: %s\n&quot;,
              error.message);
      goto cleanup;
   }
   client = mongoc_client_new_from_uri(uri);
   if (!client) {
      goto cleanup;
   }
   /* insert five documents. */
   coll = mongoc_client_get_collection(client, &quot;db&quot;, &quot;coll&quot;);
   for (i = 0; i &lt; 5; i++) {
      bson_t reply;
      bson_t *insert_cmd = BCON_NEW(&quot;insert&quot;, &quot;coll&quot;, &quot;documents&quot;, &quot;[&quot;, &quot;{&quot;, &quot;x&quot;, BCON_INT64(i), &quot;}&quot;, &quot;]&quot;);
      r = mongoc_collection_write_command_with_opts(coll, insert_cmd, NULL, &amp;reply, &amp;error);
      bson_destroy(insert_cmd);
      if (!r) {
         bson_destroy(&amp;reply);
         fprintf(stderr, &quot;failed to insert: %s\n&quot;, error.message);
         goto cleanup;
      }
      if (i == 0) {
         /* cache the operation time in the first reply. */
         if (bson_iter_init_find(&amp;iter, &amp;reply, &quot;operationTime&quot;)) {
            bson_value_copy(bson_iter_value(&amp;iter), &amp;cached_operation_time);
         } else {
            fprintf(stderr, &quot;reply does not contain operationTime.&quot;);
            bson_destroy(&amp;reply);
            goto cleanup;
         }
      }
      bson_destroy(&amp;reply);
   }
   /* start a change stream at the first returned operationTime. */
   BSON_APPEND_VALUE(&amp;opts, &quot;startAtOperationTime&quot;, &amp;cached_operation_time);
   stream = mongoc_collection_watch(coll, &amp;pipeline, &amp;opts);
   /* since the change stream started at the operation time of the first
    * insert, the five inserts are returned. */
   printf(&quot;listening for changes on db.coll:\n&quot;);
   while (mongoc_change_stream_next(stream, &amp;doc)) {
      char *as_json;
      as_json = bson_as_canonical_extended_json(doc, NULL);
      printf(&quot;change received: %s\n&quot;, as_json);
      bson_free(as_json);
   }
   exit_code = EXIT_SUCCESS;
cleanup:
   mongoc_uri_destroy(uri);
   bson_destroy(&amp;pipeline);
   bson_destroy(&amp;opts);
   if (cached_operation_time.value_type) {
      bson_value_destroy(&amp;cached_operation_time);
   }
   mongoc_change_stream_destroy(stream);
   mongoc_collection_destroy(coll);
   mongoc_client_destroy(client);
   mongoc_cleanup();
   return exit_code;
}
</pre>
<h3>mongoc_client_encryption_t</h3> <h3>Synopsis</h3> 
<pre>typedef struct _mongoc_client_encryption_t mongoc_client_encryption_t;
</pre>
<p><b>mongoc_client_encryption_t</b> provides utility functions for In-Use Encryption &lt;https://www.mongodb.com/docs/languages/c/c-driver/current/security/in-use-encryption&gt;.</p> <h3>Thread Safety</h3>
<p>mongoc_client_encryption_t is NOT thread-safe and should only be used in the same thread as the mongoc_client_t that is configured via mongoc_client_encryption_opts_set_keyvault_client().</p> <h3>Lifecycle</h3>
<p>The key vault client, configured via mongoc_client_encryption_opts_set_keyvault_client(), must outlive the mongoc_client_encryption_t.</p>
<p><b>See also:</b></p> <pre>mongoc_client_enable_auto_encryption()</pre>

<pre>mongoc_client_pool_enable_auto_encryption()</pre>

<pre>In-Use Encryption &lt;https://www.mongodb.com/docs/languages/c/c-driver/current/security/in-use-encryption&gt; for libmongoc</pre>

<pre>The MongoDB Manual for Client-Side Field Level Encryption &lt;https://www.mongodb.com/docs/manual/core/security-client-side-encryption/&gt;</pre>

<pre>The MongoDB Manual for Queryable Encryption &lt;https://www.mongodb.com/docs/manual/core/queryable-encryption/&gt;</pre>

<h3>mongoc_client_encryption_datakey_opts_t</h3> <h3>Synopsis</h3> 
<pre>typedef struct _mongoc_client_encryption_datakey_opts_t mongoc_client_encryption_datakey_opts_t;
</pre>
<p>Used to set options for mongoc_client_encryption_create_datakey().</p>
<p><b>See also:</b></p> <pre>mongoc_client_encryption_create_datakey()</pre>

<h3>mongoc_client_encryption_rewrap_many_datakey_result_t</h3> <h3>Synopsis</h3> 
<pre>typedef struct _mongoc_client_encryption_rewrap_many_datakey_result_t
   mongoc_client_encryption_rewrap_many_datakey_result_t;
</pre>
<p>Used to access the result of mongoc_client_encryption_rewrap_many_datakey().</p>
<p><b>See also:</b></p> <pre>mongoc_client_encryption_rewrap_many_datakey()</pre>

<h3>mongoc_client_encryption_encrypt_opts_t</h3> <h3>Synopsis</h3> 
<pre>typedef struct _mongoc_client_encryption_encrypt_opts_t mongoc_client_encryption_encrypt_opts_t;
</pre>
<p>Used to set options for mongoc_client_encryption_encrypt().</p>
<p><b>See also:</b></p> <pre>mongoc_client_encryption_encrypt()</pre>

<h3>mongoc_client_encryption_encrypt_string_opts_t</h3> <h3>Synopsis</h3> 
<pre>typedef struct _mongoc_client_encryption_encrypt_string_opts_t mongoc_client_encryption_encrypt_string_opts_t;
</pre>
<p>Changed in version 2.4.0: Renamed from the now-deprecated <b>text</b> API.</p>

<p>StringOpts specifies index options for a Queryable Encryption field supporting &quot;string&quot; queries. Used to set options for mongoc_client_encryption_encrypt().</p>
<p>Case sensitive and diacritic sensitive must be set. If prefix or suffix are set, substring must not be set.</p>
<p><b>See also:</b></p> <pre>mongoc_client_encryption_encrypt()
mongoc_client_encryption_encrypt_opts_t</pre>

<h3>mongoc_client_encryption_encrypt_range_opts_t</h3> <h3>Synopsis</h3> 
<pre>typedef struct _mongoc_client_encryption_encrypt_range_opts_t mongoc_client_encryption_encrypt_range_opts_t;
</pre>
<p>Added in version 1.24.0.</p>

<p>RangeOpts specifies index options for a Queryable Encryption field supporting &quot;range&quot; queries. Used to set options for mongoc_client_encryption_encrypt().</p>
<p>The options min, max, trim factor, sparsity, and range must match the values set in the encryptedFields of the destination collection.</p>
<p>For double and decimal128 fields, min/max/precision must all be set, or all be unset.</p>
<p><b>See also:</b></p> <pre>mongoc_client_encryption_encrypt()
mongoc_client_encryption_encrypt_opts_t</pre>

<h3>mongoc_client_encryption_opts_t</h3> <h3>Synopsis</h3> 
<pre>typedef struct _mongoc_client_encryption_opts_t mongoc_client_encryption_opts_t;
</pre>
<p>Used to set options for mongoc_client_encryption_new().</p>
<p><b>See also:</b></p> <pre>mongoc_client_encryption_new()</pre>

<h3>mongoc_client_pool_t</h3>
<p>A connection pool for multi-threaded programs. See Connection Pooling &lt;https://www.mongodb.com/docs/languages/c/c-driver/current/connect/connection-pools/.&gt;.</p> <h3>Synopsis</h3> 
<pre>typedef struct _mongoc_client_pool_t mongoc_client_pool_t
</pre>
<p><b>mongoc_client_pool_t</b> is the basis for multi-threading in the MongoDB C driver. Since mongoc_client_t structures are not thread-safe, this structure is used to retrieve a new mongoc_client_t for a given thread. This structure <i>is thread-safe</i>, except for its destructor method, mongoc_client_pool_destroy(), which <i>is not thread-safe</i> and must only be called from one thread.</p> <h3>Example</h3>
<p>example-pool.c</p> 
<pre>/* gcc example-pool.c -o example-pool $(pkg-config --cflags --libs
 * libmongoc-1.0) */
/* ./example-pool [CONNECTION_STRING] */
#include &lt;mongoc/mongoc.h&gt;
#include &lt;pthread.h&gt;
#include &lt;stdio.h&gt;
static pthread_mutex_t mutex;
static bool in_shutdown = false;
static void *
worker(void *data)
{
   mongoc_client_pool_t *pool = data;
   mongoc_client_t *client;
   bson_t ping = BSON_INITIALIZER;
   bson_error_t error;
   bool r;
   BSON_APPEND_INT32(&amp;ping, &quot;ping&quot;, 1);
   while (true) {
      client = mongoc_client_pool_pop(pool);
      /* Do something with client. If you are writing an HTTP server, you
       * probably only want to hold onto the client for the portion of the
       * request performing database queries.
       */
      r = mongoc_client_command_simple(client, &quot;admin&quot;, &amp;ping, NULL, NULL, &amp;error);
      if (!r) {
         fprintf(stderr, &quot;%s\n&quot;, error.message);
      }
      mongoc_client_pool_push(pool, client);
      pthread_mutex_lock(&amp;mutex);
      if (in_shutdown || !r) {
         pthread_mutex_unlock(&amp;mutex);
         break;
      }
      pthread_mutex_unlock(&amp;mutex);
   }
   bson_destroy(&amp;ping);
   return NULL;
}
int
main(int argc, char *argv[])
{
   const char *uri_string = &quot;mongodb://127.0.0.1/?appname=pool-example&quot;;
   mongoc_uri_t *uri;
   bson_error_t error;
   mongoc_client_pool_t *pool;
   pthread_t threads[10];
   unsigned i;
   void *ret;
   pthread_mutex_init(&amp;mutex, NULL);
   mongoc_init();
   if (argc &gt; 1) {
      uri_string = argv[1];
   }
   uri = mongoc_uri_new_with_error(uri_string, &amp;error);
   if (!uri) {
      fprintf(stderr,
              &quot;failed to parse URI:\n&quot;
              &quot;error message: %s\n&quot;,
              error.message);
      return EXIT_FAILURE;
   }
   pool = mongoc_client_pool_new(uri);
   mongoc_client_pool_set_error_api(pool, 2);
   for (i = 0; i &lt; 10; i++) {
      pthread_create(&amp;threads[i], NULL, worker, pool);
   }
   sleep(10);
   pthread_mutex_lock(&amp;mutex);
   in_shutdown = true;
   pthread_mutex_unlock(&amp;mutex);
   for (i = 0; i &lt; 10; i++) {
      pthread_join(threads[i], &amp;ret);
   }
   mongoc_client_pool_destroy(pool);
   mongoc_uri_destroy(uri);
   mongoc_cleanup();
   return EXIT_SUCCESS;
}
</pre>
<h3>mongoc_client_session_t</h3>
<p>Use a session for a sequence of operations, optionally with causal consistency. See the MongoDB Manual Entry for Causal Consistency &lt;https://www.mongodb.com/docs/manual/core/read-isolation-consistency-recency/#causal-consistency&gt;.</p> <h3>Synopsis</h3>
<p>Start a session with mongoc_client_start_session(), use the session for a sequence of operations and multi-document transactions, then free it with mongoc_client_session_destroy(). Any mongoc_cursor_t or mongoc_change_stream_t using a session must be destroyed before the session, and a session must be destroyed before the mongoc_client_t it came from.</p>
<p>By default, sessions are causally consistent &lt;https://www.mongodb.com/docs/manual/core/read-isolation-consistency-recency/#causal-consistency&gt;. To disable causal consistency, before starting a session create a mongoc_session_opt_t with mongoc_session_opts_new() and call mongoc_session_opts_set_causal_consistency(), then free the struct with mongoc_session_opts_destroy().</p>
<p>Unacknowledged writes are prohibited with sessions.</p>
<p>A mongoc_client_session_t must be used by only one thread at a time. Due to session pooling, mongoc_client_start_session() may return a session that has been idle for some time and is about to be closed after its idle timeout. Use the session within one minute of acquiring it to refresh the session and avoid a timeout.</p> <h3>Fork Safety</h3>
<p>A mongoc_client_session_t is only usable in the parent process after a fork. The child process must call mongoc_client_reset() on the <b>client</b> field.</p> <h3>Example</h3>
<p>example-session.c</p> 
<pre>/* gcc example-session.c -o example-session \
 *     $(pkg-config --cflags --libs libmongoc-1.0) */
/* ./example-session [CONNECTION_STRING] */
#include &lt;mongoc/mongoc.h&gt;
#include &lt;stdio.h&gt;
int
main(int argc, char *argv[])
{
   int exit_code = EXIT_FAILURE;
   mongoc_client_t *client = NULL;
   const char *uri_string = &quot;mongodb://127.0.0.1/?appname=session-example&quot;;
   mongoc_uri_t *uri = NULL;
   mongoc_client_session_t *client_session = NULL;
   mongoc_collection_t *collection = NULL;
   bson_error_t error;
   bson_t *selector = NULL;
   bson_t *update = NULL;
   bson_t *update_opts = NULL;
   bson_t *find_opts = NULL;
   mongoc_read_prefs_t *secondary = NULL;
   mongoc_cursor_t *cursor = NULL;
   const bson_t *doc;
   char *str;
   bool r;
   mongoc_init();
   if (argc &gt; 1) {
      uri_string = argv[1];
   }
   uri = mongoc_uri_new_with_error(uri_string, &amp;error);
   if (!uri) {
      fprintf(stderr,
              &quot;failed to parse URI:\n&quot;
              &quot;error message: %s\n&quot;,
              error.message);
      goto done;
   }
   client = mongoc_client_new_from_uri(uri);
   if (!client) {
      goto done;
   }
   mongoc_client_set_error_api(client, 2);
   /* pass NULL for options - by default the session is causally consistent */
   client_session = mongoc_client_start_session(client, NULL, &amp;error);
   if (!client_session) {
      fprintf(stderr, &quot;Failed to start session: %s\n&quot;, error.message);
      goto done;
   }
   collection = mongoc_client_get_collection(client, &quot;test&quot;, &quot;collection&quot;);
   selector = BCON_NEW(&quot;_id&quot;, BCON_INT32(1));
   update = BCON_NEW(&quot;$inc&quot;, &quot;{&quot;, &quot;x&quot;, BCON_INT32(1), &quot;}&quot;);
   update_opts = bson_new();
   if (!mongoc_client_session_append(client_session, update_opts, &amp;error)) {
      fprintf(stderr, &quot;Could not add session to opts: %s\n&quot;, error.message);
      goto done;
   }
   r = mongoc_collection_update_one(collection, selector, update, update_opts, NULL /* reply */, &amp;error);
   if (!r) {
      fprintf(stderr, &quot;Update failed: %s\n&quot;, error.message);
      goto done;
   }
   bson_destroy(selector);
   selector = BCON_NEW(&quot;_id&quot;, BCON_INT32(1));
   secondary = mongoc_read_prefs_new(MONGOC_READ_SECONDARY);
   find_opts = BCON_NEW(&quot;maxTimeMS&quot;, BCON_INT32(2000));
   if (!mongoc_client_session_append(client_session, find_opts, &amp;error)) {
      fprintf(stderr, &quot;Could not add session to opts: %s\n&quot;, error.message);
      goto done;
   }
   /* read from secondary. since we're in a causally consistent session, the
    * data is guaranteed to reflect the update we did on the primary. the query
    * blocks waiting for the secondary to catch up, if necessary, or times out
    * and fails after 2000 ms.
    */
   cursor = mongoc_collection_find_with_opts(collection, selector, find_opts, secondary);
   while (mongoc_cursor_next(cursor, &amp;doc)) {
      str = bson_as_relaxed_extended_json(doc, NULL);
      fprintf(stdout, &quot;%s\n&quot;, str);
      bson_free(str);
   }
   if (mongoc_cursor_error(cursor, &amp;error)) {
      fprintf(stderr, &quot;Cursor Failure: %s\n&quot;, error.message);
      goto done;
   }
   exit_code = EXIT_SUCCESS;
done:
   if (find_opts) {
      bson_destroy(find_opts);
   }
   if (update) {
      bson_destroy(update);
   }
   if (selector) {
      bson_destroy(selector);
   }
   if (update_opts) {
      bson_destroy(update_opts);
   }
   if (secondary) {
      mongoc_read_prefs_destroy(secondary);
   }
   /* destroy cursor, collection, session before the client they came from */
   if (cursor) {
      mongoc_cursor_destroy(cursor);
   }
   if (collection) {
      mongoc_collection_destroy(collection);
   }
   if (client_session) {
      mongoc_client_session_destroy(client_session);
   }
   if (uri) {
      mongoc_uri_destroy(uri);
   }
   if (client) {
      mongoc_client_destroy(client);
   }
   mongoc_cleanup();
   return exit_code;
}
</pre>
<h3>mongoc_client_session_with_transaction_cb_t</h3> <h3>Synopsis</h3> 
<pre>typedef bool (*mongoc_client_session_with_transaction_cb_t) (
   mongoc_client_session_t *session,
   void *ctx,
   bson_t **reply,
   bson_error_t *error);
</pre>
<p>Provide this callback to mongoc_client_session_with_transaction(). The callback should run a sequence of operations meant to be contained within a transaction. The callback should not attempt to start or commit transactions.</p> <h3>Parameters</h3> <ul> <li><b>session</b>: A mongoc_client_session_t.</li> <li><b>ctx</b>: A <b>void*</b> set to the the user-provided <b>ctx</b> passed to mongoc_client_session_with_transaction().</li> <li><b>reply</b>: An optional location for a <b>bson_t</b> &lt;https://www.mongoc.org/libbson/current/bson_t.html&gt; or <b>NULL</b>. The callback should set this if it runs any operations against the server and receives replies.</li> <li><b>error</b>: A <b>bson_error_t</b> &lt;https://www.mongoc.org/libbson/current/bson_error_t.html&gt;. The callback should set this if it receives any errors while running operations against the server.</li>
</ul><h3>Return</h3>
<p>Returns <b>true</b> for success and <b>false</b> on failure. If <b>cb</b> returns <b>false</b> then it should also set <b>error</b>.</p>
<p><b>See also:</b></p> <pre>mongoc_client_session_with_transaction()</pre>

<h3>mongoc_client_t</h3>
<p>A single-threaded MongoDB connection. See Connection Pooling &lt;https://www.mongodb.com/docs/languages/c/c-driver/current/connect/connection-pools/.&gt;.</p> <h3>Synopsis</h3> 
<pre>typedef struct _mongoc_client_t mongoc_client_t;
typedef mongoc_stream_t *(*mongoc_stream_initiator_t) (
   const mongoc_uri_t *uri,
   const mongoc_host_list_t *host,
   void *user_data,
   bson_error_t *error);
</pre>
<p><b>mongoc_client_t</b> is an opaque type that provides access to a MongoDB server, replica set, or sharded cluster. It maintains management of underlying sockets and routing to individual nodes based on mongoc_read_prefs_t or mongoc_write_concern_t.</p> <h3>Streams</h3>
<p>The underlying transport for a given client can be customized, wrapped or replaced by any implementation that fulfills mongoc_stream_t. A custom transport can be set with mongoc_client_set_stream_initiator().</p> <h3>Thread Safety</h3>
<p><b>mongoc_client_t</b> is <i>NOT</i> thread-safe and should only be used from one thread at a time. When used in multi-threaded scenarios, it is recommended that you use the thread-safe mongoc_client_pool_t to retrieve a <b>mongoc_client_t</b> for your thread.</p> <h3>Fork Safety</h3>
<p>A mongoc_client_t is only usable in the parent process after a fork. The child process must call mongoc_client_reset().</p> <h3>Example</h3>
<p>example-client.c</p> 
<pre>/* gcc example-client.c -o example-client $(pkg-config --cflags --libs
 * libmongoc-1.0) */
/* ./example-client [CONNECTION_STRING [COLLECTION_NAME]] */
#include &lt;mongoc/mongoc.h&gt;
#include &lt;stdio.h&gt;
#include &lt;stdlib.h&gt;
int
main(int argc, char *argv[])
{
   mongoc_client_t *client;
   mongoc_collection_t *collection;
   mongoc_cursor_t *cursor;
   bson_error_t error;
   const bson_t *doc;
   const char *collection_name = &quot;test&quot;;
   bson_t query;
   char *str;
   const char *uri_string = &quot;mongodb://127.0.0.1/?appname=client-example&quot;;
   mongoc_uri_t *uri;
   mongoc_init();
   if (argc &gt; 1) {
      uri_string = argv[1];
   }
   if (argc &gt; 2) {
      collection_name = argv[2];
   }
   uri = mongoc_uri_new_with_error(uri_string, &amp;error);
   if (!uri) {
      fprintf(stderr,
              &quot;failed to parse URI\n&quot;
              &quot;error message: %s\n&quot;,
              error.message);
      return EXIT_FAILURE;
   }
   client = mongoc_client_new_from_uri(uri);
   if (!client) {
      return EXIT_FAILURE;
   }
   mongoc_client_set_error_api(client, 2);
   bson_init(&amp;query);
   collection = mongoc_client_get_collection(client, &quot;test&quot;, collection_name);
   cursor = mongoc_collection_find_with_opts(collection,
                                             &amp;query,
                                             NULL,  /* additional options */
                                             NULL); /* read prefs, NULL for default */
   while (mongoc_cursor_next(cursor, &amp;doc)) {
      str = bson_as_canonical_extended_json(doc, NULL);
      fprintf(stdout, &quot;%s\n&quot;, str);
      bson_free(str);
   }
   if (mongoc_cursor_error(cursor, &amp;error)) {
      fprintf(stderr, &quot;Cursor Failure: %s\n&quot;, error.message);
      return EXIT_FAILURE;
   }
   bson_destroy(&amp;query);
   mongoc_cursor_destroy(cursor);
   mongoc_collection_destroy(collection);
   mongoc_uri_destroy(uri);
   mongoc_client_destroy(client);
   mongoc_cleanup();
   return EXIT_SUCCESS;
}
</pre>
<h3>mongoc_collection_t</h3> <h3>Synopsis</h3> 
<pre>typedef struct _mongoc_collection_t mongoc_collection_t;
</pre>
<p><b>mongoc_collection_t</b> provides access to a MongoDB collection. This handle is useful for actions for most CRUD operations, I.e. insert, update, delete, find, etc.</p> <h3>Read Preferences and Write Concerns</h3>
<p>Read preferences and write concerns are inherited from the parent client. They can be overridden by set_* commands if so desired.</p> <h3>mongoc_cursor_t</h3>
<p>Client-side cursor abstraction</p> <h3>Synopsis</h3> 
<pre>typedef struct _mongoc_cursor_t mongoc_cursor_t;
</pre>
<p><b>mongoc_cursor_t</b> provides access to a MongoDB query cursor. It wraps up the wire protocol negotiation required to initiate a query and retrieve an unknown number of documents.</p>
<p>Common cursor operations include:</p> <ul> <li>Determine which host we've connected to with mongoc_cursor_get_host().</li> <li>Retrieve more records with repeated calls to mongoc_cursor_next().</li> <li>Clone a query to repeat execution at a later point with mongoc_cursor_clone().</li> <li>Test for errors with mongoc_cursor_error().</li>
</ul><p>Cursors are lazy, meaning that no connection is established and no network traffic occurs until the first call to mongoc_cursor_next().</p> <h3>Thread Safety</h3>
<p><b>mongoc_cursor_t</b> is <i>NOT</i> thread safe. It may only be used from within the thread in which it was created.</p> <h3>Example</h3>
<p>Query MongoDB and iterate results</p> 
<pre>/* gcc example-client.c -o example-client $(pkg-config --cflags --libs
 * libmongoc-1.0) */
/* ./example-client [CONNECTION_STRING [COLLECTION_NAME]] */
#include &lt;mongoc/mongoc.h&gt;
#include &lt;stdio.h&gt;
#include &lt;stdlib.h&gt;
int
main(int argc, char *argv[])
{
   mongoc_client_t *client;
   mongoc_collection_t *collection;
   mongoc_cursor_t *cursor;
   bson_error_t error;
   const bson_t *doc;
   const char *collection_name = &quot;test&quot;;
   bson_t query;
   char *str;
   const char *uri_string = &quot;mongodb://127.0.0.1/?appname=client-example&quot;;
   mongoc_uri_t *uri;
   mongoc_init();
   if (argc &gt; 1) {
      uri_string = argv[1];
   }
   if (argc &gt; 2) {
      collection_name = argv[2];
   }
   uri = mongoc_uri_new_with_error(uri_string, &amp;error);
   if (!uri) {
      fprintf(stderr,
              &quot;failed to parse URI\n&quot;
              &quot;error message: %s\n&quot;,
              error.message);
      return EXIT_FAILURE;
   }
   client = mongoc_client_new_from_uri(uri);
   if (!client) {
      return EXIT_FAILURE;
   }
   mongoc_client_set_error_api(client, 2);
   bson_init(&amp;query);
   collection = mongoc_client_get_collection(client, &quot;test&quot;, collection_name);
   cursor = mongoc_collection_find_with_opts(collection,
                                             &amp;query,
                                             NULL,  /* additional options */
                                             NULL); /* read prefs, NULL for default */
   while (mongoc_cursor_next(cursor, &amp;doc)) {
      str = bson_as_canonical_extended_json(doc, NULL);
      fprintf(stdout, &quot;%s\n&quot;, str);
      bson_free(str);
   }
   if (mongoc_cursor_error(cursor, &amp;error)) {
      fprintf(stderr, &quot;Cursor Failure: %s\n&quot;, error.message);
      return EXIT_FAILURE;
   }
   bson_destroy(&amp;query);
   mongoc_cursor_destroy(cursor);
   mongoc_collection_destroy(collection);
   mongoc_uri_destroy(uri);
   mongoc_client_destroy(client);
   mongoc_cleanup();
   return EXIT_SUCCESS;
}
</pre>
<h3>mongoc_database_t</h3>
<p>MongoDB Database Abstraction</p> <h3>Synopsis</h3> 
<pre>typedef struct _mongoc_database_t mongoc_database_t;
</pre>
<p><b>mongoc_database_t</b> provides access to a MongoDB database. This handle is useful for actions a particular database object. It <i>is not</i> a container for mongoc_collection_t structures.</p>
<p>Read preferences and write concerns are inherited from the parent client. They can be overridden with mongoc_database_set_read_prefs() and mongoc_database_set_write_concern().</p> <h3>Examples</h3> 
<pre>#include &lt;mongoc/mongoc.h&gt;
int
main (int argc, char *argv[])
{
   mongoc_database_t *database;
   mongoc_client_t *client;
   mongoc_init ();
   client = mongoc_client_new (&quot;mongodb://localhost/&quot;);
   database = mongoc_client_get_database (client, &quot;test&quot;);
   mongoc_database_destroy (database);
   mongoc_client_destroy (client);
   mongoc_cleanup ();
   return 0;
}
</pre>
<h3>mongoc_find_and_modify_opts_t</h3>
<p>find_and_modify abstraction</p> <h3>Synopsis</h3>
<p><b>mongoc_find_and_modify_opts_t</b> is a builder interface to construct the findAndModify command &lt;https://www.mongodb.com/docs/manual/reference/command/findAndModify/&gt;.</p>
<p>It was created to be able to accommodate new arguments to the findAndModify command &lt;https://www.mongodb.com/docs/manual/reference/command/findAndModify/&gt;.</p>
<p>As of MongoDB 3.2, the mongoc_write_concern_t specified on the mongoc_collection_t will be used, if any.</p> <h3>Example</h3>
<p>flags.c</p> 
<pre>void
fam_flags(mongoc_collection_t *collection)
{
   mongoc_find_and_modify_opts_t *opts;
   bson_t reply;
   bson_error_t error;
   bson_t query = BSON_INITIALIZER;
   bson_t *update;
   bool success;
   /* Find Zlatan Ibrahimovic, the striker */
   BSON_APPEND_UTF8(&amp;query, &quot;firstname&quot;, &quot;Zlatan&quot;);
   BSON_APPEND_UTF8(&amp;query, &quot;lastname&quot;, &quot;Ibrahimovic&quot;);
   BSON_APPEND_UTF8(&amp;query, &quot;profession&quot;, &quot;Football player&quot;);
   BSON_APPEND_INT32(&amp;query, &quot;age&quot;, 34);
   BSON_APPEND_INT32(&amp;query, &quot;goals&quot;, (16 + 35 + 23 + 57 + 16 + 14 + 28 + 84) + (1 + 6 + 62));
   /* Add his football position */
   update = BCON_NEW(&quot;$set&quot;, &quot;{&quot;, &quot;position&quot;, BCON_UTF8(&quot;striker&quot;), &quot;}&quot;);
   opts = mongoc_find_and_modify_opts_new();
   mongoc_find_and_modify_opts_set_update(opts, update);
   /* Create the document if it didn't exist, and return the updated document */
   mongoc_find_and_modify_opts_set_flags(opts, MONGOC_FIND_AND_MODIFY_UPSERT | MONGOC_FIND_AND_MODIFY_RETURN_NEW);
   success = mongoc_collection_find_and_modify_with_opts(collection, &amp;query, opts, &amp;reply, &amp;error);
   if (success) {
      char *str;
      str = bson_as_canonical_extended_json(&amp;reply, NULL);
      printf(&quot;%s\n&quot;, str);
      bson_free(str);
   } else {
      fprintf(stderr, &quot;Got error: \&quot;%s\&quot; on line %d\n&quot;, error.message, (int)(__LINE__));
   }
   bson_destroy(&amp;reply);
   bson_destroy(update);
   bson_destroy(&amp;query);
   mongoc_find_and_modify_opts_destroy(opts);
}
</pre>
<p>bypass.c</p> 
<pre>void
fam_bypass(mongoc_collection_t *collection)
{
   mongoc_find_and_modify_opts_t *opts;
   bson_t reply;
   bson_t *update;
   bson_error_t error;
   bson_t query = BSON_INITIALIZER;
   bool success;
   /* Find Zlatan Ibrahimovic, the striker */
   BSON_APPEND_UTF8(&amp;query, &quot;firstname&quot;, &quot;Zlatan&quot;);
   BSON_APPEND_UTF8(&amp;query, &quot;lastname&quot;, &quot;Ibrahimovic&quot;);
   BSON_APPEND_UTF8(&amp;query, &quot;profession&quot;, &quot;Football player&quot;);
   /* Bump his age */
   update = BCON_NEW(&quot;$inc&quot;, &quot;{&quot;, &quot;age&quot;, BCON_INT32(1), &quot;}&quot;);
   opts = mongoc_find_and_modify_opts_new();
   mongoc_find_and_modify_opts_set_update(opts, update);
   /* He can still play, even though he is pretty old. */
   mongoc_find_and_modify_opts_set_bypass_document_validation(opts, true);
   success = mongoc_collection_find_and_modify_with_opts(collection, &amp;query, opts, &amp;reply, &amp;error);
   if (success) {
      char *str;
      str = bson_as_canonical_extended_json(&amp;reply, NULL);
      printf(&quot;%s\n&quot;, str);
      bson_free(str);
   } else {
      fprintf(stderr, &quot;Got error: \&quot;%s\&quot; on line %d\n&quot;, error.message, (int)(__LINE__));
   }
   bson_destroy(&amp;reply);
   bson_destroy(update);
   bson_destroy(&amp;query);
   mongoc_find_and_modify_opts_destroy(opts);
}
</pre>
<p>update.c</p> 
<pre>void
fam_update(mongoc_collection_t *collection)
{
   mongoc_find_and_modify_opts_t *opts;
   bson_t *update;
   bson_t reply;
   bson_error_t error;
   bson_t query = BSON_INITIALIZER;
   bool success;
   /* Find Zlatan Ibrahimovic */
   BSON_APPEND_UTF8(&amp;query, &quot;firstname&quot;, &quot;Zlatan&quot;);
   BSON_APPEND_UTF8(&amp;query, &quot;lastname&quot;, &quot;Ibrahimovic&quot;);
   /* Make him a book author */
   update = BCON_NEW(&quot;$set&quot;, &quot;{&quot;, &quot;author&quot;, BCON_BOOL(true), &quot;}&quot;);
   opts = mongoc_find_and_modify_opts_new();
   /* Note that the document returned is the _previous_ version of the document
    * To fetch the modified new version, use
    * mongoc_find_and_modify_opts_set_flags (opts,
    * MONGOC_FIND_AND_MODIFY_RETURN_NEW);
    */
   mongoc_find_and_modify_opts_set_update(opts, update);
   success = mongoc_collection_find_and_modify_with_opts(collection, &amp;query, opts, &amp;reply, &amp;error);
   if (success) {
      char *str;
      str = bson_as_canonical_extended_json(&amp;reply, NULL);
      printf(&quot;%s\n&quot;, str);
      bson_free(str);
   } else {
      fprintf(stderr, &quot;Got error: \&quot;%s\&quot; on line %d\n&quot;, error.message, (int)(__LINE__));
   }
   bson_destroy(&amp;reply);
   bson_destroy(update);
   bson_destroy(&amp;query);
   mongoc_find_and_modify_opts_destroy(opts);
}
</pre>
<p>fields.c</p> 
<pre>void
fam_fields(mongoc_collection_t *collection)
{
   mongoc_find_and_modify_opts_t *opts;
   bson_t fields = BSON_INITIALIZER;
   bson_t *update;
   bson_t reply;
   bson_error_t error;
   bson_t query = BSON_INITIALIZER;
   bool success;
   /* Find Zlatan Ibrahimovic */
   BSON_APPEND_UTF8(&amp;query, &quot;lastname&quot;, &quot;Ibrahimovic&quot;);
   BSON_APPEND_UTF8(&amp;query, &quot;firstname&quot;, &quot;Zlatan&quot;);
   /* Return his goal tally */
   BSON_APPEND_INT32(&amp;fields, &quot;goals&quot;, 1);
   /* Bump his goal tally */
   update = BCON_NEW(&quot;$inc&quot;, &quot;{&quot;, &quot;goals&quot;, BCON_INT32(1), &quot;}&quot;);
   opts = mongoc_find_and_modify_opts_new();
   mongoc_find_and_modify_opts_set_update(opts, update);
   mongoc_find_and_modify_opts_set_fields(opts, &amp;fields);
   /* Return the new tally */
   mongoc_find_and_modify_opts_set_flags(opts, MONGOC_FIND_AND_MODIFY_RETURN_NEW);
   success = mongoc_collection_find_and_modify_with_opts(collection, &amp;query, opts, &amp;reply, &amp;error);
   if (success) {
      char *str;
      str = bson_as_canonical_extended_json(&amp;reply, NULL);
      printf(&quot;%s\n&quot;, str);
      bson_free(str);
   } else {
      fprintf(stderr, &quot;Got error: \&quot;%s\&quot; on line %d\n&quot;, error.message, (int)(__LINE__));
   }
   bson_destroy(&amp;reply);
   bson_destroy(update);
   bson_destroy(&amp;fields);
   bson_destroy(&amp;query);
   mongoc_find_and_modify_opts_destroy(opts);
}
</pre>
<p>sort.c</p> 
<pre>void
fam_sort(mongoc_collection_t *collection)
{
   mongoc_find_and_modify_opts_t *opts;
   bson_t *update;
   bson_t sort = BSON_INITIALIZER;
   bson_t reply;
   bson_error_t error;
   bson_t query = BSON_INITIALIZER;
   bool success;
   /* Find all users with the lastname Ibrahimovic */
   BSON_APPEND_UTF8(&amp;query, &quot;lastname&quot;, &quot;Ibrahimovic&quot;);
   /* Sort by age (descending) */
   BSON_APPEND_INT32(&amp;sort, &quot;age&quot;, -1);
   /* Bump his goal tally */
   update = BCON_NEW(&quot;$set&quot;, &quot;{&quot;, &quot;oldest&quot;, BCON_BOOL(true), &quot;}&quot;);
   opts = mongoc_find_and_modify_opts_new();
   mongoc_find_and_modify_opts_set_update(opts, update);
   mongoc_find_and_modify_opts_set_sort(opts, &amp;sort);
   success = mongoc_collection_find_and_modify_with_opts(collection, &amp;query, opts, &amp;reply, &amp;error);
   if (success) {
      char *str;
      str = bson_as_canonical_extended_json(&amp;reply, NULL);
      printf(&quot;%s\n&quot;, str);
      bson_free(str);
   } else {
      fprintf(stderr, &quot;Got error: \&quot;%s\&quot; on line %d\n&quot;, error.message, (int)(__LINE__));
   }
   bson_destroy(&amp;reply);
   bson_destroy(update);
   bson_destroy(&amp;sort);
   bson_destroy(&amp;query);
   mongoc_find_and_modify_opts_destroy(opts);
}
</pre>
<p>opts.c</p> 
<pre>void
fam_opts(mongoc_collection_t *collection)
{
   mongoc_find_and_modify_opts_t *opts;
   bson_t reply;
   bson_t *update;
   bson_error_t error;
   bson_t query = BSON_INITIALIZER;
   mongoc_write_concern_t *wc;
   bson_t extra = BSON_INITIALIZER;
   bool success;
   /* Find Zlatan Ibrahimovic, the striker */
   BSON_APPEND_UTF8(&amp;query, &quot;firstname&quot;, &quot;Zlatan&quot;);
   BSON_APPEND_UTF8(&amp;query, &quot;lastname&quot;, &quot;Ibrahimovic&quot;);
   BSON_APPEND_UTF8(&amp;query, &quot;profession&quot;, &quot;Football player&quot;);
   /* Bump his age */
   update = BCON_NEW(&quot;$inc&quot;, &quot;{&quot;, &quot;age&quot;, BCON_INT32(1), &quot;}&quot;);
   opts = mongoc_find_and_modify_opts_new();
   mongoc_find_and_modify_opts_set_update(opts, update);
   /* Abort if the operation takes too long. */
   mongoc_find_and_modify_opts_set_max_time_ms(opts, 100);
   /* Set write concern w: 2 */
   wc = mongoc_write_concern_new();
   mongoc_write_concern_set_w(wc, 2);
   mongoc_write_concern_append(wc, &amp;extra);
   /* Some future findAndModify option the driver doesn't support conveniently
    */
   BSON_APPEND_INT32(&amp;extra, &quot;futureOption&quot;, 42);
   mongoc_find_and_modify_opts_append(opts, &amp;extra);
   success = mongoc_collection_find_and_modify_with_opts(collection, &amp;query, opts, &amp;reply, &amp;error);
   if (success) {
      char *str;
      str = bson_as_canonical_extended_json(&amp;reply, NULL);
      printf(&quot;%s\n&quot;, str);
      bson_free(str);
   } else {
      fprintf(stderr, &quot;Got error: \&quot;%s\&quot; on line %d\n&quot;, error.message, (int)(__LINE__));
   }
   bson_destroy(&amp;reply);
   bson_destroy(&amp;extra);
   bson_destroy(update);
   bson_destroy(&amp;query);
   mongoc_write_concern_destroy(wc);
   mongoc_find_and_modify_opts_destroy(opts);
}
</pre>
<p>fam.c</p> 
<pre>int
main(void)
{
   mongoc_collection_t *collection;
   mongoc_database_t *database;
   mongoc_client_t *client;
   const char *uri_string = &quot;mongodb://localhost:27017/admin?appname=find-and-modify-opts-example&quot;;
   mongoc_uri_t *uri;
   bson_error_t error;
   bson_t *options;
   mongoc_init();
   uri = mongoc_uri_new_with_error(uri_string, &amp;error);
   if (!uri) {
      fprintf(stderr,
              &quot;failed to parse URI:\n&quot;
              &quot;error message: %s\n&quot;,
              error.message);
      return EXIT_FAILURE;
   }
   client = mongoc_client_new_from_uri(uri);
   if (!client) {
      return EXIT_FAILURE;
   }
   mongoc_client_set_error_api(client, 2);
   database = mongoc_client_get_database(client, &quot;databaseName&quot;);
   options = BCON_NEW(&quot;validator&quot;,
                      &quot;{&quot;,
                      &quot;age&quot;,
                      &quot;{&quot;,
                      &quot;$lte&quot;,
                      BCON_INT32(34),
                      &quot;}&quot;,
                      &quot;}&quot;,
                      &quot;validationAction&quot;,
                      BCON_UTF8(&quot;error&quot;),
                      &quot;validationLevel&quot;,
                      BCON_UTF8(&quot;moderate&quot;));
   collection = mongoc_database_create_collection(database, &quot;collectionName&quot;, options, &amp;error);
   if (!collection) {
      fprintf(stderr, &quot;Got error: \&quot;%s\&quot; on line %d\n&quot;, error.message, (int)(__LINE__));
      return EXIT_FAILURE;
   }
   fam_flags(collection);
   fam_bypass(collection);
   fam_update(collection);
   fam_fields(collection);
   fam_opts(collection);
   fam_sort(collection);
   mongoc_collection_drop(collection, NULL);
   bson_destroy(options);
   mongoc_uri_destroy(uri);
   mongoc_database_destroy(database);
   mongoc_collection_destroy(collection);
   mongoc_client_destroy(client);
   mongoc_cleanup();
   return EXIT_SUCCESS;
}
</pre>
<p>Outputs:</p> 
<pre>{
    &quot;lastErrorObject&quot;: {
        &quot;updatedExisting&quot;: false,
        &quot;n&quot;: 1,
        &quot;upserted&quot;: {
            &quot;$oid&quot;: &quot;56562a99d13e6d86239c7b00&quot;
        }
    },
    &quot;value&quot;: {
        &quot;_id&quot;: {
            &quot;$oid&quot;: &quot;56562a99d13e6d86239c7b00&quot;
        },
        &quot;age&quot;: 34,
        &quot;firstname&quot;: &quot;Zlatan&quot;,
        &quot;goals&quot;: 342,
        &quot;lastname&quot;: &quot;Ibrahimovic&quot;,
        &quot;profession&quot;: &quot;Football player&quot;,
        &quot;position&quot;: &quot;striker&quot;
    },
    &quot;ok&quot;: 1
}
{
    &quot;lastErrorObject&quot;: {
        &quot;updatedExisting&quot;: true,
        &quot;n&quot;: 1
    },
    &quot;value&quot;: {
        &quot;_id&quot;: {
            &quot;$oid&quot;: &quot;56562a99d13e6d86239c7b00&quot;
        },
        &quot;age&quot;: 34,
        &quot;firstname&quot;: &quot;Zlatan&quot;,
        &quot;goals&quot;: 342,
        &quot;lastname&quot;: &quot;Ibrahimovic&quot;,
        &quot;profession&quot;: &quot;Football player&quot;,
        &quot;position&quot;: &quot;striker&quot;
    },
    &quot;ok&quot;: 1
}
{
    &quot;lastErrorObject&quot;: {
        &quot;updatedExisting&quot;: true,
        &quot;n&quot;: 1
    },
    &quot;value&quot;: {
        &quot;_id&quot;: {
            &quot;$oid&quot;: &quot;56562a99d13e6d86239c7b00&quot;
        },
        &quot;age&quot;: 35,
        &quot;firstname&quot;: &quot;Zlatan&quot;,
        &quot;goals&quot;: 342,
        &quot;lastname&quot;: &quot;Ibrahimovic&quot;,
        &quot;profession&quot;: &quot;Football player&quot;,
        &quot;position&quot;: &quot;striker&quot;
    },
    &quot;ok&quot;: 1
}
{
    &quot;lastErrorObject&quot;: {
        &quot;updatedExisting&quot;: true,
        &quot;n&quot;: 1
    },
    &quot;value&quot;: {
        &quot;_id&quot;: {
            &quot;$oid&quot;: &quot;56562a99d13e6d86239c7b00&quot;
        },
        &quot;goals&quot;: 343
    },
    &quot;ok&quot;: 1
}
{
    &quot;lastErrorObject&quot;: {
        &quot;updatedExisting&quot;: true,
        &quot;n&quot;: 1
    },
    &quot;value&quot;: {
        &quot;_id&quot;: {
            &quot;$oid&quot;: &quot;56562a99d13e6d86239c7b00&quot;
        },
        &quot;age&quot;: 35,
        &quot;firstname&quot;: &quot;Zlatan&quot;,
        &quot;goals&quot;: 343,
        &quot;lastname&quot;: &quot;Ibrahimovic&quot;,
        &quot;profession&quot;: &quot;Football player&quot;,
        &quot;position&quot;: &quot;striker&quot;,
        &quot;author&quot;: true
    },
    &quot;ok&quot;: 1
}
</pre>
<h3>mongoc_gridfs_file_list_t</h3> <h3>Synopsis</h3> 
<pre>#include &lt;mongoc/mongoc.h&gt;
typedef struct _mongoc_gridfs_file_list_t mongoc_gridfs_file_list_t;
</pre>
<h3>Description</h3>
<p><b>mongoc_gridfs_file_list_t</b> provides a gridfs file list abstraction. It provides iteration and basic marshalling on top of a regular mongoc_collection_find_with_opts() style query. In interface, it's styled after mongoc_cursor_t.</p> <h3>Example</h3> 
<pre>mongoc_gridfs_file_list_t *list;
mongoc_gridfs_file_t *file;
list = mongoc_gridfs_find_with_opts (gridfs, query, NULL);
while ((file = mongoc_gridfs_file_list_next (list))) {
   do_something (file);
   mongoc_gridfs_file_destroy (file);
}
mongoc_gridfs_file_list_destroy (list);
</pre>
<h3>mongoc_gridfs_file_opt_t</h3> <h3>Synopsis</h3> 
<pre>typedef struct {
   const char *md5;
   const char *filename;
   const char *content_type;
   const bson_t *aliases;
   const bson_t *metadata;
   uint32_t chunk_size;
} mongoc_gridfs_file_opt_t;
</pre>
<h3>Description</h3>
<p>This structure contains options that can be set on a mongoc_gridfs_file_t. It can be used by various functions when creating a new gridfs file.</p> <h3>mongoc_gridfs_file_t</h3> <h3>Synopsis</h3> 
<pre>typedef struct _mongoc_gridfs_file_t mongoc_gridfs_file_t;
</pre>
<h3>Description</h3>
<p>This structure provides a MongoDB GridFS file abstraction. It provides several APIs.</p> <ul> <li>readv, writev, seek, and tell.</li> <li>General file metadata such as filename and length.</li> <li>GridFS metadata such as md5, filename, content_type, aliases, metadata, chunk_size, and upload_date.</li>
</ul><h3>Thread Safety</h3>
<p>This structure is NOT thread-safe and should only be used from one thread at a time.</p> <h3>Related</h3> <ul> <li>mongoc_client_t</li> <li>mongoc_gridfs_t</li> <li>mongoc_gridfs_file_list_t</li> <li>mongoc_gridfs_file_opt_t</li>
</ul><h3>mongoc_gridfs_bucket_t</h3> <h3>Synopsis</h3> 
<pre>#include &lt;mongoc/mongoc.h&gt;
typedef struct _mongoc_gridfs_bucket_t mongoc_gridfs_bucket_t;
</pre>
<h3>Description</h3>
<p><b>mongoc_gridfs_bucket_t</b> provides a spec-compliant MongoDB GridFS implementation, superseding mongoc_gridfs_t. See the GridFS MongoDB documentation &lt;https://www.mongodb.com/docs/manual/core/gridfs/&gt;.</p> <h3>Thread Safety</h3>
<p>mongoc_gridfs_bucket_t is NOT thread-safe and should only be used in the same thread as the owning mongoc_client_t.</p> <h3>Lifecycle</h3>
<p>It is an error to free a mongoc_gridfs_bucket_t before freeing all derived instances of mongoc_stream_t. The owning mongoc_client_t must outlive the mongoc_gridfs_bucket_t.</p> <h3>Example</h3>
<p>example-gridfs-bucket.c</p> 
<pre>#include &lt;mongoc/mongoc.h&gt;
#include &lt;stdio.h&gt;
#include &lt;stdlib.h&gt;
int
main(int argc, char *argv[])
{
   const char *uri_string = &quot;mongodb://localhost:27017/?appname=new-gridfs-example&quot;;
   mongoc_client_t *client;
   mongoc_database_t *db;
   mongoc_stream_t *file_stream;
   mongoc_gridfs_bucket_t *bucket;
   mongoc_cursor_t *cursor;
   bson_t filter;
   bool res;
   bson_value_t file_id;
   bson_error_t error;
   const bson_t *doc;
   char *str;
   mongoc_init();
   if (argc != 3) {
      fprintf(stderr, &quot;usage: %s SOURCE_FILE_PATH FILE_COPY_PATH\n&quot;, argv[0]);
      return EXIT_FAILURE;
   }
   /* 1. Make a bucket. */
   client = mongoc_client_new(uri_string);
   db = mongoc_client_get_database(client, &quot;test&quot;);
   bucket = mongoc_gridfs_bucket_new(db, NULL, NULL, &amp;error);
   if (!bucket) {
      printf(&quot;Error creating gridfs bucket: %s\n&quot;, error.message);
      return EXIT_FAILURE;
   }
   /* 2. Insert a file.  */
   file_stream = mongoc_stream_file_new_for_path(argv[1], O_RDONLY, 0);
   res = mongoc_gridfs_bucket_upload_from_stream(bucket, &quot;my-file&quot;, file_stream, NULL, &amp;file_id, &amp;error);
   if (!res) {
      printf(&quot;Error uploading file: %s\n&quot;, error.message);
      return EXIT_FAILURE;
   }
   mongoc_stream_close(file_stream);
   mongoc_stream_destroy(file_stream);
   /* 3. Download the file in GridFS to a local file. */
   file_stream = mongoc_stream_file_new_for_path(argv[2], O_CREAT | O_RDWR, 0);
   if (!file_stream) {
      perror(&quot;Error opening file stream&quot;);
      return EXIT_FAILURE;
   }
   res = mongoc_gridfs_bucket_download_to_stream(bucket, &amp;file_id, file_stream, &amp;error);
   if (!res) {
      printf(&quot;Error downloading file to stream: %s\n&quot;, error.message);
      return EXIT_FAILURE;
   }
   mongoc_stream_close(file_stream);
   mongoc_stream_destroy(file_stream);
   /* 4. List what files are available in GridFS. */
   bson_init(&amp;filter);
   cursor = mongoc_gridfs_bucket_find(bucket, &amp;filter, NULL);
   while (mongoc_cursor_next(cursor, &amp;doc)) {
      str = bson_as_canonical_extended_json(doc, NULL);
      printf(&quot;%s\n&quot;, str);
      bson_free(str);
   }
   /* 5. Delete the file that we added. */
   res = mongoc_gridfs_bucket_delete_by_id(bucket, &amp;file_id, &amp;error);
   if (!res) {
      printf(&quot;Error deleting the file: %s\n&quot;, error.message);
      return EXIT_FAILURE;
   }
   /* 6. Cleanup. */
   mongoc_stream_close(file_stream);
   mongoc_stream_destroy(file_stream);
   mongoc_cursor_destroy(cursor);
   bson_destroy(&amp;filter);
   mongoc_gridfs_bucket_destroy(bucket);
   mongoc_database_destroy(db);
   mongoc_client_destroy(client);
   mongoc_cleanup();
   return EXIT_SUCCESS;
}
</pre>
<p><b>See also:</b></p> <pre>The MongoDB GridFS specification &lt;https://github.com/mongodb/specifications/blob/master/source/gridfs/gridfs-spec.md&gt;.</pre>

<pre>The non spec-compliant mongoc_gridfs_t.</pre>

<h3>mongoc_gridfs_t</h3>
<p><b>Warning:</b></p> <p>This GridFS implementation does not conform to the MongoDB GridFS specification &lt;https://github.com/mongodb/specifications/blob/master/source/gridfs/gridfs-spec.md&gt;. For a spec compliant implementation, use mongoc_gridfs_bucket_t.</p><h3>Synopsis</h3> 
<pre>#include &lt;mongoc/mongoc.h&gt;
typedef struct _mongoc_gridfs_t mongoc_gridfs_t;
</pre>
<h3>Description</h3>
<p><b>mongoc_gridfs_t</b> provides a MongoDB gridfs implementation. The system as a whole is made up of <b>gridfs</b> objects, which contain <b>gridfs_files</b> and <b>gridfs_file_lists</b>. Essentially, a basic file system API.</p>
<p>There are extensive caveats about the kind of use cases gridfs is practical for. In particular, any writing after initial file creation is likely to both break any concurrent readers and be quite expensive. That said, this implementation does allow for arbitrary writes to existing gridfs object, just use them with caution.</p>
<p>mongoc_gridfs also integrates tightly with the mongoc_stream_t abstraction, which provides some convenient wrapping for file creation and reading/writing. It can be used without, but its worth looking to see if your problem can fit that model.</p>
<p><b>Warning:</b></p> <p><b>mongoc_gridfs_t</b> does not support read preferences. In a replica set, GridFS queries are always routed to the primary.</p><h3>Thread Safety</h3>
<p><b>mongoc_gridfs_t</b> is NOT thread-safe and should only be used in the same thread as the owning mongoc_client_t.</p> <h3>Lifecycle</h3>
<p>It is an error to free a <b>mongoc_gridfs_t</b> before freeing all related instances of mongoc_gridfs_file_t and mongoc_gridfs_file_list_t.</p> <h3>Example</h3>
<p>example-gridfs.c</p> 
<pre>#include &lt;mongoc/mongoc.h&gt;
#include &lt;fcntl.h&gt;
#include &lt;assert.h&gt;
#include &lt;stdio.h&gt;
#include &lt;stdlib.h&gt;
int
main(int argc, char *argv[])
{
   mongoc_gridfs_t *gridfs;
   mongoc_gridfs_file_t *file;
   mongoc_gridfs_file_list_t *list;
   mongoc_gridfs_file_opt_t opt = {0};
   mongoc_client_t *client;
   const char *uri_string = &quot;mongodb://127.0.0.1:27017/?appname=gridfs-example&quot;;
   mongoc_uri_t *uri;
   mongoc_stream_t *stream;
   bson_t filter;
   bson_t opts;
   bson_t child;
   bson_error_t error;
   ssize_t r;
   char buf[4096];
   mongoc_iovec_t iov;
   const char *filename;
   const char *command;
   bson_value_t id;
   if (argc &lt; 2) {
      fprintf(stderr, &quot;usage - %s command ...\n&quot;, argv[0]);
      return EXIT_FAILURE;
   }
   mongoc_init();
   iov.iov_base = (void *)buf;
   iov.iov_len = sizeof buf;
   /* connect to localhost client */
   uri = mongoc_uri_new_with_error(uri_string, &amp;error);
   if (!uri) {
      fprintf(stderr,
              &quot;failed to parse URI:\n&quot;
              &quot;error message: %s\n&quot;,
              error.message);
      return EXIT_FAILURE;
   }
   client = mongoc_client_new_from_uri(uri);
   assert(client);
   mongoc_client_set_error_api(client, 2);
   /* grab a gridfs handle in test prefixed by fs */
   gridfs = mongoc_client_get_gridfs(client, &quot;test&quot;, &quot;fs&quot;, &amp;error);
   assert(gridfs);
   command = argv[1];
   filename = argv[2];
   if (strcmp(command, &quot;read&quot;) == 0) {
      if (argc != 3) {
         fprintf(stderr, &quot;usage - %s read filename\n&quot;, argv[0]);
         return EXIT_FAILURE;
      }
      file = mongoc_gridfs_find_one_by_filename(gridfs, filename, &amp;error);
      assert(file);
      stream = mongoc_stream_gridfs_new(file);
      assert(stream);
      for (;;) {
         r = mongoc_stream_readv(stream, &amp;iov, 1, -1, 0);
         assert(r &gt;= 0);
         if (r == 0) {
            break;
         }
         if (fwrite(iov.iov_base, 1, r, stdout) != (size_t)r) {
            fprintf(stderr, &quot;Failed to write to stdout. Exiting.\n&quot;);
            exit(1);
         }
      }
      mongoc_stream_destroy(stream);
      mongoc_gridfs_file_destroy(file);
   } else if (strcmp(command, &quot;list&quot;) == 0) {
      bson_init(&amp;filter);
      bson_init(&amp;opts);
      bson_append_document_begin(&amp;opts, &quot;sort&quot;, -1, &amp;child);
      BSON_APPEND_INT32(&amp;child, &quot;filename&quot;, 1);
      bson_append_document_end(&amp;opts, &amp;child);
      list = mongoc_gridfs_find_with_opts(gridfs, &amp;filter, &amp;opts);
      bson_destroy(&amp;filter);
      bson_destroy(&amp;opts);
      while ((file = mongoc_gridfs_file_list_next(list))) {
         const char *name = mongoc_gridfs_file_get_filename(file);
         printf(&quot;%s\n&quot;, name ? name : &quot;?&quot;);
         mongoc_gridfs_file_destroy(file);
      }
      mongoc_gridfs_file_list_destroy(list);
   } else if (strcmp(command, &quot;write&quot;) == 0) {
      if (argc != 4) {
         fprintf(stderr, &quot;usage - %s write filename input_file\n&quot;, argv[0]);
         return EXIT_FAILURE;
      }
      stream = mongoc_stream_file_new_for_path(argv[3], O_RDONLY, 0);
      assert(stream);
      opt.filename = filename;
      /* the driver generates a file_id for you */
      file = mongoc_gridfs_create_file_from_stream(gridfs, stream, &amp;opt);
      assert(file);
      id.value_type = BSON_TYPE_INT32;
      id.value.v_int32 = 1;
      /* optional: the following method specifies a file_id of any
         BSON type */
      if (!mongoc_gridfs_file_set_id(file, &amp;id, &amp;error)) {
         fprintf(stderr, &quot;%s\n&quot;, error.message);
         return EXIT_FAILURE;
      }
      if (!mongoc_gridfs_file_save(file)) {
         mongoc_gridfs_file_error(file, &amp;error);
         fprintf(stderr, &quot;Could not save: %s\n&quot;, error.message);
         return EXIT_FAILURE;
      }
      mongoc_gridfs_file_destroy(file);
   } else {
      fprintf(stderr, &quot;Unknown command&quot;);
      return EXIT_FAILURE;
   }
   mongoc_gridfs_destroy(gridfs);
   mongoc_uri_destroy(uri);
   mongoc_client_destroy(client);
   mongoc_cleanup();
   return EXIT_SUCCESS;
}
</pre>
<p><b>See also:</b></p> <pre>The MongoDB GridFS specification &lt;https://github.com/mongodb/specifications/blob/master/source/gridfs/gridfs-spec.md&gt;.</pre>

<pre>The spec-compliant mongoc_gridfs_bucket_t.</pre>

<h3>mongoc_host_list_t</h3> <h3>Synopsis</h3> 
<pre>typedef struct {
   mongoc_host_list_t *next;
   char host[BSON_HOST_NAME_MAX + 1];
   char host_and_port[BSON_HOST_NAME_MAX + 7];
   uint16_t port;
   int family;
   void *padding[4];
} mongoc_host_list_t;
</pre>
<h3>Description</h3>
<p>The host and port of a MongoDB server. Can be part of a linked list: for example the return value of mongoc_uri_get_hosts() when multiple hosts are provided in the MongoDB URI.</p>
<p><b>See also:</b></p> <pre>mongoc_uri_get_hosts() and mongoc_cursor_get_host().</pre>

<h3>mongoc_insert_flags_t</h3>
<p>Flags for insert operations</p> <h3>Synopsis</h3> 
<pre>typedef enum {
   MONGOC_INSERT_NONE = 0,
   MONGOC_INSERT_CONTINUE_ON_ERROR = 1 &lt;&lt; 0,
} mongoc_insert_flags_t;
#define MONGOC_INSERT_NO_VALIDATE (1U &lt;&lt; 31)
</pre>
<h3>Description</h3>
<p>These flags correspond to the MongoDB wire protocol. They may be bitwise or'd together. They may modify how an insert happens on the MongoDB server.</p> <h3>Flag Values</h3>
<table style="border-style: solid;"> <tr style="border-bottom-style: solid;"> <td style="border-right-style: solid;">MONGOC_INSERT_NONE</td> <td>Specify no insert flags.</td> </tr> <tr style="border-bottom-style: solid;"> <td style="border-right-style: solid;">MONGOC_INSERT_CONTINUE_ON_ERROR</td> <td>Continue inserting documents from the insertion set even if one insert fails.</td> </tr> <tr> <td style="border-right-style: solid;">MONGOC_INSERT_NO_VALIDATE</td> <td>Do not validate insertion documents before performing an insert. Validation can be expensive, so this can save some time if you know your documents are already valid.</td> </tr>
</table> <h3>mongoc_iovec_t</h3> <h3>Synopsis</h3> <h3>Synopsis</h3> 
<pre>#include &lt;mongoc/mongoc.h&gt;
#ifdef _WIN32
typedef struct {
   u_long iov_len;
   char *iov_base;
} mongoc_iovec_t;
#else
typedef struct iovec mongoc_iovec_t;
#endif
</pre>
<p>The <b>mongoc_iovec_t</b> structure is a portability abstraction for consumers of the mongoc_stream_t interfaces. It allows for scatter/gather I/O through the socket subsystem.</p>
<p><b>Warning:</b></p> <p>When writing portable code, beware of the ordering of <b>iov_len</b> and <b>iov_base</b> as they are different on various platforms. Therefore, you should not use C initializers for initialization.</p><h3>mongoc_oidc_callback_fn_t</h3> <h3>Synopsis</h3> 
<pre>typedef mongoc_oidc_credential_t *(*mongoc_oidc_callback_fn_t) (mongoc_oidc_callback_params_t *params);
</pre>
<p>The type of the function pointer stored by mongoc_oidc_callback_t.</p> <h3>Parameters</h3> <dl> 
<dt>•</dt> 
<dd><b>params</b>: A mongoc_oidc_callback_params_t object representing in/out parameters of a mongoc_oidc_callback_t.</dd>
</dl><h3>Returns</h3>
<p>A mongoc_oidc_credential_t object created with mongoc_oidc_credential_new(), or <b>NULL</b> to indicate an error or timeout.</p> <ul> <li>The function MUST return a mongoc_oidc_credential_t object to indicate success.</li> <li>The function MUST return <b>NULL</b> to indicate an error.</li> <li>The function MUST call mongoc_oidc_callback_params_cancel_with_timeout() before returning <b>NULL</b> to indicate a timeout instead of an error.</li>
</ul><p>The <b>cancel_with_timeout</b> out parameter is ignored if the return value is not <b>NULL</b>.</p>
<p><b>See also:</b></p> <ul> <li>mongoc_oidc_callback_t</li> <li>mongoc_oidc_callback_params_t</li> <li>mongoc_oidc_credential_t</li>
</ul>
<h3>mongoc_oidc_callback_params_t</h3> <h3>Synopsis</h3> 
<pre>typedef struct _mongoc_oidc_callback_params_t mongoc_oidc_callback_params_t;
</pre>
<p>Represents the in/out parameters of a mongoc_oidc_callback_t.</p>
<p>The parameters will be passed to the mongoc_oidc_callback_fn_t stored in an mongoc_oidc_callback_t object when it is invoked by an mongoc_client_t or mongoc_client_pool_t object.</p> <h3>Parameters</h3>
<p>The list of currently supported parameters are:</p>
<table style="border-style: solid;"> <tr style="border-bottom-style: solid;"> <td style="border-right-style: solid;">Parameter</td> <td style="border-right-style: solid;">Versions</td> <td>Description</td> </tr> <tr style="border-bottom-style: solid;"> <td style="border-right-style: solid;"><b>version</b></td> <td style="border-right-style: solid;">1</td> <td>The current OIDC callback API version number.</td> </tr> <tr style="border-bottom-style: solid;"> <td style="border-right-style: solid;"><b>user_data</b></td> <td style="border-right-style: solid;">1</td> <td>A pointer to data provided by the user.</td> </tr> <tr style="border-bottom-style: solid;"> <td style="border-right-style: solid;"><b>timeout</b></td> <td style="border-right-style: solid;">1</td> <td>The timestamp after which the callback function must report a timeout.</td> </tr> <tr style="border-bottom-style: solid;"> <td style="border-right-style: solid;"><b>username</b></td> <td style="border-right-style: solid;">1</td> <td>The username specified by the URI of the associated client object.</td> </tr> <tr> <td style="border-right-style: solid;"><b>cancel_with_timeout</b></td> <td style="border-right-style: solid;">1</td> <td>An out parameter indicating cancellation of the callback function due to a timeout instead of an error.</td> </tr>
</table>
<p>The &quot;Version&quot; column indicates the OIDC callback API versions for which the parameter is applicable.</p> <h3>Version</h3>
<p>The <b>version</b> parameter is used to communicate backward compatible changes to the OIDC callback API (i.e. the addition of a new parameter).</p>
<p>This parameter may be used to detect when existing usage of mongoc_oidc_callback_t or a relevant callback function may need to be reviewed.</p>
<p>For example, users may add the following check to their callback function:</p> 
<pre>mongoc_oidc_credential_t *
example_callback_fn (mongoc_oidc_callback_params_t *params)
{
   // A runtime message that new features are available in the OIDC Callback API.
   if (mongoc_oidc_callback_params_get_version (params) &gt; 1) {
      printf (&quot;OIDC Callback API has been updated to a new version!&quot;);
   }
   // ...
}
</pre>
<h3>User Data</h3>
<p>The <b>user_data</b> parameter may be used to pass additional arguments to the callback function or to return additional values out of the callback function.</p>
<p>This parameter must be set in advance via mongoc_oidc_callback_set_user_data() before the mongoc_oidc_callback_t object is associated with a mongoc_client_t or mongoc_client_pool_t object.</p>
<p><b>Warning:</b></p> <p>The lifetime of the object pointed to by <b>user_data</b> is managed the user, not by mongoc_oidc_callback_t!</p>
<pre>typedef struct {
   int counter;
   const char *error_message;
} user_data_t;
mongoc_oidc_credential_t *
example_callback_fn (mongoc_oidc_callback_params_t *params)
{
   user_data_t *user_data = (user_data_t *) mongoc_oidc_callback_params_get_user_data (params);
   user_data-&gt;counter += 1;
   // ...
   if (/* ... */) {
      user_data-&gt;error_message = &quot;OIDC callback failed due to ...&quot;;
      return NULL;
   }
   // ...
}
void
example (void)
{
   mongoc_client_t *client = /* ... */;
   bson_error_t error;
   {
      user_data_t *user_data = malloc (sizeof (*user_data));
      *user_data = (user_data_t){.counter = 0, .error_message = NULL};
      mongoc_oidc_callback_t *callback = mongoc_oidc_callback_new_with_user_data (&amp;example_callback_fn, (void *) user_data);
      BSON_ASSERT (mongoc_client_set_oidc_callback (client, callback));
      mongoc_oidc_callback_destroy (callback);
   }
   // ... client operations ...
   {
      const mongoc_oidc_callback_t *callback = mongoc_client_get_oidc_callback (client);
      user_data_t *user_data = (user_data_t *) mongoc_oidc_callback_get_user_data (callback);
      if (error.code != 0) {
         printf (&quot;client error message: %s\n&quot;, error.message);
      }
      if (user_data-&gt;error_message) {
         printf (&quot;custom error message: %s\n&quot;, user_data-&gt;error_message);
      }
      printf (&quot;The callback function was invoked %d times!&quot;, user_data-&gt;counter);
      free (user_data);
   }
   mongoc_client_destroy (client);
}
</pre>
<h3>Timeout</h3>
<p>The <b>timeout</b> parameter is used to determine when the callback function should report cancellation due to a timeout.</p>
<p>When <b>System Clock</b> &lt;https://www.mongoc.org/libbson/current/bson_get_monotonic_time.html&gt; is greater than <b>timeout</b>, the callback function must invoke mongoc_oidc_callback_params_cancel_with_timeout() and return <b>NULL</b>.</p> <h3>Username</h3>
<p>The <b>username</b> parameter is the value of the username component of the URI of the associated mongoc_client_t or mongoc_client_pool_t object from which the callback function is invoked.</p> <h3>Cancel With Timeout</h3>
<p>The <b>cancel_with_timeout</b> out parameter indicates cancellation of the callback function due to a timeout instead of an error.</p>
<p><b>Important:</b></p> <p>The callback function MUST return <b>NULL</b>, otherwise the invocation will be interpreted as a success even when <b>cancel_with_timeout</b> is set.</p>
<pre>mongoc_oidc_credential_t *
example_callback_fn (mongoc_oidc_callback_params_t *params) {
   const int64_t *timeout = mongoc_oidc_callback_params_get_timeout (params);
   // NULL means &quot;infinite&quot; timeout.
   if (timeout &amp;&amp; bson_get_monotonic_time () &gt; *timeout) {
      return mongoc_oidc_callback_params_cancel_with_timeout (params);
   }
   // ...
}
</pre>
<h3>Error Handling</h3>
<p>A <b>NULL</b> return value (without setting <b>cancel_with_timeout</b>) indicates failure to provide an access token due to an error.</p>
<p><b>Important:</b></p> <p>The callback function MUST return <b>NULL</b>, otherwise the invocation will be interpreted as a success.</p>
<pre>mongoc_oidc_credential_t *
example_callback_fn (mongoc_oidc_callback_params_t *params) {
   // ...
   if (/* ... */) {
      // The OIDC callback function could not provide an access token due to an error.
      return NULL;
   }
   // ...
}
</pre>
<p><b>See also:</b></p> <ul> <li>mongoc_oidc_callback_t</li> <li>mongoc_oidc_callback_fn_t</li>
</ul>
<h3>mongoc_oidc_callback_t</h3> <h3>Synopsis</h3> 
<pre>typedef struct _mongoc_oidc_callback_t mongoc_oidc_callback_t;
</pre>
<p>mongoc_oidc_callback_t represents a user-defined callback function mongoc_oidc_callback_fn_t that returns an OIDC access token.</p>
<p>The callback may be used to integrate with OIDC providers that are not supported by the built-in provider integrations (Authentication Mechanism Properties).</p> <h3>Lifecycle</h3>
<p>The function and optional user data stored by mongoc_oidc_callback_t must outlive any associated client or client pool object which may invoke the stored callback function.</p> <h3>Thread Safety</h3>
<p>The callback function stored by a mongoc_oidc_callback_t object will be invoked by at most one thread at a time for an associated mongoc_client_t or mongoc_client_pool_t object:</p> 
<pre>static mongoc_oidc_credential_t *
single_thread_only (mongoc_oidc_callback_params_t *params)
{
   // This function does not need to support invocation by more than thread at a time.
   // ...
}
void
with_single_client (void)
{
   mongoc_client_t *client = /* ... */;
   {
      mongoc_oidc_callback_t *callback = mongoc_oidc_callback_new (&amp;single_thread_only);
      BSON_ASSERT (mongoc_client_set_oidc_callback (client, callback));
      mongoc_oidc_callback_destroy (callback);
   }
   // ... client operations ...
   mongoc_client_destroy (client);
}
void
with_single_pool (void)
{
   mongoc_client_pool_t *pool = /* ... */;
   {
      mongoc_oidc_callback_t *callback = mongoc_oidc_callback_new (&amp;single_thread_only);
      BSON_ASSERT (mongoc_client_pool_set_oidc_callback (pool, callback));
      mongoc_oidc_callback_destroy (callback);
   }
   // ... client pool operations ...
   mongoc_client_pool_destroy (pool);
}
</pre>
<p>If the callback is associated with more than one mongoc_client_t object (in multiple threads), or with more than one mongoc_client_pool_t object (even in a single thread), the callback function MUST support invocation by more than one thread at a time:</p> 
<pre>static mongoc_oidc_credential_t *
many_threads_possible (mongoc_oidc_callback_params_t *params)
{
   // This function MUST support invocation by more than one thread at a time.
   // ...
}
void
with_many_clients (void)
{
   mongoc_client_t *client_a = /* ... */;
   mongoc_client_t *client_b = /* ... */;
   {
      mongoc_oidc_callback_t *callback = mongoc_oidc_callback_new (&amp;many_threads_possible);
      BSON_ASSERT (mongoc_client_set_oidc_callback (client_a, callback));
      BSON_ASSERT (mongoc_client_set_oidc_callback (client_b, callback));
      mongoc_oidc_callback_destroy (callback);
   }
   pthread_t thread_a;
   pthread_t thread_b;
   if (pthread_create (&amp;thread_a, NULL, /* thread_a_fn */, client_a) != 0) { /* ... */ }
   if (pthread_create (&amp;thread_b, NULL, /* thread_b_fn */, client_b) != 0) { /* ... */ }
   // ... client operations using multiple threads ...
   if (pthread_join (&amp;thread_a, NULL) != 0) { /* ... */ }
   if (pthread_join (&amp;thread_b, NULL) != 0) { /* ... */ }
   mongoc_client_destroy (client_a);
   mongoc_client_destroy (client_b);
}
void
with_many_pools (void)
{
   mongoc_client_pool_t *pool_a = /* ... */;
   mongoc_client_pool_t *pool_b = /* ... */;
   {
      mongoc_oidc_callback_t *callback = mongoc_oidc_callback_new (&amp;many_threads_possible);
      BSON_ASSERT (mongoc_client_pool_set_oidc_callback (pool_a, callback));
      BSON_ASSERT (mongoc_client_pool_set_oidc_callback (pool_b, callback));
      mongoc_oidc_callback_destroy (callback);
   }
   // ... client operations using multiple client pools ...
   mongoc_client_pool_destroy (pool_a);
   mongoc_client_pool_destroy (pool_b);
}
</pre>
<p><b>See also:</b></p> <ul> <li>mongoc_client_t</li> <li>mongoc_client_pool_t</li> <li>mongoc_oidc_callback_fn_t</li> <li>mongoc_oidc_callback_params_t</li> <li>mongoc_oidc_credential_t</li>
</ul>
<h3>mongoc_oidc_credential_t</h3> <h3>Synopsis</h3> 
<pre>typedef struct _mongoc_oidc_credential_t mongoc_oidc_credential_t;
</pre>
<p>Represents the return value of a mongoc_oidc_callback_fn_t.</p>
<p>The value will be returned by the mongoc_oidc_callback_fn_t stored in an mongoc_oidc_callback_t object when it is invoked by an associated mongoc_client_t or mongoc_client_pool_t object.</p> <h3>Return Values</h3>
<p>The list of currently supported return values are:</p>
<table style="border-style: solid;"> <tr style="border-bottom-style: solid;"> <td style="border-right-style: solid;">Value</td> <td style="border-right-style: solid;">Versions</td> <td>Description</td> </tr> <tr style="border-bottom-style: solid;"> <td style="border-right-style: solid;"><b>access_token</b></td> <td style="border-right-style: solid;">1</td> <td>The OIDC access token.</td> </tr> <tr> <td style="border-right-style: solid;"><b>expires_in</b></td> <td style="border-right-style: solid;">1</td> <td>An optional expiration duration (in milliseconds).</td> </tr>
</table>
<p>The &quot;Version&quot; column indicates the OIDC callback API versions for which the parameter is applicable.</p> <h3>Access Token</h3>
<p>An OIDC access token (a signed JWT token).</p>
<p><b>Warning:</b></p> <p><b>access_token</b> is NOT directly validated by the driver.</p><h3>Expiry Duration</h3>
<p>An optional expiry duration (in milliseconds) for the access token.</p>
<p><b>Important:</b></p> <p>An unset value is interpreted as an infinite expiry duration.</p><p><b>See also:</b></p> <ul> <li>mongoc_oidc_callback_t</li> <li>mongoc_oidc_callback_fn_t</li>
</ul>
<h3>mongoc_optional_t</h3>
<p>A struct to store optional boolean values.</p> <h3>Synopsis</h3>
<p>Used to specify optional boolean flags, which may remain unset.</p>
<p>This is used within mongoc_server_api_t to track whether a flag was explicitly set.</p> <h3>mongoc_query_flags_t</h3>
<p>Flags for query operations</p> <h3>Synopsis</h3> 
<pre>typedef enum {
   MONGOC_QUERY_NONE = 0,
   MONGOC_QUERY_TAILABLE_CURSOR = 1 &lt;&lt; 1,
   MONGOC_QUERY_SECONDARY_OK = 1 &lt;&lt; 2,
   MONGOC_QUERY_OPLOG_REPLAY = 1 &lt;&lt; 3,
   MONGOC_QUERY_NO_CURSOR_TIMEOUT = 1 &lt;&lt; 4,
   MONGOC_QUERY_AWAIT_DATA = 1 &lt;&lt; 5,
   MONGOC_QUERY_EXHAUST = 1 &lt;&lt; 6,
   MONGOC_QUERY_PARTIAL = 1 &lt;&lt; 7,
} mongoc_query_flags_t;
</pre>
<h3>Description</h3>
<p>These flags correspond to the MongoDB wire protocol. They may be bitwise or'd together. They may modify how a query is performed in the MongoDB server.</p> <h3>Flag Values</h3>
<table style="border-style: solid;"> <tr style="border-bottom-style: solid;"> <td style="border-right-style: solid;">MONGOC_QUERY_NONE</td> <td>Specify no query flags.</td> </tr> <tr style="border-bottom-style: solid;"> <td style="border-right-style: solid;">MONGOC_QUERY_TAILABLE_CURSOR</td> <td>Cursor will not be closed when the last data is retrieved. You can resume this cursor later.</td> </tr> <tr style="border-bottom-style: solid;"> <td style="border-right-style: solid;">MONGOC_QUERY_SECONDARY_OK</td> <td>Allow query of replica set secondaries.</td> </tr> <tr style="border-bottom-style: solid;"> <td style="border-right-style: solid;">MONGOC_QUERY_OPLOG_REPLAY</td> <td>Used internally by MongoDB.</td> </tr> <tr style="border-bottom-style: solid;"> <td style="border-right-style: solid;">MONGOC_QUERY_NO_CURSOR_TIMEOUT</td> <td>The server normally times out an idle cursor after an inactivity period (10 minutes). This prevents that.</td> </tr> <tr style="border-bottom-style: solid;"> <td style="border-right-style: solid;">MONGOC_QUERY_AWAIT_DATA</td> <td>Use with MONGOC_QUERY_TAILABLE_CURSOR. Block rather than returning no data. After a period, time out.</td> </tr> <tr style="border-bottom-style: solid;"> <td style="border-right-style: solid;">MONGOC_QUERY_EXHAUST</td> <td>Unused.</td> </tr> <tr> <td style="border-right-style: solid;">MONGOC_QUERY_PARTIAL</td> <td>Get partial results from mongos if some shards are down (instead of throwing an error).</td> </tr>
</table> <h3>mongoc_rand</h3>
<p>MongoDB Random Number Generator</p> <h3>Synopsis</h3> 
<pre>void
mongoc_rand_add (const void *buf, int num, double entropy);
void
mongoc_rand_seed (const void *buf, int num);
int
mongoc_rand_status (void);
</pre>
<h3>Description</h3>
<p>The <b>mongoc_rand</b> family of functions provide access to the low level randomness primitives used by the MongoDB C Driver. In particular, they control the creation of cryptographically strong pseudo-random bytes required by some security mechanisms.</p>
<p>While we can usually pull enough entropy from the environment, you may be required to seed the PRNG manually depending on your OS, hardware and other entropy consumers running on the same system.</p> <h3>Entropy</h3>
<p><b>mongoc_rand_add</b> and <b>mongoc_rand_seed</b> allow the user to directly provide entropy. They differ insofar as <b>mongoc_rand_seed</b> requires that each bit provided is fully random. <b>mongoc_rand_add</b> allows the user to specify the degree of randomness in the provided bytes as well.</p> <h3>Status</h3>
<p>The <b>mongoc_rand_status</b> function allows the user to check the status of the mongoc PRNG. This can be used to guarantee sufficient entropy at program startup, rather than waiting for runtime errors to occur.</p> <h3>mongoc_read_concern_t</h3>
<p>Read Concern abstraction</p> <h3>Synopsis</h3>
<p>New in MongoDB 3.2.</p>
<p>The <b>mongoc_read_concern_t</b> allows clients to choose a level of isolation for their reads. The default, MONGOC_READ_CONCERN_LEVEL_LOCAL, is right for the great majority of applications.</p>
<p>You can specify a read concern on connection objects, database objects, or collection objects.</p>
<p>See readConcern &lt;https://www.mongodb.com/docs/master/reference/readConcern/&gt; on the MongoDB website for more information.</p>
<p>Read Concern is only sent to MongoDB when it has explicitly been set by mongoc_read_concern_set_level() to anything other than NULL.</p> <h3>Read Concern Levels</h3>
<table style="border-style: solid;"> <tr style="border-bottom-style: solid;"> <td style="border-right-style: solid;">Macro</td> <td style="border-right-style: solid;">Description</td> <td>First MongoDB version</td> </tr> <tr style="border-bottom-style: solid;"> <td style="border-right-style: solid;">MONGOC_READ_CONCERN_LEVEL_LOCAL</td> <td style="border-right-style: solid;">Level &quot;local&quot;, the default.</td> <td>3.2</td> </tr> <tr style="border-bottom-style: solid;"> <td style="border-right-style: solid;">MONGOC_READ_CONCERN_LEVEL_MAJORITY</td> <td style="border-right-style: solid;">Level &quot;majority&quot;.</td> <td>3.2</td> </tr> <tr style="border-bottom-style: solid;"> <td style="border-right-style: solid;">MONGOC_READ_CONCERN_LEVEL_LINEARIZABLE</td> <td style="border-right-style: solid;">Level &quot;linearizable&quot;.</td> <td>3.4</td> </tr> <tr style="border-bottom-style: solid;"> <td style="border-right-style: solid;">MONGOC_READ_CONCERN_LEVEL_AVAILABLE</td> <td style="border-right-style: solid;">Level &quot;available&quot;.</td> <td>3.6</td> </tr> <tr> <td style="border-right-style: solid;">MONGOC_READ_CONCERN_LEVEL_SNAPSHOT</td> <td style="border-right-style: solid;">Level &quot;snapshot&quot;.</td> <td>4.0</td> </tr>
</table>
<p>For the sake of compatibility with future versions of MongoDB, mongoc_read_concern_set_level() allows any string, not just this list of known read concern levels.</p>
<p>See Read Concern Levels &lt;https://www.mongodb.com/docs/manual/reference/read-concern/#read-concern-levels&gt; in the MongoDB manual for more information about the individual read concern levels.</p> <h3>mongoc_read_mode_t</h3>
<p>Read Preference Modes</p> <h3>Synopsis</h3> 
<pre>typedef enum {
   MONGOC_READ_PRIMARY = (1 &lt;&lt; 0),
   MONGOC_READ_SECONDARY = (1 &lt;&lt; 1),
   MONGOC_READ_PRIMARY_PREFERRED = (1 &lt;&lt; 2) | MONGOC_READ_PRIMARY,
   MONGOC_READ_SECONDARY_PREFERRED = (1 &lt;&lt; 2) | MONGOC_READ_SECONDARY,
   MONGOC_READ_NEAREST = (1 &lt;&lt; 3) | MONGOC_READ_SECONDARY,
} mongoc_read_mode_t;
</pre>
<h3>Description</h3>
<p>This enum describes how reads should be dispatched. The default is MONGOC_READ_PRIMARY.</p>
<p>Please see the MongoDB website for a description of Read Preferences &lt;https://www.mongodb.com/docs/manual/core/read-preference/&gt;.</p> <h3>mongoc_read_prefs_t</h3>
<p>A read preference abstraction</p> <h3>Synopsis</h3>
<p>mongoc_read_prefs_t provides an abstraction on top of the MongoDB connection read preferences. It allows for hinting to the driver which nodes in a replica set should be accessed first and how.</p>
<p>You can specify a read preference mode on connection objects, database objects, collection objects, or per-operation. Generally, it makes the most sense to stick with the global default mode, <b>MONGOC_READ_PRIMARY</b>. All of the other modes come with caveats that won't be covered in great detail here.</p> <h3>Read Modes</h3>
<table style="border-style: solid;"> <tr style="border-bottom-style: solid;"> <td style="border-right-style: solid;">MONGOC_READ_PRIMARY</td> <td>Default mode. All operations read from the current replica set primary.</td> </tr> <tr style="border-bottom-style: solid;"> <td style="border-right-style: solid;">MONGOC_READ_SECONDARY</td> <td>All operations read from among the nearest secondary members of the replica set.</td> </tr> <tr style="border-bottom-style: solid;"> <td style="border-right-style: solid;">MONGOC_READ_PRIMARY_PREFERRED</td> <td>In most situations, operations read from the primary but if it is unavailable, operations read from secondary members.</td> </tr> <tr style="border-bottom-style: solid;"> <td style="border-right-style: solid;">MONGOC_READ_SECONDARY_PREFERRED</td> <td>In most situations, operations read from among the nearest secondary members, but if no secondaries are available, operations read from the primary.</td> </tr> <tr> <td style="border-right-style: solid;">MONGOC_READ_NEAREST</td> <td>Operations read from among the nearest members of the replica set, irrespective of the member's type.</td> </tr>
</table> <h3>Tag Sets</h3>
<p>Tag sets allow you to specify custom read preferences and write concerns so that your application can target operations to specific members.</p>
<p>Custom read preferences and write concerns evaluate tags sets in different ways: read preferences consider the value of a tag when selecting a member to read from, while write concerns ignore the value of a tag when selecting a member, except to consider whether or not the value is unique.</p>
<p>You can specify tag sets with the following read preference modes:</p> <ul> <li>primaryPreferred</li> <li>secondary</li> <li>secondaryPreferred</li> <li>nearest</li>
</ul><p>Tags are not compatible with <b>MONGOC_READ_PRIMARY</b> and, in general, only apply when selecting a secondary member of a set for a read operation. However, the nearest read mode, when combined with a tag set, will select the nearest member that matches the specified tag set, which may be a primary or secondary.</p>
<p>Tag sets are represented as a comma-separated list of colon-separated key-value pairs when provided as a connection string, e.g. dc:ny,rack:1.</p>
<p>To specify a list of tag sets, using multiple readPreferenceTags, e.g.</p> 
<pre>readPreferenceTags=dc:ny,rack:1;readPreferenceTags=dc:ny;readPreferenceTags=
</pre>
<p>Note the empty value for the last one, which means &quot;match any secondary as a last resort&quot;.</p>
<p>Order matters when using multiple readPreferenceTags.</p>
<p>Tag Sets can also be configured using mongoc_read_prefs_set_tags().</p>
<p>All interfaces use the same member selection logic to choose the member to which to direct read operations, basing the choice on read preference mode and tag sets.</p> <h3>Max Staleness</h3>
<p>When connected to replica set running MongoDB 3.4 or later, the driver estimates the staleness of each secondary based on lastWriteDate values provided in server hello responses.</p>
<p>Max Staleness is the maximum replication lag in seconds (wall clock time) that a secondary can suffer and still be eligible for reads. The default is <b>MONGOC_NO_MAX_STALENESS</b>, which disables staleness checks. Otherwise, it must be a positive integer at least <b>MONGOC_SMALLEST_MAX_STALENESS_SECONDS</b> (90 seconds).</p>
<p>Max Staleness is also supported by sharded clusters of replica sets if all servers run MongoDB 3.4 or later.</p> <h3>Hedged Reads</h3>
<p>Deprecated since version MongoDB: Server 8.0</p>
<p>Hedged reads are deprecated in MongoDB version 8.0 and will be removed in a future release.</p>

<p>When connecting to a sharded cluster running MongoDB 4.4 or later, reads can be sent in parallel to the two &quot;best&quot; hosts. Once one result returns, any other outstanding operations that were part of the hedged read are cancelled.</p>
<p>When the read preference mode is <b>MONGOC_READ_NEAREST</b> and the sharded cluster is running MongoDB 4.4 or later, hedged reads are enabled by default. Additionally, hedged reads may be explicitly enabled or disabled by calling mongoc_read_prefs_set_hedge() with a BSON document, e.g.</p> 
<pre>{
   enabled: true
}
</pre>
<p>Appropriate values for the <b>enabled</b> key are <b>true</b> or <b>false</b>.</p> <h3>mongoc_remove_flags_t</h3>
<p>Flags for deletion operations</p> <h3>Synopsis</h3> 
<pre>typedef enum {
   MONGOC_REMOVE_NONE = 0,
   MONGOC_REMOVE_SINGLE_REMOVE = 1 &lt;&lt; 0,
} mongoc_remove_flags_t;
</pre>
<h3>Description</h3>
<p>These flags correspond to the MongoDB wire protocol. They may be bitwise or'd together. They may change the number of documents that are removed during a remove command.</p> <h3>Flag Values</h3>
<table style="border-style: solid;"> <tr style="border-bottom-style: solid;"> <td style="border-right-style: solid;">MONGOC_REMOVE_NONE</td> <td>Specify no removal flags. All matching documents will be removed.</td> </tr> <tr> <td style="border-right-style: solid;">MONGOC_REMOVE_SINGLE_REMOVE</td> <td>Only remove the first matching document from the selector.</td> </tr>
</table> <h3>mongoc_server_api_t</h3>
<p>A versioned API to use for connections.</p> <h3>Synopsis</h3>
<p>Used to specify which version of the MongoDB server's API to use for driver connections.</p>
<p>The server API type takes a mongoc_server_api_version_t. It can optionally be strict about the list of allowed commands in that API version, and can also optionally provide errors for deprecated commands in that API version.</p>
<p>A mongoc_server_api_t can be set on a client, and will then be sent to MongoDB for most commands run using that client.</p> <h3>mongoc_server_api_version_t</h3>
<p>A representation of server API version numbers.</p> <h3>Synopsis</h3>
<p>Used to specify which version of the MongoDB server's API to use for driver connections.</p> <h3>Supported API Versions</h3>
<p>The driver currently supports the following MongoDB API versions:</p>
<table style="border-style: solid;"> <tr style="border-bottom-style: solid;"> <td style="border-right-style: solid;">Enum value</td> <td>MongoDB version string</td> </tr> <tr> <td style="border-right-style: solid;">MONGOC_SERVER_API_V1</td> <td>&quot;1&quot;</td> </tr>
</table> <h3>mongoc_server_description_t</h3>
<p>Server description</p> <h3>Synopsis</h3> 
<pre>#include &lt;mongoc/mongoc.h&gt;
typedef struct _mongoc_server_description_t mongoc_server_description_t
</pre>
<p><b>mongoc_server_description_t</b> holds information about a mongod or mongos the driver is connected to.</p> <h3>Lifecycle</h3>
<p>Clean up a <b>mongoc_server_description_t</b> with mongoc_server_description_destroy() when necessary.</p>
<p>Applications receive a temporary reference to a <b>mongoc_server_description_t</b> as a parameter to an SDAM Monitoring callback that must not be destroyed. See Introduction to Application Performance Monitoring.</p>
<p><b>See also:</b></p> <pre>mongoc_client_get_server_descriptions().</pre>

<h3>mongoc_session_opt_t</h3> 
<pre>#include &lt;mongoc/mongoc.h&gt;
typedef struct _mongoc_session_opt_t mongoc_session_opt_t;
</pre>
<h3>Synopsis</h3>
<p>Start a session with mongoc_client_start_session(), use the session for a sequence of operations and multi-document transactions, then free it with mongoc_client_session_destroy(). Any mongoc_cursor_t or mongoc_change_stream_t using a session must be destroyed before the session, and a session must be destroyed before the mongoc_client_t it came from.</p>
<p>By default, sessions are causally consistent &lt;https://www.mongodb.com/docs/manual/core/read-isolation-consistency-recency/#causal-consistency&gt;. To disable causal consistency, before starting a session create a mongoc_session_opt_t with mongoc_session_opts_new() and call mongoc_session_opts_set_causal_consistency(), then free the struct with mongoc_session_opts_destroy().</p>
<p>Unacknowledged writes are prohibited with sessions.</p>
<p>A mongoc_client_session_t must be used by only one thread at a time. Due to session pooling, mongoc_client_start_session() may return a session that has been idle for some time and is about to be closed after its idle timeout. Use the session within one minute of acquiring it to refresh the session and avoid a timeout.</p>
<p>See the example code for mongoc_session_opts_set_causal_consistency().</p> <h3>mongoc_socket_t</h3>
<p>Portable socket abstraction</p> <h3>Synopsis</h3> 
<pre>#include &lt;mongoc/mongoc.h&gt;
typedef struct _mongoc_socket_t mongoc_socket_t
</pre>
<h3>Synopsis</h3>
<p>This structure provides a socket abstraction that is friendlier for portability than BSD sockets directly. Inconsistencies between Linux, various BSDs, Solaris, and Windows are handled here.</p> <h3>mongoc_ssl_opt_t</h3> <h3>Synopsis</h3> 
<pre>typedef struct {
   const char *pem_file;
   const char *pem_pwd;
   const char *ca_file;
   const char *ca_dir;
   const char *crl_file;
   bool weak_cert_validation;
   bool allow_invalid_hostname;
   void *internal;
   void *padding[6];
} mongoc_ssl_opt_t;
</pre>
<p><b>Note:</b></p> <p>Though some API names include the term &quot;ssl&quot;, the C driver only support TLS protocols, which supersede SSL.</p><h3>Description</h3>
<p>This structure is used to set the TLS options for a mongoc_client_t or mongoc_client_pool_t.</p>
<p>Beginning in version 1.2.0, once a pool or client has any TLS options set, all connections use TLS, even if <b>ssl=true</b> is omitted from the MongoDB URI. Before, TLS options were ignored unless <b>tls=true</b> was included in the URI.</p>
<p>As of 1.4.0, the mongoc_client_pool_set_ssl_opts() and mongoc_client_set_ssl_opts() will not only shallow copy the struct, but will also copy the <b>const char*</b>. It is therefore no longer needed to make sure the values remain valid after setting them.</p>
<p><b>See also:</b></p> <pre>Configuring TLS &lt;https://www.mongodb.com/docs/languages/c/c-driver/current/libmongoc/guides/configuring_tls/&gt;</pre>

<pre>mongoc_client_set_ssl_opts()</pre>

<pre>mongoc_client_pool_set_ssl_opts()</pre>

<h3>mongoc_stream_buffered_t</h3> <h3>Synopsis</h3> 
<pre>typedef struct _mongoc_stream_buffered_t mongoc_stream_buffered_t;
</pre>
<h3>Description</h3>
<p><b>mongoc_stream_buffered_t</b> should be considered a subclass of mongoc_stream_t. It performs buffering on an underlying stream.</p>
<p><b>See also:</b></p> <pre>mongoc_stream_buffered_new()</pre>

<pre>mongoc_stream_destroy()</pre>

<h3>mongoc_stream_file_t</h3> <h3>Synopsis</h3> 
<pre>typedef struct _mongoc_stream_file_t mongoc_stream_file_t
</pre>
<p><b>mongoc_stream_file_t</b> is a mongoc_stream_t subclass for working with standard UNIX style file-descriptors.</p> <h3>mongoc_stream_socket_t</h3> <h3>Synopsis</h3> 
<pre>typedef struct _mongoc_stream_socket_t mongoc_stream_socket_t
</pre>
<p><b>mongoc_stream_socket_t</b> should be considered a subclass of mongoc_stream_t that works upon socket streams.</p> <h3>mongoc_stream_t</h3> <h3>Synopsis</h3> 
<pre>typedef struct _mongoc_stream_t mongoc_stream_t
</pre>
<p><b>mongoc_stream_t</b> provides a generic streaming IO abstraction based on a struct of pointers interface. The idea is to allow wrappers, perhaps other language drivers, to easily shim their IO system on top of <b>mongoc_stream_t</b>.</p>
<p>The API for the stream abstraction is currently private and non-extensible.</p> <h3>Stream Types</h3>
<p>There are a number of built in stream types that come with mongoc. The default configuration is a buffered unix stream. If TLS is in use, that in turn is wrapped in a tls stream.</p>
<p><b>See also:</b></p> <pre>mongoc_stream_buffered_t</pre>

<pre>mongoc_stream_file_t</pre>

<pre>mongoc_stream_socket_t</pre>

<pre>mongoc_stream_tls_t</pre>

<h3>mongoc_stream_tls_t</h3> <h3>Synopsis</h3> 
<pre>typedef struct _mongoc_stream_tls_t mongoc_stream_tls_t
</pre>
<p><b>mongoc_stream_tls_t</b> is a mongoc_stream_t subclass for working with TLS streams.</p> <h3>mongoc_topology_description_t</h3>
<p>Status of MongoDB Servers</p> <h3>Synopsis</h3> 
<pre>typedef struct _mongoc_topology_description_t mongoc_topology_description_t;
</pre>
<p><b>mongoc_topology_description_t</b> is an opaque type representing the driver's knowledge of the MongoDB server or servers it is connected to. Its API conforms to the SDAM Monitoring Specification &lt;https://github.com/mongodb/specifications/blob/master/source/server-discovery-and-monitoring/server-discovery-and-monitoring.md&gt;.</p>
<p>Applications receive a temporary reference to a <b>mongoc_topology_description_t</b> as a parameter to an SDAM Monitoring callback that must not be destroyed. See Introduction to Application Performance Monitoring.</p> <h3>mongoc_transaction_opt_t</h3> 
<pre>#include &lt;mongoc/mongoc.h&gt;
typedef struct _mongoc_transaction_opt_t mongoc_transaction_opt_t;
</pre>
<h3>Synopsis</h3>
<p>Options for starting a multi-document transaction.</p>
<p>When a session is first created with mongoc_client_start_session(), it inherits from the client the read concern, write concern, and read preference with which to start transactions. Each of these fields can be overridden independently. Create a mongoc_transaction_opt_t with mongoc_transaction_opts_new(), and pass a non-NULL option to any of the mongoc_transaction_opt_t setter functions:</p> <ul> <li>mongoc_transaction_opts_set_read_concern()</li> <li>mongoc_transaction_opts_set_write_concern()</li> <li>mongoc_transaction_opts_set_read_prefs()</li>
</ul><p>Pass the resulting transaction options to mongoc_client_session_start_transaction(). Each field set in the transaction options overrides the inherited client configuration.</p> <h3>Example</h3>
<p>example-transaction.c</p> 
<pre>/* gcc example-transaction.c -o example-transaction \
 *     $(pkg-config --cflags --libs libmongoc-1.0) */
/* ./example-transaction [CONNECTION_STRING] */
#include &lt;mongoc/mongoc.h&gt;
#include &lt;stdio.h&gt;
int
main(int argc, char *argv[])
{
   int exit_code = EXIT_FAILURE;
   mongoc_client_t *client = NULL;
   mongoc_database_t *database = NULL;
   mongoc_collection_t *collection = NULL;
   mongoc_client_session_t *session = NULL;
   mongoc_session_opt_t *session_opts = NULL;
   mongoc_transaction_opt_t *default_txn_opts = NULL;
   mongoc_transaction_opt_t *txn_opts = NULL;
   mongoc_read_concern_t *read_concern = NULL;
   mongoc_write_concern_t *write_concern = NULL;
   const char *uri_string = &quot;mongodb://127.0.0.1/?appname=transaction-example&quot;;
   mongoc_uri_t *uri;
   bson_error_t error;
   bson_t *doc = NULL;
   bson_t *insert_opts = NULL;
   int32_t i;
   int64_t start;
   bson_t reply = BSON_INITIALIZER;
   char *reply_json;
   bool r;
   mongoc_init();
   if (argc &gt; 1) {
      uri_string = argv[1];
   }
   uri = mongoc_uri_new_with_error(uri_string, &amp;error);
   if (!uri) {
      fprintf(stderr,
              &quot;failed to parse URI:\n&quot;
              &quot;error message: %s\n&quot;,
              error.message);
      goto done;
   }
   client = mongoc_client_new_from_uri(uri);
   if (!client) {
      goto done;
   }
   mongoc_client_set_error_api(client, 2);
   database = mongoc_client_get_database(client, &quot;example-transaction&quot;);
   /* inserting into a nonexistent collection normally creates it, but a
    * collection can't be created in a transaction; create it now */
   collection = mongoc_database_create_collection(database, &quot;collection&quot;, NULL, &amp;error);
   if (!collection) {
      /* code 48 is NamespaceExists, see error_codes.err in mongodb source */
      if (error.code == 48) {
         collection = mongoc_database_get_collection(database, &quot;collection&quot;);
      } else {
         fprintf(stderr, &quot;Failed to create collection: %s\n&quot;, error.message);
         goto done;
      }
   }
   /* a transaction's read preferences, read concern, and write concern can be
    * set on the client, on the default transaction options, or when starting
    * the transaction. for the sake of this example, set read concern on the
    * default transaction options. */
   default_txn_opts = mongoc_transaction_opts_new();
   read_concern = mongoc_read_concern_new();
   mongoc_read_concern_set_level(read_concern, &quot;snapshot&quot;);
   mongoc_transaction_opts_set_read_concern(default_txn_opts, read_concern);
   session_opts = mongoc_session_opts_new();
   mongoc_session_opts_set_default_transaction_opts(session_opts, default_txn_opts);
   session = mongoc_client_start_session(client, session_opts, &amp;error);
   if (!session) {
      fprintf(stderr, &quot;Failed to start session: %s\n&quot;, error.message);
      goto done;
   }
   /* in this example, set write concern when starting the transaction */
   txn_opts = mongoc_transaction_opts_new();
   write_concern = mongoc_write_concern_new();
   mongoc_write_concern_set_wmajority(write_concern, 1000 /* wtimeout */);
   mongoc_transaction_opts_set_write_concern(txn_opts, write_concern);
   insert_opts = bson_new();
   if (!mongoc_client_session_append(session, insert_opts, &amp;error)) {
      fprintf(stderr, &quot;Could not add session to opts: %s\n&quot;, error.message);
      goto done;
   }
retry_transaction:
   r = mongoc_client_session_start_transaction(session, txn_opts, &amp;error);
   if (!r) {
      fprintf(stderr, &quot;Failed to start transaction: %s\n&quot;, error.message);
      goto done;
   }
   /* insert two documents - on error, retry the whole transaction */
   for (i = 0; i &lt; 2; i++) {
      doc = BCON_NEW(&quot;_id&quot;, BCON_INT32(i));
      bson_destroy(&amp;reply);
      r = mongoc_collection_insert_one(collection, doc, insert_opts, &amp;reply, &amp;error);
      bson_destroy(doc);
      if (!r) {
         fprintf(stderr, &quot;Insert failed: %s\n&quot;, error.message);
         mongoc_client_session_abort_transaction(session, NULL);
         /* a network error, primary failover, or other temporary error in a
          * transaction includes {&quot;errorLabels&quot;: [&quot;TransientTransactionError&quot;]},
          * meaning that trying the entire transaction again may succeed
          */
         if (mongoc_error_has_label(&amp;reply, &quot;TransientTransactionError&quot;)) {
            goto retry_transaction;
         }
         goto done;
      }
      reply_json = bson_as_relaxed_extended_json(&amp;reply, NULL);
      printf(&quot;%s\n&quot;, reply_json);
      bson_free(reply_json);
   }
   /* in case of transient errors, retry for 5 seconds to commit transaction */
   start = bson_get_monotonic_time();
   while (bson_get_monotonic_time() - start &lt; 5 * 1000 * 1000) {
      bson_destroy(&amp;reply);
      r = mongoc_client_session_commit_transaction(session, &amp;reply, &amp;error);
      if (r) {
         /* success */
         break;
      } else {
         fprintf(stderr, &quot;Warning: commit failed: %s\n&quot;, error.message);
         if (mongoc_error_has_label(&amp;reply, &quot;TransientTransactionError&quot;)) {
            goto retry_transaction;
         } else if (mongoc_error_has_label(&amp;reply, &quot;UnknownTransactionCommitResult&quot;)) {
            /* try again to commit */
            continue;
         }
         /* unrecoverable error trying to commit */
         break;
      }
   }
   exit_code = EXIT_SUCCESS;
done:
   bson_destroy(&amp;reply);
   bson_destroy(insert_opts);
   mongoc_write_concern_destroy(write_concern);
   mongoc_read_concern_destroy(read_concern);
   mongoc_transaction_opts_destroy(txn_opts);
   mongoc_transaction_opts_destroy(default_txn_opts);
   mongoc_client_session_destroy(session);
   mongoc_collection_destroy(collection);
   mongoc_database_destroy(database);
   mongoc_uri_destroy(uri);
   mongoc_client_destroy(client);
   mongoc_cleanup();
   return exit_code;
}
</pre>
<h3>mongoc_transaction_state_t</h3>
<p>Constants for transaction states</p> <h3>Synopsis</h3> 
<pre>typedef enum {
  MONGOC_TRANSACTION_NONE = 0,
  MONGOC_TRANSACTION_STARTING = 1,
  MONGOC_TRANSACTION_IN_PROGRESS = 2,
  MONGOC_TRANSACTION_COMMITTED = 3,
  MONGOC_TRANSACTION_ABORTED = 4,
} mongoc_transaction_state_t;
</pre>
<h3>Description</h3>
<p>These constants describe the current transaction state of a session.</p> <h3>Flag Values</h3>
<table style="border-style: solid;"> <tr style="border-bottom-style: solid;"> <td style="border-right-style: solid;">MONGOC_TRANSACTION_NONE</td> <td>There is no transaction in progress.</td> </tr> <tr style="border-bottom-style: solid;"> <td style="border-right-style: solid;">MONGOC_TRANSACTION_STARTING</td> <td>A transaction has been started, but no operation has been sent to the server.</td> </tr> <tr style="border-bottom-style: solid;"> <td style="border-right-style: solid;">MONGOC_TRANSACTION_IN_PROGRESS</td> <td>A transaction is in progress.</td> </tr> <tr style="border-bottom-style: solid;"> <td style="border-right-style: solid;">MONGOC_TRANSACTION_COMMITTED</td> <td>The transaction was committed.</td> </tr> <tr> <td style="border-right-style: solid;">MONGOC_TRANSACTION_ABORTED</td> <td>The transaction was aborted.</td> </tr>
</table> <h3>mongoc_update_flags_t</h3>
<p>Flags for update operations</p> <h3>Synopsis</h3> 
<pre>typedef enum {
   MONGOC_UPDATE_NONE = 0,
   MONGOC_UPDATE_UPSERT = 1 &lt;&lt; 0,
   MONGOC_UPDATE_MULTI_UPDATE = 1 &lt;&lt; 1,
} mongoc_update_flags_t;
#define MONGOC_UPDATE_NO_VALIDATE (1U &lt;&lt; 31)
</pre>
<h3>Description</h3>
<p>These flags correspond to the MongoDB wire protocol. They may be bitwise or'd together. The allow for modifying the way an update is performed in the MongoDB server.</p> <h3>Flag Values</h3>
<table style="border-style: solid;"> <tr style="border-bottom-style: solid;"> <td style="border-right-style: solid;">MONGOC_UPDATE_NONE</td> <td>No update flags set.</td> </tr> <tr style="border-bottom-style: solid;"> <td style="border-right-style: solid;">MONGOC_UPDATE_UPSERT</td> <td>If an upsert should be performed.</td> </tr> <tr style="border-bottom-style: solid;"> <td style="border-right-style: solid;">MONGOC_UPDATE_MULTI_UPDATE</td> <td>If more than a single matching document should be updated. By default only the first document is updated.</td> </tr> <tr> <td style="border-right-style: solid;">MONGOC_UPDATE_NO_VALIDATE</td> <td>Do not perform client side BSON validations when performing an update. This is useful if you already know your BSON documents are valid.</td> </tr>
</table> <h3>mongoc_uri_t</h3> <h3>Synopsis</h3> 
<pre>typedef struct _mongoc_uri_t mongoc_uri_t;
</pre>
<h3>Description</h3>
<p><b>mongoc_uri_t</b> provides an abstraction on top of the MongoDB connection URI format. It provides standardized parsing as well as convenience methods for extracting useful information such as replica hosts or authorization information.</p>
<p>See Connection String URI Reference &lt;https://www.mongodb.com/docs/manual/reference/connection-string/&gt; on the MongoDB website for more information.</p> <h3>Format</h3> 
<pre>mongodb[+srv]://                             &lt;1&gt;
   [username:password@]                      &lt;2&gt;
   host1                                     &lt;3&gt;
   [:port1]                                  &lt;4&gt;
   [,host2[:port2],...[,hostN[:portN]]]      &lt;5&gt;
   [/[database]                              &lt;6&gt;
   [?options]]                               &lt;7&gt;
</pre>
<dl> 
<dt>1.</dt> 
<dd>&quot;mongodb&quot; is the specifier of the MongoDB protocol. Use &quot;mongodb+srv&quot; with a single service name in place of &quot;host1&quot; to specify the initial list of servers with an SRV record.</dd> 
<dt>2.</dt> 
<dd>An optional username and password.</dd> 
<dt>3.</dt> 
<dd>The only required part of the uri. This specifies either a hostname, IPv4 address, IPv6 address enclosed in &quot;[&quot; and &quot;]&quot;, or UNIX domain socket.</dd> 
<dt>4.</dt> 
<dd>An optional port number. Defaults to :27017.</dd> 
<dt>5.</dt> 
<dd>Extra optional hosts and ports. You would specify multiple hosts, for example, for connections to replica sets.</dd> 
<dt>6.</dt> 
<dd>The name of the database to authenticate if the connection string includes authentication credentials. If /database is not specified and the connection string includes credentials, defaults to the 'admin' database.</dd> 
<dt>7.</dt> 
<dd>Connection specific options.</dd>
</dl><p><b>Note:</b></p> <p>Option names are case-insensitive. Do not repeat the same option (e.g. &quot;mongodb://localhost/db?opt=value1&amp;OPT=value2&quot;) since this may have unexpected results.</p><p>The MongoDB C Driver exposes constants for each supported connection option. These constants make it easier to discover connection options, but their string values can be used as well.</p>
<p>For example, the following calls are equal.</p> 
<pre>uri = mongoc_uri_new (&quot;mongodb://localhost/?&quot; MONGOC_URI_APPNAME &quot;=applicationName&quot;);
uri = mongoc_uri_new (&quot;mongodb://localhost/?appname=applicationName&quot;);
uri = mongoc_uri_new (&quot;mongodb://localhost/?appName=applicationName&quot;);
</pre>
<h3>Replica Set Example</h3>
<p>To describe a connection to a replica set named 'test' with the following mongod hosts:</p> <ul> <li><b>db1.example.com</b> on port <b>27017</b></li> <li><b>db2.example.com</b> on port <b>2500</b></li>
</ul><p>You would use a connection string that resembles the following.</p> 
<pre>mongodb://db1.example.com,db2.example.com:2500/?replicaSet=test
</pre>
<h3>SRV Example</h3>
<p>If you have configured an SRV record &lt;https://www.ietf.org/rfc/rfc2782.txt&gt; with a name like &quot;_mongodb._tcp.server.example.com&quot; whose records are a list of one or more MongoDB server hostnames, use a connection string like this:</p> 
<pre>uri = mongoc_uri_new (&quot;mongodb+srv://server.example.com/?replicaSet=rs&amp;appName=applicationName&quot;);
</pre>
<p>The driver prefixes the service name with &quot;_mongodb._tcp.&quot;, then performs a DNS SRV query to resolve the service name to one or more hostnames. If this query succeeds, the driver performs a DNS TXT query on the service name (without the &quot;_mongodb._tcp&quot; prefix) for additional URI options configured as TXT records.</p>
<p>On Unix, the MongoDB C Driver relies on libresolv to look up SRV and TXT records. If libresolv is unavailable, then using a &quot;mongodb+srv&quot; URI will cause an error. If your libresolv lacks <b>res_nsearch</b> then the driver will fall back to <b>res_search</b>, which is not thread-safe.</p>
<p>Set the environment variable <b>MONGOC_EXPERIMENTAL_SRV_PREFER_TCP</b> to prefer TCP for the initial queries. The environment variable is ignored for <b>res_search</b>. Large DNS responses over UDP may be truncated due to UDP size limitations. DNS resolvers are expected to retry over TCP if the UDP response indicates truncation. Some observed DNS environments do not set the truncation flag (TC), preventing the TCP retry. This environment variable is currently experimental and subject to change.</p> <h3>IPv4 and IPv6</h3>
<p>If connecting to a hostname that has both IPv4 and IPv6 DNS records, the behavior follows RFC-6555 &lt;https://www.ietf.org/rfc/rfc6555.txt&gt;. A connection to the IPv6 address is attempted first. If IPv6 fails, then a connection is attempted to the IPv4 address. If the connection attempt to IPv6 does not complete within 250ms, then IPv4 is tried in parallel. Whichever succeeds connection first cancels the other. The successful DNS result is cached for 10 minutes.</p>
<p>As a consequence, attempts to connect to a mongod only listening on IPv4 may be delayed if there are both A (IPv4) and AAAA (IPv6) DNS records associated with the host.</p>
<p>To avoid a delay, configure hostnames to match the MongoDB configuration. That is, only create an A record if the mongod is only listening on IPv4.</p> <h3>Connection Options</h3>
<table style="border-style: solid;"> <tr style="border-bottom-style: solid;"> <td style="border-right-style: solid;">Constant</td> <td style="border-right-style: solid;">Key</td> <td style="border-right-style: solid;">Default</td> <td>Description</td> </tr> <tr style="border-bottom-style: solid;"> <td style="border-right-style: solid;">MONGOC_URI_RETRYREADS</td> <td style="border-right-style: solid;">retryreads</td> <td style="border-right-style: solid;">true</td> <td>If &quot;true&quot; and the server is a MongoDB 3.6+ standalone, replica set, or sharded cluster, the driver safely retries a read that failed due to a network error or replica set failover.</td> </tr> <tr style="border-bottom-style: solid;"> <td style="border-right-style: solid;">MONGOC_URI_RETRYWRITES</td> <td style="border-right-style: solid;">retrywrites</td> <td style="border-right-style: solid;">true if driver built w/ TLS</td> <td>If &quot;true&quot; and the server is a MongoDB 3.6+ replica set or sharded cluster, the driver safely retries a write that failed due to a network error or replica set failover. Only inserts, updates of single documents, or deletes of single documents are retried.</td> </tr> <tr style="border-bottom-style: solid;"> <td style="border-right-style: solid;">MONGOC_URI_MAXADAPTIVERETRIES</td> <td style="border-right-style: solid;">maxadaptiveretries</td> <td style="border-right-style: solid;">2</td> <td>The maximum number of times the driver retries an operation that fails with a SystemOverloadedError. Must be a non-negative integer. This option works with MongoDB Atlas Server Version 9.0 and above.</td> </tr> <tr style="border-bottom-style: solid;"> <td style="border-right-style: solid;">MONGOC_URI_ENABLEOVERLOADRETARGETING</td> <td style="border-right-style: solid;">enableoverloadretargeting</td> <td style="border-right-style: solid;">false</td> <td>If &quot;true&quot;, the driver deprioritizes servers which returned a SystemOverloadedError when selecting a server to retry an operation. This option works with MongoDB Atlas Server Version 9.0 and above.</td> </tr> <tr style="border-bottom-style: solid;"> <td style="border-right-style: solid;">MONGOC_URI_APPNAME</td> <td style="border-right-style: solid;">appname</td> <td style="border-right-style: solid;">Empty (no appname)</td> <td>The client application name. This value is used by MongoDB when it logs connection information and profile information, such as slow queries.</td> </tr> <tr style="border-bottom-style: solid;"> <td style="border-right-style: solid;">MONGOC_URI_TLS</td> <td style="border-right-style: solid;">tls</td> <td style="border-right-style: solid;">Empty (not set, same as false)</td> <td>{true|false}, indicating if TLS must be used. (See also mongoc_client_set_ssl_opts() and mongoc_client_pool_set_ssl_opts().)</td> </tr> <tr style="border-bottom-style: solid;"> <td style="border-right-style: solid;">MONGOC_URI_COMPRESSORS</td> <td style="border-right-style: solid;">compressors</td> <td style="border-right-style: solid;">Empty (no compressors)</td> <td>Comma separated list of compressors, if any, to use to compress the wire protocol messages. Snappy, zlib, and zstd are optional build time dependencies, and enable the &quot;snappy&quot;, &quot;zlib&quot;, and &quot;zstd&quot; values respectively.</td> </tr> <tr style="border-bottom-style: solid;"> <td style="border-right-style: solid;">MONGOC_URI_CONNECTTIMEOUTMS</td> <td style="border-right-style: solid;">connecttimeoutms</td> <td style="border-right-style: solid;">10,000 ms (10 seconds)</td> <td>This setting applies to new server connections. It is also used as the socket timeout for server discovery and monitoring operations.</td> </tr> <tr style="border-bottom-style: solid;"> <td style="border-right-style: solid;">MONGOC_URI_SOCKETTIMEOUTMS</td> <td style="border-right-style: solid;">sockettimeoutms</td> <td style="border-right-style: solid;">300,000 ms (5 minutes)</td> <td>The time in milliseconds to attempt to send or receive on a socket before the attempt times out.</td> </tr> <tr style="border-bottom-style: solid;"> <td style="border-right-style: solid;">MONGOC_URI_REPLICASET</td> <td style="border-right-style: solid;">replicaset</td> <td style="border-right-style: solid;">Empty (no replicaset)</td> <td>The name of the Replica Set that the driver should connect to.</td> </tr> <tr style="border-bottom-style: solid;"> <td style="border-right-style: solid;">MONGOC_URI_ZLIBCOMPRESSIONLEVEL</td> <td style="border-right-style: solid;">zlibcompressionlevel</td> <td style="border-right-style: solid;">-1</td> <td>When the MONGOC_URI_COMPRESSORS includes &quot;zlib&quot; this options configures the zlib compression level, when the zlib compressor is used to compress client data.</td> </tr> <tr style="border-bottom-style: solid;"> <td style="border-right-style: solid;">MONGOC_URI_LOADBALANCED</td> <td style="border-right-style: solid;">loadbalanced</td> <td style="border-right-style: solid;">false</td> <td>If true, this indicates the driver is connecting to a MongoDB cluster behind a load balancer.</td> </tr> <tr> <td style="border-right-style: solid;">MONGOC_URI_SRVMAXHOSTS</td> <td style="border-right-style: solid;">srvmaxhosts</td> <td style="border-right-style: solid;">0</td> <td>If zero, the number of hosts in DNS results is unlimited. If greater than zero, the number of hosts in DNS results is limited to being less than or equal to the given value.</td> </tr>
</table>
<p><b>Warning:</b></p> <p>Setting any of the *timeoutMS options above to either <b>0</b> or a negative value is discouraged due to unspecified and inconsistent behavior. The &quot;default value&quot; historically specified as a fallback for <b>0</b> or a negative value is NOT related to the default values for the *timeoutMS options documented above. The meaning of a timeout of <b>0</b> or a negative value may vary depending on the operation being executed, even when specified by the same URI option. To specify the documented default value for a *timeoutMS option, use the MONGOC_DEFAULT_* constants defined in <b>mongoc-client.h</b> instead.</p><h3>Authentication Options</h3>
<table style="border-style: solid;"> <tr style="border-bottom-style: solid;"> <td style="border-right-style: solid;">Constant</td> <td style="border-right-style: solid;">Key</td> <td>Description</td> </tr> <tr style="border-bottom-style: solid;"> <td style="border-right-style: solid;">MONGOC_URI_AUTHMECHANISM</td> <td style="border-right-style: solid;">authmechanism</td> <td>Specifies the mechanism to use when authenticating as the provided user. See Authentication &lt;https://www.mongodb.com/docs/languages/c/c-driver/current/libmongoc/authentication/&gt; for supported values.</td> </tr> <tr style="border-bottom-style: solid;"> <td style="border-right-style: solid;">MONGOC_URI_AUTHMECHANISMPROPERTIES</td> <td style="border-right-style: solid;">authmechanismproperties</td> <td>Additional properties for the specified mechanism using key-value pair format, e.g. <b>key1:value1,key2:value2</b>.</td> </tr> <tr> <td style="border-right-style: solid;">MONGOC_URI_AUTHSOURCE</td> <td style="border-right-style: solid;">authsource</td> <td>The name of the database to which authentication commands are sent or <b>$external</b> depending on the specified mechanism. Overrides the auth database in the URI when applicable.</td> </tr>
</table> <h3>Mechanism Properties</h3>
<p>The following properties may be specified as key-value pairs for the <b>MONGOC_URI_AUTHMECHANISMPROPERTIES</b> option.</p>
<p>Invalid or unsupported properties may be reported as a client error when a corresponding authentication mechanism is also specified.</p> <h3>MONGODB-OIDC</h3>
<table style="border-style: solid;"> <tr style="border-bottom-style: solid;"> <td style="border-right-style: solid;">Key</td> <td>Value</td> </tr> <tr style="border-bottom-style: solid;"> <td style="border-right-style: solid;">ENVIRONMENT</td> <td>The name of a built-in OIDC provider integration. Must be one of [&quot;azure&quot;, &quot;gcp&quot;, &quot;k8s&quot;].</td> </tr> <tr> <td style="border-right-style: solid;">TOKEN_RESOURCE</td> <td>The URI of the target resource. <b>ENVIRONMENT</b> must be one of [&quot;azure&quot;, &quot;gcp&quot;].</td> </tr>
</table>
<p><b>Warning:</b></p> <p>A <b>TOKEN_RESOURCE</b> property value MUST NOT contain the comma character &quot;,&quot; when specified as a connection string query option, even when percent-encoded. A value containing a comma character may be set using mongoc_uri_set_mechanism_properties() instead. However, the value MAY contain the colon character &quot;:&quot;, as only the first colon is interpreted as a key-value delimiter.</p><h3>GSSAPI</h3>
<table style="border-style: solid;"> <tr style="border-bottom-style: solid;"> <td style="border-right-style: solid;">Key</td> <td>Value</td> </tr> <tr style="border-bottom-style: solid;"> <td style="border-right-style: solid;">SERVICE_NAME</td> <td>Optional. Defaults to &quot;mongodb&quot;.</td> </tr> <tr style="border-bottom-style: solid;"> <td style="border-right-style: solid;">CANONICALIZE_HOST_NAME</td> <td>Optional. Must be one of [&quot;false&quot;, &quot;true&quot;]. &quot;false&quot; performs no canonicalization (aka &quot;none&quot;). &quot;true&quot; performs a forward DNS lookup and then a reverse lookup on that value to canonicalize the hostname (aka &quot;forwardAndReverse&quot;).</td> </tr> <tr style="border-bottom-style: solid;"> <td style="border-right-style: solid;">SERVICE_REALM</td> <td>Optional. May be needed for cross-realm authentication where the user and service exist in different realms.</td> </tr> <tr> <td style="border-right-style: solid;">SERVICE_HOST</td> <td>Optional. May be needed to use a service host that differs from the initial role.</td> </tr>
</table> <h3>MONGODB-AWS</h3>
<table style="border-style: solid;"> <tr style="border-bottom-style: solid;"> <td style="border-right-style: solid;">Key</td> <td>Value</td> </tr> <tr> <td style="border-right-style: solid;">AWS_SESSION_TOKEN</td> <td>Optional. An AWS session token to use for authentication with temporary credentials.</td> </tr>
</table> <h3>Deprecated Mechanism Property Options</h3>
<p>The following options have been deprecated and may be removed from future releases of libmongoc.</p>
<table style="border-style: solid;"> <tr style="border-bottom-style: solid;"> <td style="border-right-style: solid;">Constant</td> <td style="border-right-style: solid;">Key</td> <td style="border-right-style: solid;">Deprecated For</td> <td>Key</td> </tr> <tr style="border-bottom-style: solid;"> <td style="border-right-style: solid;">MONGOC_URI_CANONICALIZEHOSTNAME</td> <td style="border-right-style: solid;">canonicalizehostname</td> <td style="border-right-style: solid;">MONGOC_URI_AUTHMECHANISMPROPERTIES (CANONICALIZE_HOST_NAME)</td> <td>authmechanismproperties</td> </tr> <tr> <td style="border-right-style: solid;">MONGOC_URI_GSSAPISERVICENAME</td> <td style="border-right-style: solid;">gssapiservicename</td> <td style="border-right-style: solid;">MONGOC_URI_AUTHMECHANISMPROPERTIES (SERVICE_NAME)</td> <td>authmechanismproperties</td> </tr>
</table> <h3>TLS Options</h3>
<table style="border-style: solid;"> <tr style="border-bottom-style: solid;"> <td style="border-right-style: solid;">Constant</td> <td style="border-right-style: solid;">Key</td> <td>Description</td> </tr> <tr style="border-bottom-style: solid;"> <td style="border-right-style: solid;">MONGOC_URI_TLS</td> <td style="border-right-style: solid;">tls</td> <td>{true|false}, indicating if TLS must be used.</td> </tr> <tr style="border-bottom-style: solid;"> <td style="border-right-style: solid;">MONGOC_URI_TLSCERTIFICATEKEYFILE</td> <td style="border-right-style: solid;">tlscertificatekeyfile</td> <td>Path to PEM formatted Private Key, with its Public Certificate concatenated at the end.</td> </tr> <tr style="border-bottom-style: solid;"> <td style="border-right-style: solid;">MONGOC_URI_TLSCERTIFICATEKEYFILEPASSWORD</td> <td style="border-right-style: solid;">tlscertificatekeypassword</td> <td>The password, if any, to use to unlock encrypted Private Key.</td> </tr> <tr style="border-bottom-style: solid;"> <td style="border-right-style: solid;">MONGOC_URI_TLSCAFILE</td> <td style="border-right-style: solid;">tlscafile</td> <td>One, or a bundle of, Certificate Authorities whom should be considered to be trusted.</td> </tr> <tr style="border-bottom-style: solid;"> <td style="border-right-style: solid;">MONGOC_URI_TLSALLOWINVALIDCERTIFICATES</td> <td style="border-right-style: solid;">tlsallowinvalidcertificates</td> <td>Accept and ignore certificate verification errors (e.g. untrusted issuer, expired, etc.)</td> </tr> <tr style="border-bottom-style: solid;"> <td style="border-right-style: solid;">MONGOC_URI_TLSALLOWINVALIDHOSTNAMES</td> <td style="border-right-style: solid;">tlsallowinvalidhostnames</td> <td>Ignore hostname verification of the certificate (e.g. Man In The Middle, using valid certificate, but issued for another hostname)</td> </tr> <tr style="border-bottom-style: solid;"> <td style="border-right-style: solid;">MONGOC_URI_TLSINSECURE</td> <td style="border-right-style: solid;">tlsinsecure</td> <td>{true|false}, indicating if insecure TLS options should be used. Currently this implies MONGOC_URI_TLSALLOWINVALIDCERTIFICATES and MONGOC_URI_TLSALLOWINVALIDHOSTNAMES.</td> </tr> <tr style="border-bottom-style: solid;"> <td style="border-right-style: solid;">MONGOC_URI_TLSDISABLECERTIFICATEREVOCATIONCHECK</td> <td style="border-right-style: solid;">tlsdisablecertificaterevocationcheck</td> <td>{true|false}, indicates if revocation checking (CRL / OCSP) should be disabled.</td> </tr> <tr> <td style="border-right-style: solid;">MONGOC_URI_TLSDISABLEOCSPENDPOINTCHECK</td> <td style="border-right-style: solid;">tlsdisableocspendpointcheck</td> <td>{true|false}, indicates if OCSP responder endpoints should not be requested when an OCSP response is not stapled.</td> </tr>
</table>
<p>See Configuring TLS &lt;https://www.mongodb.com/docs/languages/c/c-driver/current/libmongoc/guides/configuring_tls/&gt; for details about these options and about building libmongoc with TLS support.</p> <h3>Deprecated SSL Options</h3>
<p>The following options have been deprecated and may be removed from future releases of libmongoc.</p>
<table style="border-style: solid;"> <tr style="border-bottom-style: solid;"> <td style="border-right-style: solid;">Constant</td> <td style="border-right-style: solid;">Key</td> <td style="border-right-style: solid;">Deprecated For</td> <td>Key</td> </tr> <tr style="border-bottom-style: solid;"> <td style="border-right-style: solid;">MONGOC_URI_SSL</td> <td style="border-right-style: solid;">ssl</td> <td style="border-right-style: solid;">MONGOC_URI_TLS</td> <td>tls</td> </tr> <tr style="border-bottom-style: solid;"> <td style="border-right-style: solid;">MONGOC_URI_SSLCLIENTCERTIFICATEKEYFILE</td> <td style="border-right-style: solid;">sslclientcertificatekeyfile</td> <td style="border-right-style: solid;">MONGOC_URI_TLSCERTIFICATEKEYFILE</td> <td>tlscertificatekeyfile</td> </tr> <tr style="border-bottom-style: solid;"> <td style="border-right-style: solid;">MONGOC_URI_SSLCLIENTCERTIFICATEKEYPASSWORD</td> <td style="border-right-style: solid;">sslclientcertificatekeypassword</td> <td style="border-right-style: solid;">MONGOC_URI_TLSCERTIFICATEKEYFILEPASSWORD</td> <td>tlscertificatekeypassword</td> </tr> <tr style="border-bottom-style: solid;"> <td style="border-right-style: solid;">MONGOC_URI_SSLCERTIFICATEAUTHORITYFILE</td> <td style="border-right-style: solid;">sslcertificateauthorityfile</td> <td style="border-right-style: solid;">MONGOC_URI_TLSCAFILE</td> <td>tlscafile</td> </tr> <tr style="border-bottom-style: solid;"> <td style="border-right-style: solid;">MONGOC_URI_SSLALLOWINVALIDCERTIFICATES</td> <td style="border-right-style: solid;">sslallowinvalidcertificates</td> <td style="border-right-style: solid;">MONGOC_URI_TLSALLOWINVALIDCERTIFICATES</td> <td>tlsallowinvalidcertificates</td> </tr> <tr> <td style="border-right-style: solid;">MONGOC_URI_SSLALLOWINVALIDHOSTNAMES</td> <td style="border-right-style: solid;">sslallowinvalidhostnames</td> <td style="border-right-style: solid;">MONGOC_URI_TLSALLOWINVALIDHOSTNAMES</td> <td>tlsallowinvalidhostnames</td> </tr>
</table> <h3>Server Discovery, Monitoring, and Selection Options</h3>
<p>Clients in a mongoc_client_pool_t share a topology scanner that runs on a background thread. The thread wakes every <b>heartbeatFrequencyMS</b> (default 10 seconds) to scan all MongoDB servers in parallel. Whenever an application operation requires a server that is not known--for example, if there is no known primary and your application attempts an insert--the thread rescans all servers every half-second. In this situation the pooled client waits up to <b>serverSelectionTimeoutMS</b> (default 30 seconds) for the thread to find a server suitable for the operation, then returns an error with domain <b>MONGOC_ERROR_SERVER_SELECTION</b>.</p>
<p>Technically, the total time an operation may wait while a pooled client scans the topology is controlled both by <b>serverSelectionTimeoutMS</b> and <b>connectTimeoutMS</b>. The longest wait occurs if the last scan begins just at the end of the selection timeout, and a slow or down server requires the full connection timeout before the client gives up.</p>
<p>A non-pooled client is single-threaded. Every <b>heartbeatFrequencyMS</b>, it blocks the next application operation while it does a parallel scan. This scan takes as long as needed to check the slowest server: roughly <b>connectTimeoutMS</b>. Therefore the default <b>heartbeatFrequencyMS</b> for single-threaded clients is greater than for pooled clients: 60 seconds.</p>
<p>By default, single-threaded (non-pooled) clients scan only once when an operation requires a server that is not known. If you attempt an insert and there is no known primary, the client checks all servers once trying to find it, then succeeds or returns an error with domain <b>MONGOC_ERROR_SERVER_SELECTION</b>. But if you set <b>serverSelectionTryOnce</b> to &quot;false&quot;, the single-threaded client loops, checking all servers every half-second, until <b>serverSelectionTimeoutMS</b>.</p>
<p>The total time an operation may wait for a single-threaded client to scan the topology is determined by <b>connectTimeoutMS</b> in the try-once case, or <b>serverSelectionTimeoutMS</b> and <b>connectTimeoutMS</b> if <b>serverSelectionTryOnce</b> is set &quot;false&quot;.</p>
<table style="border-style: solid;"> <tr style="border-bottom-style: solid;"> <td style="border-right-style: solid;">Constant</td> <td style="border-right-style: solid;">Key</td> <td>Description</td> </tr> <tr style="border-bottom-style: solid;"> <td style="border-right-style: solid;">MONGOC_URI_HEARTBEATFREQUENCYMS</td> <td style="border-right-style: solid;">heartbeatfrequencyms</td> <td>The interval between server monitoring checks. Defaults to 10,000ms (10 seconds) in pooled (multi-threaded) mode, 60,000ms (60 seconds) in non-pooled mode (single-threaded).</td> </tr> <tr style="border-bottom-style: solid;"> <td style="border-right-style: solid;">MONGOC_URI_SERVERSELECTIONTIMEOUTMS</td> <td style="border-right-style: solid;">serverselectiontimeoutms</td> <td>A timeout in milliseconds to block for server selection before throwing an exception. The default is 30,0000ms (30 seconds).</td> </tr> <tr style="border-bottom-style: solid;"> <td style="border-right-style: solid;">MONGOC_URI_SERVERSELECTIONTRYONCE</td> <td style="border-right-style: solid;">serverselectiontryonce</td> <td>If &quot;true&quot;, the driver scans the topology exactly once after server selection fails, then either selects a server or returns an error. If it is false, then the driver repeatedly searches for a suitable server for up to <b>serverSelectionTimeoutMS</b> milliseconds (pausing a half second between attempts). The default for <b>serverSelectionTryOnce</b> is &quot;false&quot; for pooled clients, otherwise &quot;true&quot;. Pooled clients ignore serverSelectionTryOnce; they signal the thread to rescan the topology every half-second until serverSelectionTimeoutMS expires.</td> </tr> <tr style="border-bottom-style: solid;"> <td style="border-right-style: solid;">MONGOC_URI_SOCKETCHECKINTERVALMS</td> <td style="border-right-style: solid;">socketcheckintervalms</td> <td>Only applies to single threaded clients. If a socket has not been used within this time, its connection is checked with a quick &quot;hello&quot; call before it is used again. Defaults to 5,000ms (5 seconds).</td> </tr> <tr> <td style="border-right-style: solid;">MONGOC_URI_DIRECTCONNECTION</td> <td style="border-right-style: solid;">directconnection</td> <td>If &quot;true&quot;, the driver connects to a single server directly and will not monitor additional servers. If &quot;false&quot;, the driver connects based on the presence and value of the <b>replicaSet</b> option.</td> </tr>
</table>
<p>Setting any of the *TimeoutMS options above to <b>0</b> will be interpreted as &quot;use the default value&quot;.</p> <h3>Connection Pool Options</h3>
<p>These options govern the behavior of a mongoc_client_pool_t. They are ignored by a non-pooled mongoc_client_t.</p>
<table style="border-style: solid;"> <tr style="border-bottom-style: solid;"> <td style="border-right-style: solid;">Constant</td> <td style="border-right-style: solid;">Key</td> <td>Description</td> </tr> <tr style="border-bottom-style: solid;"> <td style="border-right-style: solid;">MONGOC_URI_MAXPOOLSIZE</td> <td style="border-right-style: solid;">maxpoolsize</td> <td>The maximum number of clients created by a mongoc_client_pool_t total (both in the pool and checked out). The default value is 100. Once it is reached, mongoc_client_pool_pop() blocks until another thread pushes a client.</td> </tr> <tr> <td style="border-right-style: solid;">MONGOC_URI_WAITQUEUETIMEOUTMS</td> <td style="border-right-style: solid;">waitqueuetimeoutms</td> <td>The maximum time to wait for a client to become available from the pool.</td> </tr>
</table> <h3>Write Concern Options</h3>
<table style="border-style: solid;"> <tr style="border-bottom-style: solid;"> <td style="border-right-style: solid;">Constant</td> <td style="border-right-style: solid;">Key</td> <td>Description</td> </tr> <tr style="border-bottom-style: solid;"> <td style="border-right-style: solid;">MONGOC_URI_W</td> <td style="border-right-style: solid;">w</td> <td>Determines the write concern (guarantee). Valid values: 0.0 • 2 0 = The driver will not acknowledge write operations but will pass or handle any network and socket errors that it receives to the client. If you disable write concern but enable the getLastError command’s w option, w overrides the w option. • 2 1 = Provides basic acknowledgement of write operations. By specifying 1, you require that a standalone mongod instance, or the primary for replica sets, acknowledge all write operations. For drivers released after the default write concern change, this is the default write concern setting. • 2 majority = For replica sets, if you specify the special majority value to w option, write operations will only return successfully after a majority of the configured replica set members have acknowledged the write operation. • 2 n = For replica sets, if you specify a number n greater than 1, operations with this write concern return only after n members of the set have acknowledged the write. If you set n to a number that is greater than the number of available set members or members that hold data, MongoDB will wait, potentially indefinitely, for these members to become available. • 2 tags = For replica sets, you can specify a tag set to require that all members of the set that have these tags configured return confirmation of the write operation. 168u</td> </tr> <tr style="border-bottom-style: solid;"> <td style="border-right-style: solid;">MONGOC_URI_WTIMEOUTMS</td> <td style="border-right-style: solid;">wtimeoutms</td> <td>The time in milliseconds to wait for replication to succeed, as specified in the w option, before timing out. When wtimeoutMS is 0, write operations will never time out.</td> </tr> <tr> <td style="border-right-style: solid;">MONGOC_URI_JOURNAL</td> <td style="border-right-style: solid;">journal</td> <td>Controls whether write operations will wait until the mongod acknowledges the write operations and commits the data to the on disk journal. 0.0 • 2 true = Enables journal commit acknowledgement write concern. Equivalent to specifying the getLastError command with the j option enabled. • 2 false = Does not require that mongod commit write operations to the journal before acknowledging the write operation. This is the default option for the journal parameter. 168u</td> </tr>
</table> <h3>Read Concern Options</h3>
<table style="border-style: solid;"> <tr style="border-bottom-style: solid;"> <td style="border-right-style: solid;">Constant</td> <td style="border-right-style: solid;">Key</td> <td>Description</td> </tr> <tr> <td style="border-right-style: solid;">MONGOC_URI_READCONCERNLEVEL</td> <td style="border-right-style: solid;">readconcernlevel</td> <td>The level of isolation for read operations. If the level is left unspecified, the server default will be used. See readConcern in the MongoDB Manual &lt;https://www.mongodb.com/docs/master/reference/readConcern/&gt; for details.</td> </tr>
</table> <h3>Read Preference Options</h3>
<p>When connected to a replica set, the driver chooses which member to query using the read preference:</p> <dl> 
<dt>1.</dt> 
<dd>Choose members whose type matches &quot;readPreference&quot;.</dd> 
<dt>2.</dt> 
<dd>From these, if there are any tags sets configured, choose members matching the first tag set. If there are none, fall back to the next tag set and so on, until some members are chosen or the tag sets are exhausted.</dd> 
<dt>3.</dt> 
<dd>From the chosen servers, distribute queries randomly among the server with the fastest round-trip times. These include the server with the fastest time and any whose round-trip time is no more than &quot;localThresholdMS&quot; slower.</dd>
</dl><table style="border-style: solid;"> <tr style="border-bottom-style: solid;"> <td style="border-right-style: solid;">Constant</td> <td style="border-right-style: solid;">Key</td> <td>Description</td> </tr> <tr style="border-bottom-style: solid;"> <td style="border-right-style: solid;">MONGOC_URI_READPREFERENCE</td> <td style="border-right-style: solid;">readpreference</td> <td>Specifies the replica set read preference for this connection. This setting overrides any secondaryOk value. The read preference values are the following: 0.0 • 2 primary (default) • 2 primaryPreferred • 2 secondary • 2 secondaryPreferred • 2 nearest 168u</td> </tr> <tr style="border-bottom-style: solid;"> <td style="border-right-style: solid;">MONGOC_URI_READPREFERENCETAGS</td> <td style="border-right-style: solid;">readpreferencetags</td> <td>A representation of a tag set. See also Tag Sets.</td> </tr> <tr style="border-bottom-style: solid;"> <td style="border-right-style: solid;">MONGOC_URI_LOCALTHRESHOLDMS</td> <td style="border-right-style: solid;">localthresholdms</td> <td>How far to distribute queries, beyond the server with the fastest round-trip time. By default, only servers within 15ms of the fastest round-trip time receive queries.</td> </tr> <tr> <td style="border-right-style: solid;">MONGOC_URI_MAXSTALENESSSECONDS</td> <td style="border-right-style: solid;">maxstalenessseconds</td> <td>The maximum replication lag, in wall clock time, that a secondary can suffer and still be eligible. The smallest allowed value for maxStalenessSeconds is 90 seconds.</td> </tr>
</table>
<p><b>Note:</b></p> <p>When connecting to more than one mongos, libmongoc's localThresholdMS applies only to the selection of mongos servers. The threshold for selecting among replica set members in shards is controlled by the mongos's localThreshold command line option &lt;https://www.mongodb.com/docs/manual/reference/program/mongos/#cmdoption-localthreshold&gt;.</p><h3>Legacy Options</h3>
<p>For historical reasons, the following options are available. They should however not be used.</p>
<table style="border-style: solid;"> <tr style="border-bottom-style: solid;"> <td style="border-right-style: solid;">Constant</td> <td style="border-right-style: solid;">Key</td> <td>Description</td> </tr> <tr> <td style="border-right-style: solid;">MONGOC_URI_SAFE</td> <td style="border-right-style: solid;">safe</td> <td>{true|false} Same as w={1|0}</td> </tr>
</table> <h3>Version Checks</h3>
<p>Conditional compilation based on mongoc version</p> <h3>Description</h3>
<p>The following preprocessor macros can be used to perform various checks based on the version of the library you are compiling against. This may be useful if you only want to enable a feature on a certain version of the library.</p> 
<pre>#include &lt;mongoc/mongoc.h&gt;
#define MONGOC_MAJOR_VERSION (x)
#define MONGOC_MINOR_VERSION (y)
#define MONGOC_MICRO_VERSION (z)
#define MONGOC_VERSION_S     &quot;x.y.z&quot;
#define MONGOC_VERSION_HEX   ((1 &lt;&lt; 24) | (0 &lt;&lt; 16) | (0 &lt;&lt; 8) | 0)
#define MONGOC_CHECK_VERSION(major, minor, micro)
</pre>
<p>Only compile a block on MongoDB C Driver 1.1.0 and newer.</p> 
<pre>#if MONGOC_CHECK_VERSION(1, 1, 0)
static void
do_something (void)
{
}
#endif
</pre>
<h3>mongoc_write_concern_t</h3>
<p>Write Concern abstraction</p> <h3>Synopsis</h3>
<p><b>mongoc_write_concern_t</b> tells the driver what level of acknowledgement to await from the server. The default, MONGOC_WRITE_CONCERN_W_DEFAULT, is right for the great majority of applications.</p>
<p>You can specify a write concern on connection objects, database objects, collection objects, or per-operation. Data-modifying operations typically use the write concern of the object they operate on, and check the server response for a write concern error or write concern timeout. For example, mongoc_collection_drop_index() uses the collection's write concern, and a write concern error or timeout in the response is considered a failure.</p>
<p>Exceptions to this principle are the generic command functions:</p> <ul> <li>mongoc_client_command_simple()</li> <li>mongoc_database_command_simple()</li> <li>mongoc_collection_command_simple()</li>
</ul><p>These generic command functions do not automatically apply a write concern, and they do not check the server response for a write concern error or write concern timeout.</p>
<p>See Write Concern &lt;https://www.mongodb.com/docs/manual/core/write-concern/&gt; on the MongoDB website for more information.</p> <h3>Write Concern Levels</h3>
<p>Set the write concern level with mongoc_write_concern_set_w().</p>
<table style="border-style: solid;"> <tr style="border-bottom-style: solid;"> <td style="border-right-style: solid;">MONGOC_WRITE_CONCERN_W_DEFAULT (1)</td> <td>By default, writes block awaiting acknowledgement from MongoDB. Acknowledged write concern allows clients to catch network, duplicate key, and other errors.</td> </tr> <tr style="border-bottom-style: solid;"> <td style="border-right-style: solid;">MONGOC_WRITE_CONCERN_W_UNACKNOWLEDGED (0)</td> <td>With this write concern, MongoDB does not acknowledge the receipt of write operation. Unacknowledged is similar to errors ignored; however, mongoc attempts to receive and handle network errors when possible.</td> </tr> <tr style="border-bottom-style: solid;"> <td style="border-right-style: solid;">MONGOC_WRITE_CONCERN_W_MAJORITY (majority)</td> <td>Block until a write has been propagated to a majority of the nodes in the replica set.</td> </tr> <tr> <td style="border-right-style: solid;">n</td> <td>Block until a write has been propagated to at least <b>n</b> nodes in the replica set.</td> </tr>
</table> <h3>Application Performance Monitoring (APM)</h3>
<p>The MongoDB C Driver allows you to monitor all the MongoDB operations the driver executes. This event-notification system conforms to two MongoDB driver specs:</p> <ul> <li>Command Logging and Monitoring &lt;https://github.com/mongodb/specifications/blob/master/source/command-logging-and-monitoring/command-logging-and-monitoring.md&gt;: events related to all application operations.</li> <li>SDAM Monitoring &lt;https://github.com/mongodb/specifications/blob/master/source/server-discovery-and-monitoring/server-discovery-and-monitoring.md&gt;: events related to the driver's Server Discovery And Monitoring logic.</li>
</ul><p>To receive notifications, create a <b>mongoc_apm_callbacks_t</b> with mongoc_apm_callbacks_new(), set callbacks on it, then pass it to mongoc_client_set_apm_callbacks() or mongoc_client_pool_set_apm_callbacks().</p> <h3>Command-Monitoring Example</h3>
<p>example-command-monitoring.c</p> 
<pre>/* gcc example-command-monitoring.c -o example-command-monitoring \
 *     $(pkg-config --cflags --libs libmongoc-1.0) */
/* ./example-command-monitoring [CONNECTION_STRING] */
#include &lt;mongoc/mongoc.h&gt;
#include &lt;stdio.h&gt;
typedef struct {
   int started;
   int succeeded;
   int failed;
} stats_t;
void
command_started(const mongoc_apm_command_started_t *event)
{
   char *s;
   s = bson_as_relaxed_extended_json(mongoc_apm_command_started_get_command(event), NULL);
   printf(&quot;Command %s started on %s:\n%s\n\n&quot;,
          mongoc_apm_command_started_get_command_name(event),
          mongoc_apm_command_started_get_host(event)-&gt;host,
          s);
   ((stats_t *)mongoc_apm_command_started_get_context(event))-&gt;started++;
   bson_free(s);
}
void
command_succeeded(const mongoc_apm_command_succeeded_t *event)
{
   char *s;
   s = bson_as_relaxed_extended_json(mongoc_apm_command_succeeded_get_reply(event), NULL);
   printf(&quot;Command %s succeeded:\n%s\n\n&quot;, mongoc_apm_command_succeeded_get_command_name(event), s);
   ((stats_t *)mongoc_apm_command_succeeded_get_context(event))-&gt;succeeded++;
   bson_free(s);
}
void
command_failed(const mongoc_apm_command_failed_t *event)
{
   bson_error_t error;
   mongoc_apm_command_failed_get_error(event, &amp;error);
   printf(&quot;Command %s failed:\n\&quot;%s\&quot;\n\n&quot;, mongoc_apm_command_failed_get_command_name(event), error.message);
   ((stats_t *)mongoc_apm_command_failed_get_context(event))-&gt;failed++;
}
int
main(int argc, char *argv[])
{
   mongoc_client_t *client;
   mongoc_apm_callbacks_t *callbacks;
   stats_t stats = {0};
   mongoc_collection_t *collection;
   bson_error_t error;
   const char *uri_string = &quot;mongodb://127.0.0.1/?appname=cmd-monitoring-example&quot;;
   mongoc_uri_t *uri;
   const char *collection_name = &quot;test&quot;;
   bson_t *docs[2];
   mongoc_init();
   if (argc &gt; 1) {
      uri_string = argv[1];
   }
   uri = mongoc_uri_new_with_error(uri_string, &amp;error);
   if (!uri) {
      fprintf(stderr,
              &quot;failed to parse URI:\n&quot;
              &quot;error message: %s\n&quot;,
              error.message);
      return EXIT_FAILURE;
   }
   client = mongoc_client_new_from_uri(uri);
   if (!client) {
      return EXIT_FAILURE;
   }
   mongoc_client_set_error_api(client, 2);
   callbacks = mongoc_apm_callbacks_new();
   mongoc_apm_set_command_started_cb(callbacks, command_started);
   mongoc_apm_set_command_succeeded_cb(callbacks, command_succeeded);
   mongoc_apm_set_command_failed_cb(callbacks, command_failed);
   mongoc_client_set_apm_callbacks(client, callbacks, (void *)&amp;stats /* context pointer */);
   collection = mongoc_client_get_collection(client, &quot;test&quot;, collection_name);
   mongoc_collection_drop(collection, NULL);
   docs[0] = BCON_NEW(&quot;_id&quot;, BCON_INT32(0));
   docs[1] = BCON_NEW(&quot;_id&quot;, BCON_INT32(1));
   mongoc_collection_insert_many(collection, (const bson_t **)docs, 2, NULL, NULL, NULL);
   /* duplicate key error on the second insert */
   mongoc_collection_insert_one(collection, docs[0], NULL, NULL, NULL);
   mongoc_collection_destroy(collection);
   mongoc_apm_callbacks_destroy(callbacks);
   mongoc_uri_destroy(uri);
   mongoc_client_destroy(client);
   printf(&quot;started: %d\nsucceeded: %d\nfailed: %d\n&quot;, stats.started, stats.succeeded, stats.failed);
   bson_destroy(docs[0]);
   bson_destroy(docs[1]);
   mongoc_cleanup();
   return EXIT_SUCCESS;
}
</pre>
<p>This example program prints:</p> 
<pre>Command drop started on 127.0.0.1:
{ &quot;drop&quot; : &quot;test&quot; }
Command drop succeeded:
{ &quot;ns&quot; : &quot;test.test&quot;, &quot;nIndexesWas&quot; : 1, &quot;ok&quot; : 1.0 }
Command insert started on 127.0.0.1:
{
  &quot;insert&quot; : &quot;test&quot;,
  &quot;ordered&quot; : true,
  &quot;documents&quot; : [
    { &quot;_id&quot; : 0 }, { &quot;_id&quot; : 1 }
  ]
}
Command insert succeeded:
{ &quot;n&quot; : 2, &quot;ok&quot; : 1.0 }
Command insert started on 127.0.0.1:
{
  &quot;insert&quot; : &quot;test&quot;,
  &quot;ordered&quot; : true,
  &quot;documents&quot; : [
    { &quot;_id&quot; : 0 }
  ]
}
Command insert succeeded:
{
  &quot;n&quot; : 0,
  &quot;writeErrors&quot; : [
    { &quot;index&quot; : 0, &quot;code&quot; : 11000, &quot;errmsg&quot; : &quot;duplicate key&quot; }
  ],
  &quot;ok&quot; : 1.0
}
started: 3
succeeded: 3
failed: 0
</pre>
<p>The output has been edited and formatted for clarity. Depending on your server configuration, messages may include metadata like database name, logical session ids, or cluster times that are not shown here.</p>
<p>The final &quot;insert&quot; command is considered successful, despite the writeError, because the server replied to the overall command with <b>&quot;ok&quot;: 1</b>.</p> <h3>SDAM Monitoring Example</h3>
<p>example-sdam-monitoring.c</p> 
<pre>/* gcc example-sdam-monitoring.c -o example-sdam-monitoring \
 *     $(pkg-config --cflags --libs libmongoc-1.0) */
/* ./example-sdam-monitoring [CONNECTION_STRING] */
#include &lt;mongoc/mongoc.h&gt;
#include &lt;stdio.h&gt;
typedef struct {
   int server_changed_events;
   int server_opening_events;
   int server_closed_events;
   int topology_changed_events;
   int topology_opening_events;
   int topology_closed_events;
   int heartbeat_started_events;
   int heartbeat_succeeded_events;
   int heartbeat_failed_events;
} stats_t;
static void
server_changed(const mongoc_apm_server_changed_t *event)
{
   stats_t *context;
   const mongoc_server_description_t *prev_sd, *new_sd;
   context = (stats_t *)mongoc_apm_server_changed_get_context(event);
   context-&gt;server_changed_events++;
   prev_sd = mongoc_apm_server_changed_get_previous_description(event);
   new_sd = mongoc_apm_server_changed_get_new_description(event);
   printf(&quot;server changed: %s %s -&gt; %s\n&quot;,
          mongoc_apm_server_changed_get_host(event)-&gt;host_and_port,
          mongoc_server_description_type(prev_sd),
          mongoc_server_description_type(new_sd));
}
static void
server_opening(const mongoc_apm_server_opening_t *event)
{
   stats_t *context;
   context = (stats_t *)mongoc_apm_server_opening_get_context(event);
   context-&gt;server_opening_events++;
   printf(&quot;server opening: %s\n&quot;, mongoc_apm_server_opening_get_host(event)-&gt;host_and_port);
}
static void
server_closed(const mongoc_apm_server_closed_t *event)
{
   stats_t *context;
   context = (stats_t *)mongoc_apm_server_closed_get_context(event);
   context-&gt;server_closed_events++;
   printf(&quot;server closed: %s\n&quot;, mongoc_apm_server_closed_get_host(event)-&gt;host_and_port);
}
static void
topology_changed(const mongoc_apm_topology_changed_t *event)
{
   stats_t *context;
   const mongoc_topology_description_t *prev_td;
   const mongoc_topology_description_t *new_td;
   mongoc_server_description_t **prev_sds;
   size_t n_prev_sds;
   mongoc_server_description_t **new_sds;
   size_t n_new_sds;
   size_t i;
   mongoc_read_prefs_t *prefs;
   context = (stats_t *)mongoc_apm_topology_changed_get_context(event);
   context-&gt;topology_changed_events++;
   prev_td = mongoc_apm_topology_changed_get_previous_description(event);
   prev_sds = mongoc_topology_description_get_servers(prev_td, &amp;n_prev_sds);
   new_td = mongoc_apm_topology_changed_get_new_description(event);
   new_sds = mongoc_topology_description_get_servers(new_td, &amp;n_new_sds);
   printf(&quot;topology changed: %s -&gt; %s\n&quot;,
          mongoc_topology_description_type(prev_td),
          mongoc_topology_description_type(new_td));
   if (n_prev_sds) {
      printf(&quot;  previous servers:\n&quot;);
      for (i = 0; i &lt; n_prev_sds; i++) {
         printf(&quot;      %s %s\n&quot;,
                mongoc_server_description_type(prev_sds[i]),
                mongoc_server_description_host(prev_sds[i])-&gt;host_and_port);
      }
   }
   if (n_new_sds) {
      printf(&quot;  new servers:\n&quot;);
      for (i = 0; i &lt; n_new_sds; i++) {
         printf(&quot;      %s %s\n&quot;,
                mongoc_server_description_type(new_sds[i]),
                mongoc_server_description_host(new_sds[i])-&gt;host_and_port);
      }
   }
   prefs = mongoc_read_prefs_new(MONGOC_READ_SECONDARY);
   if (mongoc_topology_description_has_readable_server(new_td, prefs)) {
      printf(&quot;  secondary AVAILABLE\n&quot;);
   } else {
      printf(&quot;  secondary UNAVAILABLE\n&quot;);
   }
   if (mongoc_topology_description_has_writable_server(new_td)) {
      printf(&quot;  primary AVAILABLE\n&quot;);
   } else {
      printf(&quot;  primary UNAVAILABLE\n&quot;);
   }
   mongoc_read_prefs_destroy(prefs);
   mongoc_server_descriptions_destroy_all(prev_sds, n_prev_sds);
   mongoc_server_descriptions_destroy_all(new_sds, n_new_sds);
}
static void
topology_opening(const mongoc_apm_topology_opening_t *event)
{
   stats_t *context;
   context = (stats_t *)mongoc_apm_topology_opening_get_context(event);
   context-&gt;topology_opening_events++;
   printf(&quot;topology opening\n&quot;);
}
static void
topology_closed(const mongoc_apm_topology_closed_t *event)
{
   stats_t *context;
   context = (stats_t *)mongoc_apm_topology_closed_get_context(event);
   context-&gt;topology_closed_events++;
   printf(&quot;topology closed\n&quot;);
}
static void
server_heartbeat_started(const mongoc_apm_server_heartbeat_started_t *event)
{
   stats_t *context;
   context = (stats_t *)mongoc_apm_server_heartbeat_started_get_context(event);
   context-&gt;heartbeat_started_events++;
   printf(&quot;%s heartbeat started\n&quot;, mongoc_apm_server_heartbeat_started_get_host(event)-&gt;host_and_port);
}
static void
server_heartbeat_succeeded(const mongoc_apm_server_heartbeat_succeeded_t *event)
{
   stats_t *context;
   char *reply;
   context = (stats_t *)mongoc_apm_server_heartbeat_succeeded_get_context(event);
   context-&gt;heartbeat_succeeded_events++;
   reply = bson_as_canonical_extended_json(mongoc_apm_server_heartbeat_succeeded_get_reply(event), NULL);
   printf(&quot;%s heartbeat succeeded: %s\n&quot;, mongoc_apm_server_heartbeat_succeeded_get_host(event)-&gt;host_and_port, reply);
   bson_free(reply);
}
static void
server_heartbeat_failed(const mongoc_apm_server_heartbeat_failed_t *event)
{
   stats_t *context;
   bson_error_t error;
   context = (stats_t *)mongoc_apm_server_heartbeat_failed_get_context(event);
   context-&gt;heartbeat_failed_events++;
   mongoc_apm_server_heartbeat_failed_get_error(event, &amp;error);
   printf(
      &quot;%s heartbeat failed: %s\n&quot;, mongoc_apm_server_heartbeat_failed_get_host(event)-&gt;host_and_port, error.message);
}
int
main(int argc, char *argv[])
{
   mongoc_client_t *client;
   mongoc_apm_callbacks_t *cbs;
   stats_t stats = {0};
   const char *uri_string = &quot;mongodb://127.0.0.1/?appname=sdam-monitoring-example&quot;;
   mongoc_uri_t *uri;
   bson_t cmd = BSON_INITIALIZER;
   bson_t reply;
   bson_error_t error;
   mongoc_init();
   if (argc &gt; 1) {
      uri_string = argv[1];
   }
   uri = mongoc_uri_new_with_error(uri_string, &amp;error);
   if (!uri) {
      fprintf(stderr,
              &quot;failed to parse URI:\n&quot;
              &quot;error message: %s\n&quot;,
              error.message);
      return EXIT_FAILURE;
   }
   client = mongoc_client_new_from_uri(uri);
   if (!client) {
      return EXIT_FAILURE;
   }
   mongoc_client_set_error_api(client, 2);
   cbs = mongoc_apm_callbacks_new();
   mongoc_apm_set_server_changed_cb(cbs, server_changed);
   mongoc_apm_set_server_opening_cb(cbs, server_opening);
   mongoc_apm_set_server_closed_cb(cbs, server_closed);
   mongoc_apm_set_topology_changed_cb(cbs, topology_changed);
   mongoc_apm_set_topology_opening_cb(cbs, topology_opening);
   mongoc_apm_set_topology_closed_cb(cbs, topology_closed);
   mongoc_apm_set_server_heartbeat_started_cb(cbs, server_heartbeat_started);
   mongoc_apm_set_server_heartbeat_succeeded_cb(cbs, server_heartbeat_succeeded);
   mongoc_apm_set_server_heartbeat_failed_cb(cbs, server_heartbeat_failed);
   mongoc_client_set_apm_callbacks(client, cbs, (void *)&amp;stats /* context pointer */);
   /* the driver connects on demand to perform first operation */
   BSON_APPEND_INT32(&amp;cmd, &quot;buildinfo&quot;, 1);
   mongoc_client_command_simple(client, &quot;admin&quot;, &amp;cmd, NULL, &amp;reply, &amp;error);
   mongoc_uri_destroy(uri);
   mongoc_client_destroy(client);
   printf(&quot;Events:\n&quot;
          &quot;   server changed: %d\n&quot;
          &quot;   server opening: %d\n&quot;
          &quot;   server closed: %d\n&quot;
          &quot;   topology changed: %d\n&quot;
          &quot;   topology opening: %d\n&quot;
          &quot;   topology closed: %d\n&quot;
          &quot;   heartbeat started: %d\n&quot;
          &quot;   heartbeat succeeded: %d\n&quot;
          &quot;   heartbeat failed: %d\n&quot;,
          stats.server_changed_events,
          stats.server_opening_events,
          stats.server_closed_events,
          stats.topology_changed_events,
          stats.topology_opening_events,
          stats.topology_closed_events,
          stats.heartbeat_started_events,
          stats.heartbeat_succeeded_events,
          stats.heartbeat_failed_events);
   bson_destroy(&amp;cmd);
   bson_destroy(&amp;reply);
   mongoc_apm_callbacks_destroy(cbs);
   mongoc_cleanup();
   return EXIT_SUCCESS;
}
</pre>
<p>Start a 3-node replica set on localhost with set name &quot;rs&quot; and start the program:</p> 
<pre>./example-sdam-monitoring &quot;mongodb://localhost:27017,localhost:27018/?replicaSet=rs&quot;
</pre>
<p>This example program prints something like:</p> 
<pre>topology opening
topology changed: Unknown -&gt; ReplicaSetNoPrimary
  secondary UNAVAILABLE
  primary UNAVAILABLE
server opening: localhost:27017
server opening: localhost:27018
localhost:27017 heartbeat started
localhost:27018 heartbeat started
localhost:27017 heartbeat succeeded: { ... reply ... }
server changed: localhost:27017 Unknown -&gt; RSPrimary
server opening: localhost:27019
topology changed: ReplicaSetNoPrimary -&gt; ReplicaSetWithPrimary
  new servers:
      RSPrimary localhost:27017
  secondary UNAVAILABLE
  primary AVAILABLE
localhost:27019 heartbeat started
localhost:27018 heartbeat succeeded: { ... reply ... }
server changed: localhost:27018 Unknown -&gt; RSSecondary
topology changed: ReplicaSetWithPrimary -&gt; ReplicaSetWithPrimary
  previous servers:
      RSPrimary localhost:27017
  new servers:
      RSPrimary localhost:27017
      RSSecondary localhost:27018
  secondary AVAILABLE
  primary AVAILABLE
localhost:27019 heartbeat succeeded: { ... reply ... }
server changed: localhost:27019 Unknown -&gt; RSSecondary
topology changed: ReplicaSetWithPrimary -&gt; ReplicaSetWithPrimary
  previous servers:
      RSPrimary localhost:27017
      RSSecondary localhost:27018
  new servers:
      RSPrimary localhost:27017
      RSSecondary localhost:27018
      RSSecondary localhost:27019
  secondary AVAILABLE
  primary AVAILABLE
topology closed
Events:
   server changed: 3
   server opening: 3
   server closed: 0
   topology changed: 4
   topology opening: 1
   topology closed: 1
   heartbeat started: 3
   heartbeat succeeded: 3
   heartbeat failed: 0
</pre>
<p>The driver connects to the mongods on ports 27017 and 27018, which were specified in the URI, and determines which is primary. It also discovers the third member, &quot;localhost:27019&quot;, and adds it to the topology.</p> <h2>Author</h2>
<p>MongoDB, Inc</p> <h2>Copyright</h2>
<p>2009-present, MongoDB, Inc.</p>
