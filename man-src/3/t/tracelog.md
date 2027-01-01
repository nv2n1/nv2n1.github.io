---
title: "tracelog(3)"
name: "tracelog"
section: "3"
letter: "t"
url: "/docs/linux/man/3-tracelog/"
description: "tracelog – LTTng-UST printf(3)-like interface with a log level"
---

<p>tracelog – LTTng-UST <a href="/docs/linux/man/3-printf/">printf</a>(3)-like interface with a log level</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;lttng/tracelog.h&gt;
#define tracelog(level, fmt, ...)</code></pre><p>Link with -llttng-ust -llttng-ust-common.</p><h2>DESCRIPTION</h2>
<p>The <b>tracelog()</b> macro is part of version 0 of the LTTng-UST API (see the “Compatibility with previous APIs” section of <b><a href="/docs/linux/man/3-lttng-ust/">lttng-ust</a></b>(3)).</p>
<p>Prefer using <b>lttng_ust_tracelog</b>(3) which is part of version 1 of the API and has the <b>lttng_ust_</b> namespace.</p> <h2>BUGS</h2>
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
<p><b>lttng_ust_tracelog</b>(3), <b>lttng_ust_vtracelog</b>(3)</p>
