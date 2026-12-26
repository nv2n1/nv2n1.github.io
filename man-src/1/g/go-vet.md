---

title: "go-vet(1)"
name: "go-vet"
section: "1"
letter: "g"
url: "/docs/linux/man/1-go-vet/"
description: "go-vet – report likely mistakes in packages"
---

<p>go-vet – report likely mistakes in packages</p> <h2>SEE ALSO</h2>
<p><b>go vet</b> [<i>build flags</i>] [<b>-vettool</b> <i>prog</i>] [<i>vet flags</i>] [<i>packages</i>]</p> <h2>DESCRIPTION</h2>
<p>Vet runs the Go vet tool (cmd/vet) on the named packages and reports diagnostics.</p> <h2>OPTIONS</h2>
<p>It supports these flags:</p>
<p><b>-c</b> <i>int</i></p> <p>display offending line with this many lines of context (default <b>-1</b>)</p> <p><b>-json</b></p> <p>emit JSON output</p> <p><b>-fix</b></p> <p>instead of printing each diagnostic, apply its first fix (if any)</p> <p><b>-diff</b></p> <p>instead of applying each fix, print the patch as a unified diff</p> <p>The <b>-vettool</b>=<i>prog</i> flag selects a different analysis tool with alternative or additional checks. For example, the `shadow' analyzer can be built and run using these commands:</p>
<dl> 
 
<dd> <pre>go install golang.org/x/tools/go/analysis/passes/shadow/cmd/shadow@latest
go vet -vettool=$(which shadow)
    </pre> </dd>
</dl>
<p>Alternative vet tools should be built atop golang.org/x/tools/go/analysis/unitchecker, which handles the interaction with go vet.</p>
<p>The default vet tool is `go tool vet' or cmd/vet. For help on its checkers and their flags, run `go tool vet help'. For details of a specific checker such as `printf', see `go tool vet help printf'.</p>
<p>For more about specifying packages, see `go help packages'.</p>
<p>The build flags supported by go vet are those that control package resolution and execution, such as <b>-C</b>, <b>-n</b>, <b>-x</b>, <b>-v</b>, <b>-tags</b>, and <b>-toolexec</b>. For more about these flags, see `go help build'.</p> <h2>SEE ALSO</h2>
<p><b>go fmt</b>(1), <b>go fix</b>(1).</p> <h2>AUTHOR</h2>
<p>This manual page was created using help2man and afterwards updating the output. It is maintained by the Debian Go Compiler Team &lt;team+go-compiler@tracker.debian.org&gt; for the Debian project (and may be used by others).</p>
