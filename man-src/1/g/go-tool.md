---

title: "go-tool(1)"
name: "go-tool"
section: "1"
letter: "g"
url: "/docs/linux/man/1-go-tool/"
description: "go-tool – run specified go tool"
---

<p>go-tool – run specified go tool</p> <h2>SYNOPSIS</h2>
<pre><code>go tool [-n] command [args...]</code></pre><h2>DESCRIPTION</h2>
<p>Tool runs the go tool command identified by the arguments.</p>
<p>Go ships with a number of builtin tools, and additional tools may be defined in the go.mod of the current module. `go get <b>-tool</b>' can be used to define additional tools in the current module’s go.mod file. See `go help get' for more information.</p>
<p>The command can be specified using the full package path to the tool declared with a tool directive. The default binary name of the tool, which is the last component of the package path, excluding the major version suffix, can also be used if it is unique among declared tools.</p>
<p>With no arguments it prints the list of known tools.</p> <h2>OPTIONS</h2>
<p>The <b>-n</b> flag causes tool to print the command that would be executed but not execute it.</p>
<p>The <b>-modfile</b>=<i>file</i>.mod build flag causes tool to use an alternate file instead of the go.mod in the module root directory.</p>
<p>Tool also provides the <b>-C</b>, <b>-overlay</b>, and <b>-modcacherw</b> build flags.</p>
<p>The go command places <i>$GOROOT/bin</i> at the beginning of $PATH in the environment of commands run via tool directives, so that they use the same `go' as the parent `go tool'.</p>
<p>For more about build flags, see `go help build'.</p>
<p>For more about each builtin tool command, see `go doc cmd/&lt;command&gt;'.</p> <h2>AUTHOR</h2>
<p>This manual page was created using help2man and afterwards updating the output. It is maintained by the Debian Go Compiler Team &lt;team+go-compiler@tracker.debian.org&gt; for the Debian project (and may be used by others).</p>
