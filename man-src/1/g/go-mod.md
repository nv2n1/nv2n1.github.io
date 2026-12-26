---

title: "go-mod(1)"
name: "go-mod"
section: "1"
letter: "g"
url: "/docs/linux/man/1-go-mod/"
description: "go-mod – module maintenance"
---

<p>go-mod – module maintenance</p> <h2>SYNOPSIS</h2>
<pre><code>go mod command [arguments]</code></pre><h2>DESCRIPTION</h2>
<p>Go mod provides access to operations on modules.</p>
<p>Note that support for modules is built into all the go commands, not just `go mod'. For example, day-to-day adding, removing, upgrading, and downgrading of dependencies should be done using `go get'. See `go help modules' for an overview of module functionality.</p> <h2>COMMANDS</h2>
<dl> 
<dt><b>download</b></dt> 
<dd>download modules to local cache</dd> 
<dt><b>edit</b></dt> 
<dd>edit go.mod from tools or scripts</dd> 
<dt><b>graph</b></dt> 
<dd>print module requirement graph</dd> 
<dt><b>init</b></dt> 
<dd>initialize new module in current directory</dd> 
<dt><b>tidy</b></dt> 
<dd>add missing and remove unused modules</dd> 
<dt><b>vendor</b></dt> 
<dd>make vendored copy of dependencies</dd> 
<dt><b>verify</b></dt> 
<dd>verify dependencies have expected content</dd> 
<dt><b>why</b></dt> 
<dd>explain why packages or modules are needed</dd>
</dl>
<p>Use “go help mod &lt;command&gt;” for more information about a command.</p> <h2>AUTHOR</h2>
<p>This manual page was created using help2man and afterwards updating the output. It is maintained by the Debian Go Compiler Team &lt;team+go-compiler@tracker.debian.org&gt; for the Debian project (and may be used by others).</p>
