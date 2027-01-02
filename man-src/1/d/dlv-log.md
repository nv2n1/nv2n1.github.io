---
title: "dlv-log(1)"
name: "dlv-log"
section: "1"
letter: "d"
url: "/docs/linux/man/1-dlv-log/"
description: "dlv-log – Help about logging flags."
---

<p>dlv-log – Help about logging flags.</p>

 <h2>SYNOPSIS</h2>
<pre><code>dlv log [flags]</code></pre><h2>DESCRIPTION</h2>
<p>Logging can be enabled by specifying the --log flag and using the --log-output flag to select which components should produce logs.</p>

<p>The argument of --log-output must be a comma separated list of component names selected from this list:</p>

<pre>debugger	Log debugger commands
gdbwire		Log connection to gdbserial backend
lldbout		Copy output from debugserver/lldb to standard output
debuglineerr	Log recoverable errors reading .debug_line
rpc		Log all RPC messages
dap		Log all DAP messages
fncall		Log function call protocol
minidump	Log minidump loading
stack           Log stacktracer
</pre>

<p>Additionally --log-dest can be used to specify where the logs should be written. If the argument is a number it will be interpreted as a file descriptor, otherwise as a file path. This option will also redirect the &quot;server listening at&quot; message in headless and dap modes.</p>

 <h2>OPTIONS</h2>
<p><b>-h</b>, <b>--help</b>[=false] 	help for log</p>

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
