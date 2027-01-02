---
title: "dlv-attach(1)"
name: "dlv-attach"
section: "1"
letter: "d"
url: "/docs/linux/man/1-dlv-attach/"
description: "dlv-attach – Attach to running process and begin debugging."
---

<p>dlv-attach – Attach to running process and begin debugging.</p>

 <h2>SYNOPSIS</h2>
<pre><code>dlv attach pid [executable] [flags]</code></pre><h2>DESCRIPTION</h2>
<p>Attach to an already running process and begin debugging it.</p>

<p>This command will cause Delve to take control of an already running process, and begin a new debug session. When exiting the debug session you will have the option to let the process continue or kill it.</p>

 <h2>OPTIONS</h2>
<p><b>--continue</b>[=false] 	Continue the debugged process on start.</p>

<p><b>-h</b>, <b>--help</b>[=false] 	help for attach</p>

<p><b>--waitfor</b>=&quot;&quot; 	Wait for a process with a name beginning with this prefix</p>

<p><b>--waitfor-duration</b>=0 	Total time to wait for a process</p>

<p><b>--waitfor-interval</b>=1 	Interval between checks of the process list, in millisecond</p>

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
