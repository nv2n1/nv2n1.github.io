---

title: "go-install(1)"
name: "go-install"
section: "1"
letter: "g"
url: "/docs/linux/man/1-go-install/"
description: "go-install – compile and install packages and dependencies"
---

<p>go-install – compile and install packages and dependencies</p> <h2>SYNOPSIS</h2>
<pre><code>go install [build flags] [packages]</code></pre><h2>DESCRIPTION</h2>
<p>Install compiles and installs the packages named by the import paths.</p>
<p>Executables are installed in the directory named by the GOBIN environment variable, which defaults to <i>$GOPATH/bin</i> or <i>$HOME/go/bin</i> if the GOPATH environment variable is not set. Executables in $GOROOT are installed in <i>$GOROOT/bin</i> or $GOTOOLDIR instead of $GOBIN. Cross compiled binaries are installed in $GOOS_$GOARCH subdirectories of the above.</p>
<p>If the arguments have version suffixes (like @latest or @v1.0.0), “go install” builds packages in module-aware mode, ignoring the go.mod file in the current directory or any parent directory, if there is one. This is useful for installing executables without affecting the dependencies of the main module. To eliminate ambiguity about which module versions are used in the build, the arguments must satisfy the following constraints:</p>
<ul> <li>Arguments must be package paths or package patterns (with “...” wildcards). They must not be standard packages (like fmt), meta-patterns (std, cmd, all), or relative or absolute file paths.</li> <li>All arguments must have the same version suffix. Different queries are not allowed, even if they refer to the same version.</li> <li>All arguments must refer to packages in the same module at the same version.</li> <li>Package path arguments must refer to main packages. Pattern arguments will only match main packages.</li> <li>No module is considered the “main” module. If the module containing packages named on the command line has a go.mod file, it must not contain directives (replace and exclude) that would cause it to be interpreted differently than if it were the main module. The module must not require a higher version of itself.</li> <li>Vendor directories are not used in any module. (Vendor directories are not included in the module zip files downloaded by `go install'.)</li>
</ul>
<p>If the arguments don’t have version suffixes, “go install” may run in module-aware mode or GOPATH mode, depending on the GO111MODULE environment variable and the presence of a go.mod file. See `go help modules' for details. If module-aware mode is enabled, “go install” runs in the context of the main module.</p>
<p>When module-aware mode is disabled, non-main packages are installed in the directory $GOPATH/pkg/$GOOS_$GOARCH. When module-aware mode is enabled, non-main packages are built and cached but not installed.</p>
<p>Before Go 1.20, the standard library was installed to $GOROOT/pkg/$GOOS_$GOARCH. Starting in Go 1.20, the standard library is built and cached but not installed. Setting GODEBUG=installgoroot=all restores the use of $GOROOT/pkg/$GOOS_$GOARCH.</p>
<p>For more about build flags, see `go help build'.</p>
<p>For more about specifying packages, see `go help packages'.</p> <h2>SEE ALSO</h2>
<p><b>go build</b>(1), <b>go get</b>(1), <b>go clean</b>(1).</p> <h2>AUTHOR</h2>
<p>This manual page was created using help2man and afterwards updating the output. It is maintained by the Debian Go Compiler Team &lt;team+go-compiler@tracker.debian.org&gt; for the Debian project (and may be used by others).</p>
