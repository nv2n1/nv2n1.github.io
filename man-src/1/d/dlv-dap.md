---
title: "dlv-dap(1)"
name: "dlv-dap"
section: "1"
letter: "d"
url: "/docs/linux/man/1-dlv-dap/"
description: "dlv-dap – Starts a headless TCP server communicating via Debug Adaptor Protocol (DAP)."
---

<p>dlv-dap – Starts a headless TCP server communicating via Debug Adaptor Protocol (DAP).</p>

 <h2>SYNOPSIS</h2>
<pre><code>dlv dap [flags]</code></pre><h2>DESCRIPTION</h2>
<p>Starts a headless TCP server communicating via Debug Adaptor Protocol (DAP).</p>

<p>The server is always headless and requires a DAP client like VS Code to connect and request a binary to be launched or a process to be attached to. The following modes can be specified via the client's launch config: - launch + exec (executes precompiled binary, like 'dlv exec') - launch + debug (builds and launches, like 'dlv debug') - launch + test (builds and tests, like 'dlv test') - launch + replay (replays an rr trace, like 'dlv replay') - launch + core (replays a core dump file, like 'dlv core') - attach + local (attaches to a running process, like 'dlv attach')</p>

<p>Program and output binary paths will be interpreted relative to dlv's working directory.</p>

<p>This server does not accept multiple client connections (--accept-multiclient). Use 'dlv [command] --headless' instead and a DAP client with attach + remote config. While --continue is not supported, stopOnEntry launch/attach attribute can be used to control if execution is resumed at the start of the debug session.</p>

<p>The --client-addr flag is a special flag that makes the server initiate a debug session by dialing in to the host:port where a DAP client is waiting. This server process will exit when the debug session ends.</p>

 <h2>OPTIONS</h2>
<p><b>--client-addr</b>=&quot;&quot; 	Address where the DAP client is waiting for the DAP server to dial in. Prefix with 'unix:' to use a unix domain socket.</p>

<p><b>-h</b>, <b>--help</b>[=false] 	help for dap</p>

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
