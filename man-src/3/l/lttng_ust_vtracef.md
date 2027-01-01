---
title: "lttng_ust_vtracef(3)"
name: "lttng_ust_vtracef"
section: "3"
letter: "l"
url: "/docs/linux/man/3-lttng_ust_vtracef/"
description: "lttng_ust_tracef, lttng_ust_vtracef – LTTng-UST printf(3)-like interface"
---

<p>lttng_ust_tracef, lttng_ust_vtracef – LTTng-UST <a href="/docs/linux/man/3-printf/">printf</a>(3)-like interface</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;lttng/tracef.h&gt;
#define lttng_ust_tracef(fmt, ...)
#define lttng_ust_vtracef(fmt, ap)</code></pre><p>Link with:</p><p>•-llttng-ust</p><p>•If you define _LGPL_SOURCE before including &lt;lttng/tracef.h&gt; (directly or indirectly): -llttng-ust-common</p><h2>DESCRIPTION</h2>
<p>The LTTng-UST <b>lttng_ust_tracef()</b> and <b>lttng_ust_vtracef()</b> API allows you to trace your application with the help of simple <b><a href="/docs/linux/man/3-printf/">printf</a></b>(3)-like and <b><a href="/docs/linux/man/3-vprintf/">vprintf</a></b>(3)-like macros.</p>
<p>The <i>fmt</i> argument is passed directly as the <i>fmt</i> parameter of <b><a href="/docs/linux/man/3-vasprintf/">vasprintf</a></b>(3), as well as:</p>
<p>For <b>lttng_ust_tracef()</b></p>
<p>The optional parameters following <i>fmt</i>.</p>
<p>For <b>lttng_ust_vtracef()</b></p>
<p>The <i>ap</i> parameter as the <i>ap</i> parameter of <b><a href="/docs/linux/man/3-vasprintf/">vasprintf</a></b>(3) (<b>va_list</b> type).</p>
<p>To use <b>lttng_ust_tracef()</b> or <b>lttng_ust_vtracef()</b>, include <b>&lt;lttng/tracef.h&gt;</b> where you need it, and link your application with <b>liblttng-ust</b> and <b>liblttng-ust-common</b>. See the <i>EXAMPLE</i> section below for a complete usage example.</p>
<p>Once your application is instrumented with <b>lttng_ust_tracef()</b> and/or <b>lttng_ust_vtracef()</b> calls and ready to run, use <b><a href="/docs/linux/man/1-lttng-enable-event/">lttng-enable-event</a></b>(1) to enable the <b>lttng_ust_tracef:*</b> event.</p>
<p>The <b>lttng_ust_tracef()</b> and <b>lttng_ust_vtracef()</b> events contain a single field, named <b>msg</b>, which is the formatted string output.</p>
<p>If you need to attach a specific log level to a <b>lttng_ust_tracef()</b>/<b>lttng_ust_vtracef()</b> call, use <b>lttng_ust_tracelog</b>(3) and <b>lttng_ust_vtracelog</b>(3) instead.</p>
<p>See also the <i>LIMITATIONS</i> section below for important limitations to consider when using <b>lttng_ust_tracef()</b> or <b>lttng_ust_vtracef()</b>.</p> <h2>EXAMPLE</h2>
<p>Here’s a usage example of <b>lttng_ust_tracef()</b>:</p>
 <pre>#include &lt;stdlib.h&gt;
#include &lt;lttng/tracef.h&gt;
int main(void)
{
    int i;
    for (i = 0; i &lt; 25; i++) {
        lttng_ust_tracef(&quot;my message: %s, this integer: %d&quot;,
                         &quot;a message&quot;, i);
    }
    return EXIT_SUCCESS;
}</pre> <p>This C source file, saved as <b>app.c</b>, can be compiled into a program like this:</p>
 <pre>$ cc -o app app.c -llttng-ust -llttng-ust-common</pre> <p>You can create an LTTng tracing session, enable the <b>lttng_ust_tracef()</b> events, and start the created tracing session like this:</p>
 <pre>$ lttng create my-session
$ lttng enable-event --userspace 'lttng_ust_tracef:*'
$ lttng start</pre> <p>Next, start the program to be traced:</p>
 <pre>$ ./app</pre> <p>Finally, stop the tracing session, and inspect the recorded events:</p>
 <pre>$ lttng stop
$ lttng view</pre> <h2>LIMITATIONS</h2>
<p>The <b>lttng_ust_tracef()</b> and <b>lttng_ust_vtracef()</b> utility macros were developed to make user space tracing super simple, albeit with notable disadvantages compared to custom, full-fledged tracepoint providers:</p>

<p>•All generated events have the same provider/event names.</p>

<p>•There’s no static type checking.</p>

<p>•The only event field with user data you actually get, named <b>msg</b>, is a string potentially containing the values you passed to the macro using your own format. This also means that you cannot use filtering using a custom expression at run time because there are no isolated fields.</p>

<p>•Since <b>lttng_ust_tracef()</b> and <b>lttng_ust_vtracef()</b> use C standard library’s <b><a href="/docs/linux/man/3-vasprintf/">vasprintf</a></b>(3) function in the background to format the strings at run time, their expected performance is lower than using custom tracepoint providers with typed fields, which do not require a conversion to a string.</p>

<p>•Generally, a string containing the textual representation of the user data fields is not as compact as binary fields in the resulting trace.</p>
<p>Thus, <b>lttng_ust_tracef()</b>/<b>lttng_ust_vtracef()</b> are useful for quick prototyping and debugging, but should not be considered for any permanent/serious application instrumentation.</p>
<p><b>lttng_ust_vtracef()</b> does not have a <b>STAP_PROBEV()</b> call, because <b>STAP_PROBEV()</b> does not support <b>va_list</b>. If you need it, you should emit this call yourself.</p>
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
<p><b>lttng_ust_tracelog</b>(3), <b>lttng_ust_vtracelog</b>(3), <b><a href="/docs/linux/man/3-lttng-ust/">lttng-ust</a></b>(3), <b><a href="/docs/linux/man/1-lttng/">lttng</a></b>(1), <b><a href="/docs/linux/man/3-printf/">printf</a></b>(3)</p>
