---

title: "go-version(1)"
name: "go-version"
section: "1"
letter: "g"
url: "/docs/linux/man/1-go-version/"
description: "go-version – print Go version"
---

<p>go-version – print Go version</p> <h2>SYNOPSIS</h2>
<pre><code>go version [-m] [-v] [-json] [file
    ...]</code></pre><h2>DESCRIPTION</h2>
<p>Version prints the build information for Go binary files.</p>
<p>Go version reports the Go version used to build each of the named files.</p>
<p>If no files are named on the command line, go version prints its own version information.</p>
<p>If a directory is named, go version walks that directory, recursively, looking for recognized Go binaries and reporting their versions. By default, go version does not report unrecognized files found during a directory scan. The <b>-v</b> flag causes it to report unrecognized files.</p>
<p>The <b>-m</b> flag causes go version to print each file’s embedded module version information, when available. In the output, the module information consists of multiple lines following the version line, each indented by a leading tab character.</p>
<p>The <b>-json</b> flag is similar to <b>-m</b> but outputs the runtime/debug.BuildInfo in JSON format. If flag <b>-json</b> is specified without <b>-m</b>, go version reports an error.</p> <h2>SEE ALSO</h2>
<p><b>go doc runtime/debug.BuildInfo</b>.</p> <h2>AUTHOR</h2>
<p>This manual page was created using help2man and afterwards updating the output. It is maintained by the Debian Go Compiler Team &lt;team+go-compiler@tracker.debian.org&gt; for the Debian project (and may be used by others).</p>
