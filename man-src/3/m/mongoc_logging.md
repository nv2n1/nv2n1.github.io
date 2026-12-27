---
title: "mongoc_logging(3)"
name: "mongoc_logging"
section: "3"
letter: "m"
url: "/docs/linux/man/3-mongoc_logging/"
description: "The MongoDB C driver has two different types of logging available:"
---

<p>The MongoDB C driver has two different types of logging available:</p> <ul> <li>The original <b>mongoc_log</b> facility supports freeform string messages that originate from the driver itself or from application code. This has been retroactively termed &quot;unstructured logging&quot;.</li> <li>A new <b>mongoc_structured_log</b> facility reports messages from the driver itself using a BSON format defined across driver implementations by the MongoDB Logging Specification &lt;https://specifications.readthedocs.io/en/latest/logging/logging/&gt;.</li>
</ul><p>These two systems are configured and used independently.</p> <h2>UNSTRUCTURED LOGGING</h2>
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
<p><b>Note:</b></p> <p>Compiling the driver with <b>-DENABLE_TRACING=ON</b> will affect its performance. Disabling tracing with <b>mongoc_log_trace_disable()</b> significantly reduces the overhead, but cannot remove it completely.</p><h2>STRUCTURED LOGGING</h2>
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
<p><b>See also:</b></p> <p>mongoc_structured_log_entry_get_component mongoc_structured_log_entry_get_level mongoc_structured_log_entry_message_as_bson</p><h2>Author</h2>
<p>MongoDB, Inc</p> <h2>Copyright</h2>
<p>2009-present, MongoDB, Inc.</p>
