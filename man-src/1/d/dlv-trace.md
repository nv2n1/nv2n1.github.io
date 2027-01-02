---
title: "dlv-trace(1)"
name: "dlv-trace"
section: "1"
letter: "d"
url: "/docs/linux/man/1-dlv-trace/"
description: "dlv-trace – Compile and begin tracing program."
---

<p>dlv-trace – Compile and begin tracing program.</p>

 <h2>SYNOPSIS</h2>
<pre><code>dlv trace [package] regexp [flags]</code></pre><h2>DESCRIPTION</h2>
<p>Trace program execution.</p>

<p>The trace sub command will set a tracepoint on every function matching the provided regular expression and output information when tracepoint is hit. This is useful if you do not want to begin an entire debug session, but merely want to know what functions your process is executing.</p>

<p>The output of the trace sub command is printed to stderr, so if you would like to only see the output of the trace operations you can redirect stdout.</p>

 <h2>OPTIONS</h2>
<p><b>--ebpf</b>[=false] 	Trace using eBPF (experimental).</p>

<p><b>-e</b>, <b>--exec</b>=&quot;&quot; 	Binary file to exec and trace.</p>

<p><b>--follow-calls</b>=0 	Trace all children of the function to the required depth. Trace also supports defer functions and cases where functions are dynamically returned and passed as parameters.</p>

<p><b>-h</b>, <b>--help</b>[=false] 	help for trace</p>

<p><b>--output</b>=&quot;&quot; 	Output path for the binary.</p>

<p><b>-p</b>, <b>--pid</b>=0 	Pid to attach to.</p>

<p><b>-s</b>, <b>--stack</b>=0 	Show stack trace with given depth. (Ignored with --ebpf)</p>

<p><b>-t</b>, <b>--test</b>[=false] 	Trace a test binary.</p>

<p><b>--timestamp</b>[=false] 	Show timestamp in the output</p>

<p><b>-v</b>, <b>--verbose</b>=0 	Parameter verbosity: 0=values, 1=types, 2=inline, 3=expanded, 4=full (default 0)</p>

 <h2>OPTIONS INHERITED FROM PARENT COMMANDS</h2>
<p><b>--accept-multiclient</b>[=false] 	Allows a headless server to accept multiple client connections via JSON-RPC or DAP.</p>

<p><b>--allow-non-terminal-interactive</b>[=false] 	Allows interactive sessions of Delve that don't have a terminal as stdin, stdout and stderr</p>

<p><b>--api-version</b>=2 	Selects JSON-RPC API version when headless. The only valid value is 2. Can be reset via RPCServer.SetApiVersion. See Documentation/api/json-rpc/README.md.</p>

<p><b>--backend</b>=&quot;default&quot; 	Backend selection (see 'dlv help backend').</p>

<p><b>--build-flags</b>=&quot;&quot; 	Build flags, to be passed to the compiler. For example: --build-flags=&quot;-tags=integration -mod=vendor -cover -v&quot;</p>

<p><b>--check-go-version</b>[=true] 	Exits if the version of Go in use is not compatible (too old or too new) with the version of Delve.</p>

<p><b>--disable-aslr</b>[=false] 	Disables address space randomization</p>

<p><b>--headless</b>[=false] 	Run debug server only, in headless mode. Server will accept both JSON-RPC or DAP client connections.</p>

<p><b>--init</b>=&quot;&quot; 	Init file, executed by the terminal client.</p>

<p><b>-l</b>, <b>--listen</b>=&quot;127.0.0.1:0&quot; 	Debugging server listen address. Prefix with 'unix:' to use a unix domain socket.</p>

<p><b>--log</b>[=false] 	Enable debugging server logging.</p>

<p><b>--log-dest</b>=&quot;&quot; 	Writes logs to the specified file or file descriptor (see 'dlv help log').</p>

<p><b>--log-output</b>=&quot;&quot; 	Comma separated list of components that should produce debug output (see 'dlv help log')</p>

<p><b>--only-same-user</b>[=true] 	Only connections from the same user that started this instance of Delve are allowed to connect.</p>

<p><b>-r</b>, <b>--redirect</b>=[] 	Specifies redirect rules for target process (see 'dlv help redirect')</p>

<p><b>--wd</b>=&quot;&quot; 	Working directory for running the program.</p>

 <h2>SEE ALSO</h2>
<p><b>dlv(1)</b></p>
