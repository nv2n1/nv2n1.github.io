---

title: "go-run(1)"
name: "go-run"
section: "1"
letter: "g"
url: "/docs/linux/man/1-go-run/"
description: "go-run – compile and run Go program"
---

<p>go-run – compile and run Go program</p> <h2>SYNOPSIS</h2>
<pre><code>go run [build flags] [-exec xprog]
    package [arguments...]</code></pre><h2>DESCRIPTION</h2>
<p>Run compiles and runs the named main Go package. Typically the package is specified as a list of .go source files from a single directory, but it may also be an import path, file system path, or pattern matching a single known package, as in `go run .' or `go run my/cmd'.</p>
<p>If the package argument has a version suffix (like @latest or @v1.0.0), “go run” builds the program in module-aware mode, ignoring the go.mod file in the current directory or any parent directory, if there is one. This is useful for running programs without affecting the dependencies of the main module.</p>
<p>If the package argument doesn’t have a version suffix, “go run” may run in module-aware mode or GOPATH mode, depending on the GO111MODULE environment variable and the presence of a go.mod file. See `go help modules' for details. If module-aware mode is enabled, “go run” runs in the context of the main module.</p>
<p>By default, `go run' runs the compiled binary directly: `a.out arguments...'. If the <b>-exec</b> flag is given, `go run' invokes the binary using xprog:</p> <p>`xprog a.out arguments...'.</p> <p>If the <b>-exec</b> flag is not given, GOOS or GOARCH is different from the system default, and a program named go_<i>G</i><i>O</i><i>O</i><i>S</i>_GOARCH_exec can be found on the current search path, `go run' invokes the binary using that program, for example `go_js_wasm_exec a.out arguments...'. This allows execution of cross-compiled programs when a simulator or other execution method is available.</p>
<p>By default, `go run' compiles the binary without generating the information used by debuggers, to reduce build time. To include debugger information in the binary, use `go build'.</p>
<p>The go command places <i>$GOROOT/bin</i> at the beginning of $PATH in the subprocess environment, so that subprocesses that execute `go' commands use the same `go' as their parent.</p>
<p>The exit status of Run is not the exit status of the compiled binary.</p>
<p>For more about build flags, see `go help build'. For more about specifying packages, see `go help packages'.</p> <h2>SEE ALSO</h2>
<p><b>go build</b>(1).</p> <h2>AUTHOR</h2>
<p>This manual page was created using help2man and afterwards updating the output. It is maintained by the Debian Go Compiler Team &lt;team+go-compiler@tracker.debian.org&gt; for the Debian project (and may be used by others).</p>
