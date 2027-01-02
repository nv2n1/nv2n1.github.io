---
title: "rte_log_register_type_and_pick_level(3)"
name: "rte_log_register_type_and_pick_level"
section: "3"
letter: "r"
url: "/docs/linux/man/3-rte_log_register_type_and_pick_level/"
description: "rte_log.h"
---

<p>rte_log.h</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;assert.h&gt;
#include &lt;stdint.h&gt;
#include &lt;stdio.h&gt;
#include &lt;stdarg.h&gt;
#include &lt;stdbool.h&gt;
#include &lt;rte_common.h&gt;
#include &lt;rte_config.h&gt;</code></pre><h3>Macros</h3><pre><code>#define RTE_LOGTYPE_EAL 0
#define RTE_LOGTYPE_USER1 24
#define RTE_LOGTYPE_USER2 25
#define RTE_LOGTYPE_USER3 26
#define RTE_LOGTYPE_USER4 27
#define RTE_LOGTYPE_USER5 28
#define RTE_LOGTYPE_USER6 29
#define RTE_LOGTYPE_USER7 30
#define RTE_LOGTYPE_USER8 31
#define RTE_LOGTYPE_FIRST_EXT_ID 32
#define RTE_LOG_EMERG 1U
#define RTE_LOG_ALERT 2U
#define RTE_LOG_CRIT 3U
#define RTE_LOG_ERR 4U
#define RTE_LOG_WARNING 5U
#define RTE_LOG_NOTICE 6U
#define RTE_LOG_INFO 7U
#define RTE_LOG_DEBUG 8U
#define RTE_LOG_MAX RTE_LOG_DEBUG
#define RTE_LOG(l, t, ...)
#define RTE_LOG_DP(l, t, ...)
#define RTE_LOG_LINE(l, t, ...)
#define RTE_LOG_DP_LINE(l, t, ...)
#define RTE_LOG_LINE_PREFIX(l, t, prefix, args, ...)
#define RTE_LOG_DP_LINE_PREFIX(l, t, prefix, args, ...)
#define RTE_LOG_REGISTER(type, name, level)
#define RTE_LOG_REGISTER_DEFAULT(type, level)
#define RTE_LOG_REGISTER_SUFFIX(type, suffix, level)</code></pre><h3>Functions</h3><p>int rte_openlog_stream (FILE *f) FILE * rte_log_get_stream (void) void rte_log_set_global_level (uint32_t level) uint32_t rte_log_get_global_level (void) int rte_log_get_level (uint32_t logtype) bool rte_log_can_log (uint32_t logtype, uint32_t loglevel) int rte_log_set_level_pattern (const char *pattern, uint32_t level) int rte_log_set_level_regexp (const char *regex, uint32_t level) int rte_log_set_level (uint32_t logtype, uint32_t level) int rte_log_cur_msg_loglevel (void) int rte_log_cur_msg_logtype (void) int rte_log_register (const char *name) int rte_log_register_type_and_pick_level (const char *name, uint32_t level_def) void rte_log_list_types (FILE *out, const char *prefix) void rte_log_dump (FILE *f) int rte_log (uint32_t level, uint32_t logtype, const char *format,...) __rte_cold __rte_format_printf(3 int int rte_vlog (uint32_t level, uint32_t logtype, const char *format, va_list ap) __rte_format_printf(3</p><h2>Detailed Description</h2>
<p>RTE Logs API</p>

<p>This file provides a log API to RTE applications.</p>
<p>Definition in file <b>rte_log.h</b>.</p> <h2>Macro Definition Documentation</h2> <h3>#define RTE_LOGTYPE_EAL 0</h3>
<p>Log related to eal.</p>
<p>Definition at line <b>30</b> of file <b>rte_log.h</b>.</p> <h3>#define RTE_LOGTYPE_USER1 24</h3>
<p>User-defined log type 1.</p>
<p>Definition at line <b>53</b> of file <b>rte_log.h</b>.</p> <h3>#define RTE_LOGTYPE_USER2 25</h3>
<p>User-defined log type 2.</p>
<p>Definition at line <b>54</b> of file <b>rte_log.h</b>.</p> <h3>#define RTE_LOGTYPE_USER3 26</h3>
<p>User-defined log type 3.</p>
<p>Definition at line <b>55</b> of file <b>rte_log.h</b>.</p> <h3>#define RTE_LOGTYPE_USER4 27</h3>
<p>User-defined log type 4.</p>
<p>Definition at line <b>56</b> of file <b>rte_log.h</b>.</p> <h3>#define RTE_LOGTYPE_USER5 28</h3>
<p>User-defined log type 5.</p>
<p>Definition at line <b>57</b> of file <b>rte_log.h</b>.</p> <h3>#define RTE_LOGTYPE_USER6 29</h3>
<p>User-defined log type 6.</p>
<p>Definition at line <b>58</b> of file <b>rte_log.h</b>.</p> <h3>#define RTE_LOGTYPE_USER7 30</h3>
<p>User-defined log type 7.</p>
<p>Definition at line <b>59</b> of file <b>rte_log.h</b>.</p> <h3>#define RTE_LOGTYPE_USER8 31</h3>
<p>User-defined log type 8.</p>
<p>Definition at line <b>60</b> of file <b>rte_log.h</b>.</p> <h3>#define RTE_LOGTYPE_FIRST_EXT_ID 32</h3>
<p>First identifier for extended logs</p>
<p>Definition at line <b>63</b> of file <b>rte_log.h</b>.</p> <h3>#define RTE_LOG_EMERG 1U</h3>
<p>System is unusable.</p>
<p>Definition at line <b>66</b> of file <b>rte_log.h</b>.</p> <h3>#define RTE_LOG_ALERT 2U</h3>
<p>Action must be taken immediately.</p>
<p>Definition at line <b>67</b> of file <b>rte_log.h</b>.</p> <h3>#define RTE_LOG_CRIT 3U</h3>
<p>Critical conditions.</p>
<p>Definition at line <b>68</b> of file <b>rte_log.h</b>.</p> <h3>#define RTE_LOG_ERR 4U</h3>
<p>Error conditions.</p>
<p>Definition at line <b>69</b> of file <b>rte_log.h</b>.</p> <h3>#define RTE_LOG_WARNING 5U</h3>
<p>Warning conditions.</p>
<p>Definition at line <b>70</b> of file <b>rte_log.h</b>.</p> <h3>#define RTE_LOG_NOTICE 6U</h3>
<p>Normal but significant condition.</p>
<p>Definition at line <b>71</b> of file <b>rte_log.h</b>.</p> <h3>#define RTE_LOG_INFO 7U</h3>
<p>Informational.</p>
<p>Definition at line <b>72</b> of file <b>rte_log.h</b>.</p> <h3>#define RTE_LOG_DEBUG 8U</h3>
<p>Debug-level messages.</p>
<p>Definition at line <b>73</b> of file <b>rte_log.h</b>.</p> <h3>#define RTE_LOG_MAX <b>RTE_LOG_DEBUG</b></h3>
<p>Most detailed log level.</p>
<p>Definition at line <b>74</b> of file <b>rte_log.h</b>.</p> <h3>#define RTE_LOG( l, t, ...)</h3>
<p><b>Value:</b></p>
<pre>     rte_log(RTE_LOG_ ## l,                 \
         RTE_LOGTYPE_ ## t, # t &quot;: &quot; __VA_ARGS__)</pre>

<p>Generates a log message.</p>

<p>The <b>RTE_LOG()</b> is a helper that prefixes the string with the log level and type, and call <b>rte_log()</b>.</p>

<p><b>Parameters</b></p>
<p><i>l</i> Log level. A value between EMERG (1) and DEBUG (8). The short name is expanded by the macro, so it cannot be an integer value.
<br/>
<i>t</i> The log type, for example, EAL. The short name is expanded by the macro, so it cannot be an integer value.
<br/>
<i>...</i> The fmt string, as in <a href="/docs/linux/man/3-printf/">printf</a>(3), followed by the variable arguments required by the format.</p>
<p><b>Returns</b></p> <ul> <li>0: Success.</li> <li>Negative on error.</li>
</ul> <p>Definition at line <b>332</b> of file <b>rte_log.h</b>.</p> <h3>#define RTE_LOG_DP( l, t, ...)</h3>
<p><b>Value:</b></p>
<pre>    (void)((RTE_LOG_ ## l &lt;= RTE_LOG_DP_LEVEL) ?        \
     rte_log(RTE_LOG_ ## l,                 \
         RTE_LOGTYPE_ ## t, # t &quot;: &quot; __VA_ARGS__) : \
     0)</pre>

<p>Generates a log message for data path.</p>

<p>Similar to <b>RTE_LOG()</b>, except that it is removed at compilation time if the RTE_LOG_DP_LEVEL configuration option is lower than the log level argument.</p>

<p><b>Parameters</b></p>
<p><i>l</i> Log level. A value between EMERG (1) and DEBUG (8). The short name is expanded by the macro, so it cannot be an integer value.
<br/>
<i>t</i> The log type, for example, EAL. The short name is expanded by the macro, so it cannot be an integer value.
<br/>
<i>...</i> The fmt string, as in <a href="/docs/linux/man/3-printf/">printf</a>(3), followed by the variable arguments required by the format.</p>
<p><b>Returns</b></p> <ul> <li>0: Success.</li> <li>Negative on error.</li>
</ul> <p>Definition at line <b>356</b> of file <b>rte_log.h</b>.</p> <h3>#define RTE_LOG_LINE( l, t, ...)</h3>
<p><b>Value:</b></p>
<pre>    do { \
    RTE_LOG_CHECK_NO_NEWLINE(RTE_FMT_HEAD(__VA_ARGS__ ,)); \
    RTE_LOG(l, t, RTE_FMT(RTE_FMT_HEAD(__VA_ARGS__ ,) &quot;\n&quot;, \
        RTE_FMT_TAIL(__VA_ARGS__ ,))); \
} while (0)</pre>

<p>Generates a log message with a single trailing newline.</p>

<p>The <b>RTE_LOG_LINE()</b> is a helper that expands logging of a message with <b>RTE_LOG()</b> appending a single newline to the formatted message.</p>

<p><b>Parameters</b></p>
<p><i>l</i> Log level. A value between EMERG (1) and DEBUG (8). The short name is expanded by the macro, so it cannot be an integer value.
<br/>
<i>t</i> The log type, for example, EAL. The short name is expanded by the macro, so it cannot be an integer value.
<br/>
<i>...</i> The fmt string, as in <a href="/docs/linux/man/3-printf/">printf</a>(3), followed by the variable arguments required by the format.</p>
<p>Definition at line <b>386</b> of file <b>rte_log.h</b>.</p> <h3>#define RTE_LOG_DP_LINE( l, t, ...)</h3>
<p><b>Value:</b></p>
<pre>    do { \
    RTE_LOG_CHECK_NO_NEWLINE(RTE_FMT_HEAD(__VA_ARGS__ ,)); \
    RTE_LOG_DP(l, t, RTE_FMT(RTE_FMT_HEAD(__VA_ARGS__ ,) &quot;\n&quot;, \
        RTE_FMT_TAIL(__VA_ARGS__ ,))); \
} while (0)</pre>

<p>Generates a log message for data path with a single trailing newline.</p>

<p>Similar to <b>RTE_LOG_LINE()</b>, except that it is removed at compilation time if the RTE_LOG_DP_LEVEL configuration option is lower than the log level argument.</p>

<p>The <b>RTE_LOG_LINE()</b> is a helper that expands logging of a message with <b>RTE_LOG_DP()</b> appending a single newline to the formatted message.</p>

<p><b>Parameters</b></p>
<p><i>l</i> Log level. A value between EMERG (1) and DEBUG (8). The short name is expanded by the macro, so it cannot be an integer value.
<br/>
<i>t</i> The log type, for example, EAL. The short name is expanded by the macro, so it cannot be an integer value.
<br/>
<i>...</i> The fmt string, as in <a href="/docs/linux/man/3-printf/">printf</a>(3), followed by the variable arguments required by the format.</p>
<p>Definition at line <b>413</b> of file <b>rte_log.h</b>.</p> <h3>#define RTE_LOG_LINE_PREFIX( l, t, prefix, args, ...)</h3>
<p><b>Value:</b></p>
<pre>    do { \
    RTE_LOG_CHECK_NO_NEWLINE(RTE_FMT_HEAD(prefix __VA_ARGS__ ,)); \
    RTE_LOG(l, t, RTE_FMT(prefix RTE_FMT_HEAD(__VA_ARGS__ ,) &quot;\n&quot;, \
        args RTE_LOG_COMMA RTE_FMT_TAIL(__VA_ARGS__ ,))); \
} while (0)</pre>

<p>Generates a log message with a supplied prefix and arguments with a single trailing newline.</p>

<p>The <b>RTE_LOG_LINE_PREFIX()</b> is a helper that expands logging of a message with <b>RTE_LOG()</b> prepending the supplied prefix and arguments appending a single newline to the formatted message.</p>

<p><b>Parameters</b></p>
<p><i>l</i> Log level. A value between EMERG (1) and DEBUG (8). The short name is expanded by the macro, so it cannot be an integer value.
<br/>
<i>t</i> The log type, for example, EAL. The short name is expanded by the macro, so it cannot be an integer value.
<br/>
<i>prefix</i> The prefix format string.
<br/>
<i>args</i> The arguments for the prefix format string. If args contains multiple arguments use RTE_LOG_COMMA to defer expansion.
<br/>
<i>...</i> The fmt string, as in <a href="/docs/linux/man/3-printf/">printf</a>(3), followed by the variable arguments required by the format.</p>
<p>Definition at line <b>444</b> of file <b>rte_log.h</b>.</p> <h3>#define RTE_LOG_DP_LINE_PREFIX( l, t, prefix, args, ...)</h3>
<p><b>Value:</b></p>
<pre>    do { \
    RTE_LOG_CHECK_NO_NEWLINE(RTE_FMT_HEAD(prefix __VA_ARGS__ ,)); \
    RTE_LOG_DP(l, t, RTE_FMT(prefix RTE_FMT_HEAD(__VA_ARGS__ ,) &quot;\n&quot;, \
        args RTE_LOG_COMMA RTE_FMT_TAIL(__VA_ARGS__ ,))); \
} while (0)</pre>

<p>Generates a log message for the data path with a supplied prefix and arguments with a single trailing newline.</p>

<p>The <b>RTE_LOG_DP_LINE_PREFIX()</b> is a helper that expands logging of a message with <b>RTE_LOG_DP()</b> prepending the supplied prefix and arguments appending a single newline to the formatted message.</p>

<p><b>Parameters</b></p>
<p><i>l</i> Log level. A value between EMERG (1) and DEBUG (8). The short name is expanded by the macro, so it cannot be an integer value.
<br/>
<i>t</i> The log type, for example, EAL. The short name is expanded by the macro, so it cannot be an integer value.
<br/>
<i>prefix</i> The prefix format string.
<br/>
<i>args</i> The arguments for the prefix format string. If args contains multiple arguments use RTE_LOG_COMMA to defer expansion.
<br/>
<i>...</i> The fmt string, as in <a href="/docs/linux/man/3-printf/">printf</a>(3), followed by the variable arguments required by the format.</p>
<p>Definition at line <b>473</b> of file <b>rte_log.h</b>.</p> <h3>#define RTE_LOG_REGISTER( type, name, level)</h3>
<p><b>Value:</b></p>
<pre>    RTE_LOG_REGISTER_IMPL(type, RTE_STR(name), level)</pre>

<p>Register a dynamic log type in constructor context with its name and level.</p>

<p>It is a wrapper macro for declaring the logtype, register the log and sets it's level in the constructor context.</p>

<p><b>Parameters</b></p>
<p><i>type</i> The log type identifier
<br/>
<i>name</i> Name for the log type to be registered
<br/>
<i>level</i> Log level. A value between EMERG (1) and DEBUG (8).</p>
<p>Definition at line <b>501</b> of file <b>rte_log.h</b>.</p> <h3>#define RTE_LOG_REGISTER_DEFAULT( type, level)</h3>
<p><b>Value:</b></p>
<pre>    RTE_LOG_REGISTER_IMPL(type, RTE_STR(RTE_LOG_DEFAULT_LOGTYPE), level)</pre>

<p>This is an equivalent to RTE_LOG_REGISTER, but relying on the build system to select the right format for the logtype.</p>
<p>Definition at line <b>508</b> of file <b>rte_log.h</b>.</p> <h3>#define RTE_LOG_REGISTER_SUFFIX( type, suffix, level)</h3>
<p><b>Value:</b></p>
<pre>    RTE_LOG_REGISTER_IMPL(type,                       \
         RTE_STR(RTE_LOG_DEFAULT_LOGTYPE) &quot;.&quot; RTE_STR(suffix), level)</pre>

<p>This is an equivalent to RTE_LOG_REGISTER, but relying on the build system to select the right prefix for the logtype.</p>
<p>Definition at line <b>515</b> of file <b>rte_log.h</b>.</p> <h2>Function Documentation</h2> <h3>int rte_openlog_stream (FILE * f)</h3>
<p>Change the stream that will be used by the logging system.</p>

<p>This can be done at any time. The f argument represents the stream to be used to send the logs. If f is NULL, the default output is used (stderr).</p>

<p><b>Parameters</b></p>
<p><i>f</i> Pointer to the stream.</p>
<p><b>Returns</b></p> <ul> <li>0 on success.</li> <li>Negative on error.</li>
</ul> <h3>FILE * rte_log_get_stream (void )</h3>
<p>Retrieve the stream used by the logging system (see <b>rte_openlog_stream()</b> to change it).</p>

<p><b>Returns</b></p>
<p>Pointer to the stream.</p> <h3>void rte_log_set_global_level (uint32_t level)</h3>
<p>Set the global log level.</p>

<p>After this call, logs with a level lower or equal than the level passed as argument will be displayed.</p>

<p><b>Parameters</b></p>
<p><i>level</i> Log level. A value between RTE_LOG_EMERG (1) and RTE_LOG_DEBUG (8).</p> <h3>uint32_t rte_log_get_global_level (void )</h3>
<p>Get the global log level.</p>

<p><b>Returns</b></p>
<p>The current global log level.</p> <h3>int rte_log_get_level (uint32_t logtype)</h3>
<p>Get the log level for a given type.</p>

<p><b>Parameters</b></p>
<p><i>logtype</i> The log type identifier.</p>
<p><b>Returns</b></p>
<p>0 on success, a negative value if logtype is invalid.</p> <h3>bool rte_log_can_log (uint32_t logtype, uint32_t loglevel)</h3>
<p>For a given logtype, check if a log with loglevel can be printed.</p>

<p><b>Parameters</b></p>
<p><i>logtype</i> The log type identifier
<br/>
<i>loglevel</i> Log level. A value between RTE_LOG_EMERG (1) and RTE_LOG_DEBUG (8).</p>
<p><b>Returns</b></p>
<p>Returns 'true' if log can be printed and 'false' if it can't.</p> <h3>int rte_log_set_level_pattern (const char * pattern, uint32_t level)</h3>
<p>Set the log level for a given type based on globbing pattern.</p>

<p><b>Parameters</b></p>
<p><i>pattern</i> The globbing pattern identifying the log type.
<br/>
<i>level</i> The level to be set.</p>
<p><b>Returns</b></p>
<p>0 on success, a negative value if level is invalid.</p> <h3>int rte_log_set_level_regexp (const char * regex, uint32_t level)</h3>
<p>Set the log level for a given type based on regular expression.</p>

<p><b>Parameters</b></p>
<p><i>regex</i> The regular expression identifying the log type.
<br/>
<i>level</i> The level to be set.</p>
<p><b>Returns</b></p>
<p>0 on success, a negative value if level is invalid.</p> <h3>int rte_log_set_level (uint32_t logtype, uint32_t level)</h3>
<p>Set the log level for a given type.</p>

<p><b>Parameters</b></p>
<p><i>logtype</i> The log type identifier.
<br/>
<i>level</i> The level to be set.</p>
<p><b>Returns</b></p>
<p>0 on success, a negative value if logtype or level is invalid.</p> <h3>int rte_log_cur_msg_loglevel (void )</h3>
<p>Get the current loglevel for the message being processed.</p>

<p>Before calling the user-defined stream for logging, the log subsystem sets a per-lcore variable containing the loglevel and the logtype of the message being processed. This information can be accessed by the user-defined log output function through this function.</p>

<p><b>Returns</b></p>
<p>The loglevel of the message being processed.</p> <h3>int rte_log_cur_msg_logtype (void )</h3>
<p>Get the current logtype for the message being processed.</p>

<p>Before calling the user-defined stream for logging, the log subsystem sets a per-lcore variable containing the loglevel and the logtype of the message being processed. This information can be accessed by the user-defined log output function through this function.</p>

<p><b>Returns</b></p>
<p>The logtype of the message being processed.</p> <h3>int rte_log_register (const char * name)</h3>
<p>Register a dynamic log type</p>

<p>If a log is already registered with the same type, the returned value is the same than the previous one.</p>

<p><b>Parameters</b></p>
<p><i>name</i> The string identifying the log type.</p>
<p><b>Returns</b></p> <ul> <li>&gt;0: success, the returned value is the log type identifier.</li> <li>(-ENOMEM): cannot allocate memory.</li>
</ul> <h3>int rte_log_register_type_and_pick_level (const char * name, uint32_t level_def)</h3>
<p>Register a dynamic log type and try to pick its level from EAL options</p>

<p><b>rte_log_register()</b> is called inside. If successful, the function tries to search for matching regexp in the list of EAL log level options and pick the level from the last matching entry. If nothing can be applied from the list, the level will be set to the user-defined default value.</p>

<p><b>Parameters</b></p>
<p><i>name</i> Name for the log type to be registered
<br/>
<i>level_def</i> Fallback level to be set if the global list has no matching options</p>
<p><b>Returns</b></p> <ul> <li>&gt;=0: the newly registered log type</li> <li>&lt;0: <b>rte_log_register()</b> error value</li>
</ul> <h3>void rte_log_list_types (FILE * out, const char * prefix)</h3>
<p>Dump name of each logtype, one per line.</p>

<p><b>Parameters</b></p>
<p><i>out</i> Stream where the list is sent.
<br/>
<i>prefix</i> String preceding each logtype in the output.</p> <h3>void rte_log_dump (FILE * f)</h3>
<p>Dump log information.</p>

<p>Dump the global level and the registered log types.</p>

<p><b>Parameters</b></p>
<p><i>f</i> The output stream where the dump should be sent.</p> <h3>int rte_log (uint32_t level, uint32_t logtype, const char * format, ...)</h3>
<p>Generates a log message.</p>

<p>The message will be sent in the stream defined by the previous call to <b>rte_openlog_stream()</b>.</p>

<p>The level argument determines if the log should be displayed or not, depending on the loglevel settings.</p>

<p>The preferred alternative is the <b>RTE_LOG()</b> because it adds the level and type in the logged string.</p>

<p><b>Parameters</b></p>
<p><i>level</i> Log level. A value between RTE_LOG_EMERG (1) and RTE_LOG_DEBUG (8).
<br/>
<i>logtype</i> The log type, for example, RTE_LOGTYPE_EAL.
<br/>
<i>format</i> The format string, as in <a href="/docs/linux/man/3-printf/">printf</a>(3), followed by the variable arguments required by the format.</p>
<p><b>Returns</b></p> <ul> <li>0: Success.</li> <li>Negative on error.</li>
</ul> <h3>int int rte_vlog (uint32_t level, uint32_t logtype, const char * format, va_list ap)</h3>
<p>Generates a log message.</p>

<p>The message will be sent in the stream defined by the previous call to <b>rte_openlog_stream()</b>.</p>

<p>The level argument determines if the log should be displayed or not, depending on the loglevel settings. A trailing newline may be added if needed.</p>

<p>The preferred alternative is the <b>RTE_LOG()</b> because it adds the level and type in the logged string.</p>

<p><b>Parameters</b></p>
<p><i>level</i> Log level. A value between RTE_LOG_EMERG (1) and RTE_LOG_DEBUG (8).
<br/>
<i>logtype</i> The log type, for example, RTE_LOGTYPE_EAL.
<br/>
<i>format</i> The format string, as in <a href="/docs/linux/man/3-printf/">printf</a>(3), followed by the variable arguments required by the format.
<br/>
<i>ap</i> The va_list of the variable arguments required by the format.</p>
<p><b>Returns</b></p> <ul> <li>0: Success.</li> <li>Negative on error.</li>
</ul> <h2>Author</h2>
<p>Generated automatically by Doxygen for DPDK from the source code.</p>
