---
title: "mongoc_unstructured_log(3)"
name: "mongoc_unstructured_log"
section: "3"
letter: "m"
url: "/docs/linux/man/3-mongoc_unstructured_log/"
description: "This is the original logging facility that supports freeform string messages originating from the driver itself or from application code. This has been retroactively termed \"unstructured logging\". See Structured Logging for the newer standardized logging facility."
---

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
<p>This abstraction can be used for logging in your application, or you can integrate the driver with an existing logging system.</p> <h2>MACROS</h2>
<p>To make logging a little less painful, various helper macros are provided. See the following example.</p> 
<pre>#undef MONGOC_LOG_DOMAIN
#define MONGOC_LOG_DOMAIN &quot;my-custom-domain&quot;
MONGOC_WARNING (&quot;An error occurred: %s&quot;, strerror (errno));
</pre>
<h2>CUSTOM LOG HANDLERS</h2>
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
<h2>DISABLE LOGGING</h2>
<p>To disable all logging, including warnings, critical messages and errors, provide an empty log handler:</p> 
<pre>mongoc_log_set_handler (NULL, NULL);
</pre>
<h2>TRACING</h2>
<p>If compiling your own copy of the MongoDB C driver, consider configuring with <b>-DENABLE_TRACING=ON</b> to enable function tracing and hex dumps of network packets to <b>STDERR</b> and <b>STDOUT</b> during development and debugging.</p>
<p>This is especially useful when debugging what may be going on internally in the driver.</p>
<p>Trace messages can be enabled and disabled by calling <b>mongoc_log_trace_enable()</b> and <b>mongoc_log_trace_disable()</b></p>
<p><b>Note:</b></p> <p>Compiling the driver with <b>-DENABLE_TRACING=ON</b> will affect its performance. Disabling tracing with <b>mongoc_log_trace_disable()</b> significantly reduces the overhead, but cannot remove it completely.</p><h2>Author</h2>
<p>MongoDB, Inc</p> <h2>Copyright</h2>
<p>2009-present, MongoDB, Inc.</p>
