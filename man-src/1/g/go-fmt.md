---

title: "go-fmt(1)"
name: "go-fmt"
section: "1"
letter: "g"
url: "/docs/linux/man/1-go-fmt/"
description: "go-fmt – gofmt (reformat) package sources"
---

<p>go-fmt – gofmt (reformat) package sources</p> <h2>SYNOPSIS</h2>
<pre><code>go fmt [-n] [-x] [packages]</code></pre><h2>DESCRIPTION</h2>
<p>Fmt runs the command `<b>gofmt -l -w</b>' on the packages named by the import paths. It prints the names of the files that are modified.</p>
<p>For more about gofmt, see `go doc cmd/gofmt'. For more about specifying packages, see `go help packages'.</p>
<p>The <b>-n</b> flag prints commands that would be executed. The <b>-x</b> flag prints commands as they are executed.</p>
<p>The <b>-mod</b> flag’s value sets which module download mode to use: readonly or vendor. See `go help modules' for more.</p>
<p>To run gofmt with specific options, run gofmt itself.</p> <h2>SEE ALSO</h2>
<p><b>go fix</b>(1), <b>go vet</b>(1).</p> <h2>AUTHOR</h2>
<p>This manual page was created using help2man and afterwards updating the output. It is maintained by the Debian Go Compiler Team &lt;team+go-compiler@tracker.debian.org&gt; for the Debian project (and may be used by others).</p>
