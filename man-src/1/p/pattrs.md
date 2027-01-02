---
title: "pattrs(1)"
name: "pattrs"
section: "1"
letter: "p"
url: "/docs/linux/man/1-pattrs/"
description: "pattrs – Display information about supported attributes"
---

<p>pattrs - Display information about supported attributes</p> <h2>SYNOPSIS</h2>
<pre><code>pattrs [options]</code></pre><h2>DESCRIPTION</h2>
<p><b>pattrs</b> provides information on the attributes supported by the client, server, and tool interfaces of the PMIx library being used.</p> <h2>OPTIONS</h2>
<p><b>pattrs</b> accepts the following options:</p> <ul> <li><b>-h</b> | <b>--help &lt;arg0&gt;</b>: Show help message. If the optional argument is not provided, then a generalized help message similar to the information provided here is returned. If an argument is provided, then a more detailed help message for that specific command line option is returned.</li> <li><b>-v</b> | <b>--verbose</b>: Enable debug output.</li> <li><b>-V</b> | <b>--version</b>: Print version and exit.</li> <li><b>--pmixmca &lt;arg0&gt; &lt;arg1&gt;</b>: Set MCA parameter value</li> <li><b>--do-not-connect</b>: Do not connect to a server</li> <li><b>--uri &lt;arg0&gt;</b>: Specify the URI of the server to which we are to connect, or the name of the file (specified as &lt;file:filename&gt;) that contains that info</li> <li><b>--namespace &lt;arg0&gt;</b>: Namespace of the daemon to which we should connect</li> <li><b>--pid &lt;arg0&gt;</b>: PID of the daemon to which we should connect (int =&gt; PID or file:&lt;file&gt; for file containing the PID</li> <li><b>--system-server-first</b>: First look for a system server and connect to it if found</li> <li><b>--system-server</b>: Connect to a system-level server</li> <li><b>--tmpdir &lt;arg0&gt;</b>: Set the root for the session directory tree</li> <li><b>--wait-to-connect &lt;arg0&gt;</b>: Delay specified number of seconds before trying to connect</li> <li><b>--num-connect-retries &lt;arg0&gt;</b>: Max number of times to try to connect</li> <li><b>--client &lt;arg0&gt;</b>: Comma-delimited list of client functions whose attributes are to be printed (function or “all”)</li> <li><b>--server &lt;arg0&gt;</b>: Comma-delimited list of server functions whose attributes are to be printed (function or “all”)</li> <li><b>--tool &lt;arg0&gt;</b>: Comma-delimited list of tool functions whose attributes are to be printed (function or “all”)</li> <li><b>--host &lt;arg0&gt;</b>: Comma-delimited list of host functions whose attributes are to be printed (function or “all”)</li> <li><b>--client-fns</b>: List the functions supported in this client library</li> <li><b>--server-fns</b>: List the functions supported in this server library</li> <li><b>--tool-fns</b>: List the functions supported in this tool library</li> <li><b>--host-fns</b>: List the functions supported by this host environment</li>
</ul><h2>EXIT STATUS</h2>
<p>Returns 0 for successful completion or a non-zero error code. The command outputs the requested information to stdout.</p> <h2>EXAMPLES</h2>
<p>Examples of using this command.</p>
<p><b>See also:</b></p> <p><a href="/docs/linux/man/5-openpmix/">openpmix</a>(5)</p><h2>Copyright</h2>
<p>2014-2026, OpenPMIx Community</p>
