---

title: "go(1)"
name: "go"
section: "1"
letter: "g"
url: "/docs/linux/man/1-go/"
description: "go – tool for managing Go source code"
---

<p>go – tool for managing Go source code</p> <h2>SYNOPSIS</h2>
<pre><code>go command [arguments]</code></pre><h2>DESCRIPTION</h2>
<p>The Go distribution includes a command, named <b>go</b>, that automates the downloading, building, installation, and testing of Go packages and commands.</p> <h2>COMMANDS</h2>
<p>Each command is documented in its own manpage. For example, the <b>build</b> command is documented in <b><a href="/docs/linux/man/1-go-build/">go-build</a></b>(1).</p>
<dl> 
<dt><b>bug</b></dt> 
<dd>start a bug report</dd> 
<dt><b>build</b></dt> 
<dd>compile packages and dependencies</dd> 
<dt><b>clean</b></dt> 
<dd>remove object files and cached files</dd> 
<dt><b>doc</b></dt> 
<dd>show documentation for package or symbol</dd> 
<dt><b>env</b></dt> 
<dd>print Go environment information</dd> 
<dt><b>fix</b></dt> 
<dd>apply fixes suggested by static checkers</dd> 
<dt><b>fmt</b></dt> 
<dd>gofmt (reformat) package sources</dd> 
<dt><b>generate</b></dt> 
<dd>generate Go files by processing source</dd> 
<dt><b>get</b></dt> 
<dd>add dependencies to current module and install them</dd> 
<dt><b>install</b></dt> 
<dd>compile and install packages and dependencies</dd> 
<dt><b>list</b></dt> 
<dd>list packages or modules</dd> 
<dt><b>mod</b></dt> 
<dd>module maintenance</dd> 
<dt><b>run</b></dt> 
<dd>compile and run Go program</dd> 
<dt><b>telemetry</b></dt> 
<dd>manage telemetry data and settings</dd> 
<dt><b>test</b></dt> 
<dd>test packages</dd> 
<dt><b>tool</b></dt> 
<dd>run specified go tool</dd> 
<dt><b>version</b></dt> 
<dd>print Go version</dd> 
<dt><b>vet</b></dt> 
<dd>report likely mistakes in packages</dd> 
<dt><b>work</b></dt> 
<dd>workspace maintenance</dd>
</dl>
<p>Use “go help &lt;command&gt;” for more information about a command.</p>
<p>Additional help topics:</p>
<dl> 
<dt><b>buildconstraint</b></dt> 
<dd>build constraints</dd> 
<dt><b>buildjson</b></dt> 
<dd>build -json encoding</dd> 
<dt><b>buildmode</b></dt> 
<dd>build modes</dd> 
<dt><b>c</b></dt> 
<dd>calling between Go and C</dd> 
<dt><b>cache</b></dt> 
<dd>build and test caching</dd> 
<dt><b>environment</b></dt> 
<dd>environment variables</dd> 
<dt><b>filetype</b></dt> 
<dd>file types</dd> 
<dt><b>goauth</b></dt> 
<dd>GOAUTH environment variable</dd> 
<dt><b>go.mod</b></dt> 
<dd>the go.mod file</dd> 
<dt><b>gopath</b></dt> 
<dd>GOPATH environment variable</dd> 
<dt><b>goproxy</b></dt> 
<dd>module proxy protocol</dd> 
<dt><b>importpath</b></dt> 
<dd>import path syntax</dd> 
<dt><b>modules</b></dt> 
<dd>modules, module versions, and more</dd> 
<dt><b>module-auth</b></dt> 
<dd>module authentication using go.sum</dd> 
<dt><b>packages</b></dt> 
<dd>package lists and patterns</dd> 
<dt><b>private</b></dt> 
<dd>configuration for downloading non-public code</dd> 
<dt><b>testflag</b></dt> 
<dd>testing flags</dd> 
<dt><b>testfunc</b></dt> 
<dd>testing functions</dd> 
<dt><b>vcs</b></dt> 
<dd>controlling version control with GOVCS</dd>
</dl>
<p>Use “go help &lt;topic&gt;” for more information about that topic.</p> <h2>AUTHOR</h2>
<p>This manual page was created using help2man and afterwards updating the output. It is maintained by the Debian Go Compiler Team &lt;team+go-compiler@tracker.debian.org&gt; for the Debian project (and may be used by others).</p>
