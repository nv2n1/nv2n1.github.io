---
title: "mongoc_structured_log_opts_t(3)"
name: "mongoc_structured_log_opts_t"
section: "3"
letter: "m"
url: "/docs/linux/man/3-mongoc_structured_log_opts_t/"
description: "mongoc_structured_log_opts_t is an opaque type that contains options for the structured logging subsystem: per-component log levels, a maximum logged document length, and a..."
---

<pre><code>typedef struct mongoc_structured_log_opts_t mongoc_structured_log_opts_t;</code></pre><p>mongoc_structured_log_opts_t is an opaque type that contains options for the structured logging subsystem: per-component log levels, a maximum logged document length, and a handler function.</p><p>Create a mongoc_structured_log_opts_t with mongoc_structured_log_opts_new(), set options and a callback on it, then pass it to mongoc_client_set_structured_log_opts() or mongoc_client_pool_set_structured_log_opts(). Must be destroyed by calling mongoc_structured_log_opts_destroy().</p><h2>FUNCTIONS</h2> <h3>mongoc_structured_log_opts_new()</h3> <h3>Synopsis</h3> 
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

<h2>Author</h2>
<p>MongoDB, Inc</p> <h2>Copyright</h2>
<p>2009-present, MongoDB, Inc.</p>
