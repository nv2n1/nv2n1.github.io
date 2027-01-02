---
title: "dlv(1)"
name: "dlv"
section: "1"
letter: "d"
url: "/docs/linux/man/1-dlv/"
description: "dlv – Delve is a debugger for the Go programming language."
---

<p>dlv – Delve is a debugger for the Go programming language.</p>

 <h2>SYNOPSIS</h2>
<pre><code>dlv [flags]</code></pre><h2>DESCRIPTION</h2>
<p>Delve is a source level debugger for Go programs.</p>

<p>Delve enables you to interact with your program by controlling the execution of the process, evaluating variables, and providing information of thread / goroutine state, CPU register state and more.</p>

<p>The goal of this tool is to provide a simple yet powerful interface for debugging Go programs.</p>

<p>Pass flags to the program you are debugging using <b>--</b>, for example:</p>

<p><b>dlv exec ./hello -- server --config conf/config.toml</b></p>

 <h2>OPTIONS</h2>
<p><b>--accept-multiclient</b>[=false] 	Allows a headless server to accept multiple client connections via JSON-RPC or DAP.</p>

<p><b>--allow-non-terminal-interactive</b>[=false] 	Allows interactive sessions of Delve that don't have a terminal as stdin, stdout and stderr</p>

<p><b>--api-version</b>=2 	Selects JSON-RPC API version when headless. The only valid value is 2. Can be reset via RPCServer.SetApiVersion. See Documentation/api/json-rpc/README.md.</p>

<p><b>--backend</b>=&quot;default&quot; 	Backend selection (see 'dlv help backend').</p>

<p><b>--build-flags</b>=&quot;&quot; 	Build flags, to be passed to the compiler. For example: --build-flags=&quot;-tags=integration -mod=vendor -cover -v&quot;</p>

<p><b>--check-go-version</b>[=true] 	Exits if the version of Go in use is not compatible (too old or too new) with the version of Delve.</p>

<p><b>--disable-aslr</b>[=false] 	Disables address space randomization</p>

<p><b>--headless</b>[=false] 	Run debug server only, in headless mode. Server will accept both JSON-RPC or DAP client connections.</p>

<p><b>-h</b>, <b>--help</b>[=false] 	help for dlv</p>

<p><b>--init</b>=&quot;&quot; 	Init file, executed by the terminal client.</p>

<p><b>-l</b>, <b>--listen</b>=&quot;127.0.0.1:0&quot; 	Debugging server listen address. Prefix with 'unix:' to use a unix domain socket.</p>

<p><b>--log</b>[=false] 	Enable debugging server logging.</p>

<p><b>--log-dest</b>=&quot;&quot; 	Writes logs to the specified file or file descriptor (see 'dlv help log').</p>

<p><b>--log-output</b>=&quot;&quot; 	Comma separated list of components that should produce debug output (see 'dlv help log')</p>

<p><b>--only-same-user</b>[=true] 	Only connections from the same user that started this instance of Delve are allowed to connect.</p>

<p><b>-r</b>, <b>--redirect</b>=[] 	Specifies redirect rules for target process (see 'dlv help redirect')</p>

<p><b>--wd</b>=&quot;&quot; 	Working directory for running the program.</p>

 <h2>SEE ALSO</h2>
<p><b>dlv-attach(1)</b>, <b>dlv-connect(1)</b>, <b>dlv-core(1)</b>, <b>dlv-dap(1)</b>, <b>dlv-debug(1)</b>, <b>dlv-exec(1)</b>, <b>dlv-replay(1)</b>, <b>dlv-test(1)</b>, <b>dlv-trace(1)</b>, <b>dlv-version(1)</b></p>
