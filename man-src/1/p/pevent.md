---
title: "pevent(1)"
name: "pevent"
section: "1"
letter: "p"
url: "/docs/linux/man/1-pevent/"
description: "pevent – inject specified event into the system"
---

<p>pevent - inject specified event into the system</p> <h2>SYNOPSIS</h2>
<pre><code>pevent [options] &lt;EVENT&gt;</code></pre><h2>DESCRIPTION</h2>
<p><b>pevent</b> requests that the specified event be passed to processes in the given range.</p> <h2>OPTIONS</h2>
<p><b>pevent</b> accepts the following options:</p> <ul> <li><b>-h</b> | <b>--help &lt;arg0&gt;</b>: Show help message. If the optional argument is not provided, then a generalized help message similar to the information provided here is returned. If an argument is provided, then a more detailed help message for that specific command line option is returned.</li> <li><b>-v</b> | <b>--verbose</b>: Enable debug output.</li> <li><b>-V</b> | <b>--version</b>: Print version and exit.</li> <li><b>--pmixmca &lt;arg0&gt; &lt;arg1&gt;</b>: Set MCA parameter value</li> <li><b>--pid &lt;arg0&gt;</b>: PID of the daemon to which we should connect (int =&gt; PID or file:&lt;file&gt; for file containing the PID</li> <li><b>--tmpdir &lt;arg0&gt;</b>: Set the root for the session directory tree</li> <li><b>--range &lt;arg0&gt;</b>: Range of event to be sent. If not provided, the request will default to the <b>PMIX_GLOBAL</b> range</li>
</ul><h2>EXIT STATUS</h2>
<p>Returns 0 if the event was successfully sent, a non-zero error code if otherwise.</p> <h2>EXAMPLES</h2>
<p>Examples of using this command.</p>
<p><b>See also:</b></p> <p><a href="/docs/linux/man/5-openpmix/">openpmix</a>(5)</p><h2>Copyright</h2>
<p>2014-2026, OpenPMIx Community</p>
