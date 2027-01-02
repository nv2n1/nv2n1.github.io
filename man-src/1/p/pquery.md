---
title: "pquery(1)"
name: "pquery"
section: "1"
letter: "p"
url: "/docs/linux/man/1-pquery/"
description: "pquery – query information from the host environment"
---

<p>pquery - query information from the host environment</p> <h2>SYNOPSIS</h2>
<pre><code>pquery [options] &lt;KEY1&gt;,&lt;KEY2&gt;,...</code></pre><h2>DESCRIPTION</h2>
<p><b>pquery</b> requests the host environment for values associated with the provided keys</p> <h2>OPTIONS</h2>
<p><b>pquery</b> accepts the following options:</p> <ul> <li><b>-h</b> | <b>--help &lt;arg0&gt;</b>: Show help message. If the optional argument is not provided, then a generalized help message similar to the information provided here is returned. If an argument is provided, then a more detailed help message for that specific command line option is returned.</li> <li><b>-v</b> | <b>--verbose</b>: Enable debug output.</li> <li><b>-V</b> | <b>--version</b>: Print version and exit.</li> <li><b>--pmixmca &lt;arg0&gt; &lt;arg1&gt;</b>: Set MCA parameter value</li> <li><b>--uri &lt;arg0&gt;</b>: Specify the URI of the server to which we are to connect, or the name of the file (specified as &lt;file:filename&gt;) that contains that info</li> <li><b>--namespace &lt;arg0&gt;</b>: Namespace of the daemon to which we should connect</li> <li><b>--pid &lt;arg0&gt;</b>: PID of the daemon to which we should connect (int =&gt; PID or file:&lt;file&gt; for file containing the PID</li> <li><b>--system-server-first</b>: First look for a system server and connect to it if found</li> <li><b>--system-server</b>: Connect to a system-level server</li> <li><b>--tmpdir &lt;arg0&gt;</b>: Set the root for the session directory tree</li> <li><b>--wait-to-connect &lt;arg0&gt;</b>: Delay specified number of seconds before trying to connect</li> <li><b>--num-connect-retries &lt;arg0&gt;</b>: Max number of times to try to connect</li>
</ul><p>Keys passed to pquery may optionally include one or more qualifiers, with the individual qualifiers delimited by semi-colons. For example:</p> 
<pre>$ pquery &quot;PMIX_STORAGE_XFER_SIZE[PMIX_STORAGE_ID=lustre1,lustre2;PMIX_STORAGE_PATH=foo]&quot;&quot;
</pre>
<h2>EXIT STATUS</h2>
<p>Returns 0 for success, or a non-zero value otherwise. Values returned by the query are printed to stdout.</p> <h2>EXAMPLES</h2>
<p>Examples of using this command.</p>
<p><b>See also:</b></p> <p><a href="/docs/linux/man/5-openpmix/">openpmix</a>(5)</p><h2>Copyright</h2>
<p>2014-2026, OpenPMIx Community</p>
