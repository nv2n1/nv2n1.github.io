---

title: "go-get(1)"
name: "go-get"
section: "1"
letter: "g"
url: "/docs/linux/man/1-go-get/"
description: "go-get – add dependencies to current module and install them"
---

<p>go-get – add dependencies to current module and install them</p> <h2>SYNOPSIS</h2>
<pre><code>go get [-t] [-u] [-tool] [build
    flags] [packages]</code></pre><h2>DESCRIPTION</h2>
<p>Get resolves its command-line arguments to packages at specific module versions, updates go.mod to require those versions, and downloads source code into the module cache.</p>
<p>To add a dependency for a package or upgrade it to its latest version:</p> <p>go get example.com/pkg</p> <p>To upgrade or downgrade a package to a specific version:</p> <p>go get example.com/pkg@v1.2.3</p> <p>To remove a dependency on a module and downgrade modules that require it:</p> <p>go get example.com/mod@none</p> <p>To upgrade the minimum required Go version to the latest released Go version:</p> <p>go get go@latest</p> <p>To upgrade the Go toolchain to the latest patch release of the current Go toolchain:</p> <p>go get toolchain@patch</p> <p>See https://go.dev/ref/mod#go-get for details.</p>
<p>In earlier versions of Go, `go get' was used to build and install packages. Now, `go get' is dedicated to adjusting dependencies in go.mod. `go install' may be used to build and install commands instead. When a version is specified, `go install' runs in module-aware mode and ignores the go.mod file in the current directory. For example:</p>
<dl> 
 
<dd> <pre>go install example.com/pkg@v1.2.3
go install example.com/pkg@latest
    </pre> </dd>
</dl>
<p>See `go help install' or https://go.dev/ref/mod#go-install for details.</p>
<p>`go get' accepts the following flags.</p>
<p>The <b>-t</b> flag instructs get to consider modules needed to build tests of packages specified on the command line.</p>
<p>The <b>-u</b> flag instructs get to update modules providing dependencies of packages named on the command line to use newer minor or patch releases when available.</p>
<p>The <b>-u</b>=<i>patch</i> flag (not <b>-u</b> patch) also instructs get to update dependencies, but changes the default to select patch releases.</p>
<p>When the <b>-t</b> and <b>-u</b> flags are used together, get will update test dependencies as well.</p>
<p>The <b>-tool</b> flag instructs go to add a matching tool line to go.mod for each listed package. If <b>-tool</b> is used with @none, the line will be removed. See `go help tool' for more information.</p>
<p>The <b>-x</b> flag prints commands as they are executed. This is useful for debugging version control commands when a module is downloaded directly from a repository.</p>
<p>For more about build flags, see `go help build'.</p>
<p>For more about modules, see https://go.dev/ref/mod.</p>
<p>For more about using `go get' to update the minimum Go version and suggested Go toolchain, see https://go.dev/doc/toolchain.</p>
<p>For more about specifying packages, see `go help packages'.</p> <h2>SEE ALSO</h2>
<p><b>go build</b>(1), <b>go install</b>(1), <b>go clean</b>(1), <b>go mod</b>(1).</p> <h2>AUTHOR</h2>
<p>This manual page was created using help2man and afterwards updating the output. It is maintained by the Debian Go Compiler Team &lt;team+go-compiler@tracker.debian.org&gt; for the Debian project (and may be used by others).</p>
