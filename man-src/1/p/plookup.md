---
title: "plookup(1)"
name: "plookup"
section: "1"
letter: "p"
url: "/docs/linux/man/1-plookup/"
description: "plookup – lookup the value of keys posted using the PMIx_Publish API"
---

<p>plookup - lookup the value of keys posted using the <b>PMIx_Publish</b> API</p> <h2>SYNOPSIS</h2>
<pre><code>plookup [options] &lt;KEY1&gt;,&lt;KEY2&gt;,...</code></pre><h2>DESCRIPTION</h2>
<p><b>plookup</b> performs a <b>PMIx_Lookup</b> for each of the provided keys and returns the results</p> <h2>OPTIONS</h2>
<p><b>plookup</b> accepts the following options:</p> <ul> <li><b>-h</b> | <b>--help &lt;arg0&gt;</b>: Show help message. If the optional argument is not provided, then a generalized help message similar to the information provided here is returned. If an argument is provided, then a more detailed help message for that specific command line option is returned.</li> <li><b>-v</b> | <b>--verbose</b>: Enable debug output.</li> <li><b>-V</b> | <b>--version</b>: Print version and exit.</li> <li><b>--pmixmca &lt;arg0&gt; &lt;arg1&gt;</b>: Set MCA parameter value</li> <li><b>--pid &lt;arg0&gt;</b>: PID of the daemon to which we should connect (int =&gt; PID or file:&lt;file&gt; for file containing the PID</li> <li><b>--tmpdir &lt;arg0&gt;</b>: Set the root for the session directory tree</li> <li><b>--timeout &lt;arg0&gt;</b>: Max number of seconds to wait for data to become available</li> <li><b>--wait</b>: Wait for data to become available if not immediately present</li>
</ul><h2>EXIT STATUS</h2>
<p>Returns 0 upon success, or else a non-zero error code. Prints any returned values to stdout.</p> <h2>EXAMPLES</h2>
<p>Examples of using this command.</p>
<p><b>See also:</b></p> <p><a href="/docs/linux/man/5-openpmix/">openpmix</a>(5)</p><h2>Copyright</h2>
<p>2014-2026, OpenPMIx Community</p>
