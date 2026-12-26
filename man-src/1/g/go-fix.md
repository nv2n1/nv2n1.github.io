---

title: "go-fix(1)"
name: "go-fix"
section: "1"
letter: "g"
url: "/docs/linux/man/1-go-fix/"
description: "go-fix – update packages to use new APIs"
---

<p>go-fix – update packages to use new APIs</p> <h2>SYNOPSIS</h2>
<pre><code>go fix [build flags] [-fixtool prog]
    [fix flags] [packages]</code></pre><h2>DESCRIPTION</h2>
<p>Fix runs the Go fix tool (cmd/fix) on the named packages and applies suggested fixes.</p> <h2>OPTIONS</h2>
<p>It supports these flags:</p>
<dl> 
<dt><b>-diff</b></dt> 
<dd>instead of applying each fix, print the patch as a unified diff</dd>
</dl>
<p>The <b>-fixtool</b>=<i>prog</i> flag selects a different analysis tool with alternative or additional fixers; see the documentation for go vet’s <b>-vettool</b> flag for details.</p>
<p>The default fix tool is `go tool fix' or cmd/fix. For help on its fixers and their flags, run `go tool fix help'. For details of a specific fixer such as `hostport', see `go tool fix help hostport'.</p>
<p>For more about specifying packages, see `go help packages'.</p>
<p>The build flags supported by go fix are those that control package resolution and execution, such as <b>-C</b>, <b>-n</b>, <b>-x</b>, <b>-v</b>, <b>-tags</b>, and <b>-toolexec</b>. For more about these flags, see `go help build'.</p> <h2>SEE ALSO</h2>
<p><b>go fmt</b>(1), <b>go vet</b>(1).</p> <h2>AUTHOR</h2>
<p>This manual page was created using help2man and afterwards updating the output. It is maintained by the Debian Go Compiler Team &lt;team+go-compiler@tracker.debian.org&gt; for the Debian project (and may be used by others).</p>
