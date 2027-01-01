---
title: "lttng_ust_vtracelog(3)"
name: "lttng_ust_vtracelog"
section: "3"
letter: "l"
url: "/docs/linux/man/3-lttng_ust_vtracelog/"
description: "lttng_ust_tracelog, lttng_ust_vtracelog – LTTng-UST printf(3)-like interface with a log level"
---

<p>lttng_ust_tracelog, lttng_ust_vtracelog – LTTng-UST <a href="/docs/linux/man/3-printf/">printf</a>(3)-like interface with a log level</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;lttng/tracelog.h&gt;
#define lttng_ust_tracelog(level, fmt, ...)
#define lttng_ust_vtracelog(level, fmt, ap)</code></pre><p>Link with:</p><p>•-llttng-ust</p><p>•If you define _LGPL_SOURCE before including &lt;lttng/tracelog.h&gt; (directly or indirectly): -llttng-ust-common</p><h2>DESCRIPTION</h2>
<p>The LTTng-UST <b>lttng_ust_tracelog()</b> and <b>lttng_ust_vtracelog()</b> API allows you to trace your application with the help of simple <b><a href="/docs/linux/man/3-printf/">printf</a></b>(3)-like and <b><a href="/docs/linux/man/3-vprintf/">vprintf</a></b>(3)-like macros, with an additional parameter for the desired log level.</p>
<p>The <i>fmt</i> argument is passed directly as the <i>fmt</i> parameter of <b><a href="/docs/linux/man/3-vasprintf/">vasprintf</a></b>(3), as well as:</p>
<p>For <b>lttng_ust_tracelog()</b></p>
<p>The optional parameters following <i>fmt</i>.</p>
<p>For <b>lttng_ust_vtracelog()</b></p>
<p>The <i>ap</i> parameter as the <i>ap</i> parameter of <b><a href="/docs/linux/man/3-vasprintf/">vasprintf</a></b>(3) (<b>va_list</b> type).</p>
<p>The purpose of <b>lttng_ust_tracelog()</b> and <b>lttng_ust_vtracelog()</b> is to ease the migration from logging to tracing.</p>
<p>The available values for the <i>level</i> parameter are:</p>
<p><b>LTTNG_UST_TRACEPOINT_LOGLEVEL_EMERG</b></p>
<p>System is unusable.</p>
<p><b>LTTNG_UST_TRACEPOINT_LOGLEVEL_ALERT</b></p>
<p>Action must be taken immediately.</p>
<p><b>LTTNG_UST_TRACEPOINT_LOGLEVEL_CRIT</b></p>
<p>Critical conditions.</p>
<p><b>LTTNG_UST_TRACEPOINT_LOGLEVEL_ERR</b></p>
<p>Error conditions.</p>
<p><b>LTTNG_UST_TRACEPOINT_LOGLEVEL_WARNING</b></p>
<p>Warning conditions.</p>
<p><b>LTTNG_UST_TRACEPOINT_LOGLEVEL_NOTICE</b></p>
<p>Normal, but significant, condition.</p>
<p><b>LTTNG_UST_TRACEPOINT_LOGLEVEL_INFO</b></p>
<p>Informational message.</p>
<p><b>LTTNG_UST_TRACEPOINT_LOGLEVEL_DEBUG_SYSTEM</b></p>
<p>Debug information with system-level scope (set of programs).</p>
<p><b>LTTNG_UST_TRACEPOINT_LOGLEVEL_DEBUG_PROGRAM</b></p>
<p>Debug information with program-level scope (set of processes).</p>
<p><b>LTTNG_UST_TRACEPOINT_LOGLEVEL_DEBUG_PROCESS</b></p>
<p>Debug information with process-level scope (set of modules).</p>
<p><b>LTTNG_UST_TRACEPOINT_LOGLEVEL_DEBUG_MODULE</b></p>
<p>Debug information with module (executable/library) scope (set of units).</p>
<p><b>LTTNG_UST_TRACEPOINT_LOGLEVEL_DEBUG_UNIT</b></p>
<p>Debug information with compilation unit scope (set of functions).</p>
<p><b>LTTNG_UST_TRACEPOINT_LOGLEVEL_DEBUG_FUNCTION</b></p>
<p>Debug information with function-level scope.</p>
<p><b>LTTNG_UST_TRACEPOINT_LOGLEVEL_DEBUG_LINE</b></p>
<p>Debug information with line-level scope (default log level).</p>
<p><b>LTTNG_UST_TRACEPOINT_LOGLEVEL_DEBUG</b></p>
<p>Debug-level message.</p>
<p>To use <b>lttng_ust_tracelog()</b> or <b>lttng_ust_vtracelog()</b>, include <b>&lt;lttng/tracelog.h&gt;</b> where you need it, and link your application with <b>liblttng-ust</b> and <b>liblttng-ust-common</b>. See the <i>EXAMPLE</i> section below for a complete usage example.</p>
<p>Once your application is instrumented with <b>lttng_ust_tracelog()</b> and/or <b>lttng_ust_vtracelog()</b> calls and ready to run, use <b><a href="/docs/linux/man/1-lttng-enable-event/">lttng-enable-event</a></b>(1) to enable the <b>lttng_ust_tracelog:*</b> event. You can isolate specific log levels with the <b>--loglevel</b> and <b>--loglevel-only</b> options of this command.</p>
<p>The <b>lttng_ust_tracelog()</b> and <b>lttng_ust_vtracelog()</b> events contain the following fields:</p>
<table border="1" style="border-style: solid;"> <tr> <td style="vertical-align: top;"><b>Field name</b></td> <td style="vertical-align: top;"><b>Description</b></td> </tr> <tr> <td style="vertical-align: top;"><b>line</b></td> <td style="vertical-align: top;">Line in source file where <b>lttng_ust_tracelog()</b> was called.</td> </tr> <tr> <td style="vertical-align: top;"><b>file</b></td> <td style="vertical-align: top;">Source file from which <b>lttng_ust_tracelog()</b> was called.</td> </tr> <tr> <td style="vertical-align: top;"><b>func</b></td> <td style="vertical-align: top;">Function name from which <b>lttng_ust_tracelog()</b> was called.</td> </tr> <tr> <td style="vertical-align: top;"><b>msg</b></td> <td style="vertical-align: top;">Formatted string output.</td> </tr>
</table>

<p>If you do not need to attach a specific log level to a <b>lttng_ust_tracelog()</b>/<b>lttng_ust_vtracelog()</b> call, use <b>lttng_ust_tracef</b>(3) instead.</p>
<p>See also the <i>LIMITATIONS</i> section below for important limitations to consider when using <b>lttng_ust_tracelog()</b> or <b>lttng_ust_vtracelog()</b>.</p> <h2>EXAMPLE</h2>
<p>Here’s a usage example of <b>lttng_ust_tracelog()</b>:</p>
 <pre>#include &lt;stdlib.h&gt;
#include &lt;lttng/tracelog.h&gt;
int main(int argc, char *argv[])
{
    int i;
    if (argc &lt; 2) {
        lttng_ust_tracelog(LTTNG_UST_TRACEPOINT_LOGLEVEL_CRIT,
                           &quot;Not enough arguments: %d&quot;, argc);
        return EXIT_FAILURE;
    }
    lttng_ust_tracelog(LTTNG_UST_TRACEPOINT_LOGLEVEL_INFO,
                       &quot;Starting app with %d arguments&quot;, argc);
    for (i = 0; i &lt; argc; i++) {
        lttng_ust_tracelog(LTTNG_UST_TRACEPOINT_LOGLEVEL_DEBUG,
                           &quot;Argument %d: %s&quot;, i, argv[i]);
    }
    lttng_ust_tracelog(LTTNG_UST_TRACEPOINT_LOGLEVEL_INFO,
                       &quot;Exiting app&quot;);
    return EXIT_SUCCESS;
}</pre> <p>This C source file, saved as <b>app.c</b>, can be compiled into a program like this:</p>
 <pre>$ cc -o app app.c -llttng-ust -llttng-ust-common</pre> <p>You can create an LTTng tracing session, enable all the <b>lttng_ust_tracelog()</b> events, and start the created tracing session like this:</p>
 <pre>$ lttng create my-session
$ lttng enable-event --userspace 'lttng_ust_tracelog:*'
$ lttng start</pre> <p>Or you can enable <b>lttng_ust_tracelog()</b> events matching a log level at least as severe as a given log level:</p>
 <pre>$ lttng enable-event --userspace 'lttng_ust_tracelog:*' \
                     --loglevel=INFO</pre> <p>Next, start the program to be traced:</p>
 <pre>$ ./app a few arguments passed to this application</pre> <p>Finally, stop the tracing session, and inspect the recorded events:</p>
 <pre>$ lttng stop
$ lttng view</pre> <h2>LIMITATIONS</h2>
<p>The <b>lttng_ust_tracelog()</b> and <b>lttng_ust_vtracelog()</b> utility macros were developed to make user space tracing super simple, albeit with notable disadvantages compared to custom, full-fledged tracepoint providers:</p>

<p>•All generated events have the same provider/event names.</p>

<p>•There’s no static type checking.</p>

<p>•The only event field with user data you actually get, named <b>msg</b>, is a string potentially containing the values you passed to the macro using your own format. This also means that you cannot use filtering using a custom expression at run time because there are no isolated fields.</p>

<p>•Since <b>lttng_ust_tracelog()</b> and <b>lttng_ust_vtracelog()</b> use C standard library’s <b><a href="/docs/linux/man/3-vasprintf/">vasprintf</a></b>(3) function in the background to format the strings at run time, their expected performance is lower than using custom tracepoint providers with typed fields, which do not require a conversion to a string.</p>

<p>•Generally, a string containing the textual representation of the user data fields is not as compact as binary fields in the resulting trace.</p>
<p>Thus, <b>lttng_ust_tracelog()</b>/<b>lttng_ust_vtracelog()</b> are useful for quick prototyping and debugging, but should not be considered for any permanent/serious application instrumentation.</p>
<p><b>lttng_ust_vtracelog()</b> does not have a <b>STAP_PROBEV()</b> call, because <b>STAP_PROBEV()</b> does not support <b>va_list</b>. If you need it, you should emit this call yourself.</p>
<p>See <b><a href="/docs/linux/man/3-lttng-ust/">lttng-ust</a></b>(3) to learn more about custom tracepoint providers.</p> <h2>BUGS</h2>
<p>If you encounter any issue or usability problem, please report it on the LTTng bug tracker &lt;https://bugs.lttng.org/projects/lttng-ust&gt;.</p> <h2>RESOURCES</h2>
<p>•LTTng project website &lt;http://lttng.org&gt;</p>

<p>•LTTng documentation &lt;http://lttng.org/docs&gt;</p>

<p>•Git repositories &lt;http://git.lttng.org&gt;</p>

<p>•GitHub organization &lt;http://github.com/lttng&gt;</p>

<p>•Continuous integration &lt;http://ci.lttng.org/&gt;</p>

<p>•Mailing list &lt;http://lists.lttng.org&gt; for support and development: <b>lttng-dev@lists.lttng.org</b></p>

<p>•IRC channel &lt;irc://irc.oftc.net/lttng&gt;: <b>#lttng</b> on <b>irc.oftc.net</b></p> <h2>COPYRIGHTS</h2>
<p>This macro is part of the LTTng-UST project.</p>
<p>This macro is distributed under the GNU Lesser General Public License, version 2.1 &lt;http://www.gnu.org/licenses/old-licenses/lgpl-2.1.en.html&gt;. See the <b>COPYING</b> &lt;https://github.com/lttng/lttng-ust/blob/v2.15/COPYING&gt; file for more details.</p> <h2>THANKS</h2>
<p>Thanks to Ericsson for funding this work, providing real-life use cases, and testing.</p>
<p>Special thanks to Michel Dagenais and the DORSAL laboratory &lt;http://www.dorsal.polymtl.ca/&gt; at École Polytechnique de Montréal for the LTTng journey.</p> <h2>AUTHORS</h2>
<p>LTTng-UST was originally written by Mathieu Desnoyers, with additional contributions from various other people. It is currently maintained by Mathieu Desnoyers &lt;mailto:mathieu.desnoyers@efficios.com&gt;.</p> <h2>SEE ALSO</h2>
<p><b>lttng_ust_tracef</b>(3), <b>lttng_ust_vtracef</b>(3), <b><a href="/docs/linux/man/3-lttng-ust/">lttng-ust</a></b>(3), <b><a href="/docs/linux/man/1-lttng/">lttng</a></b>(1), <b><a href="/docs/linux/man/3-printf/">printf</a></b>(3)</p>
