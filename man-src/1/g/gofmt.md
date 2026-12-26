---

title: "gofmt(1)"
name: "gofmt"
section: "1"
letter: "g"
url: "/docs/linux/man/1-gofmt/"
description: "gofmt – format Go programs"
---

<p>gofmt – format Go programs</p> <h2>SYNOPSIS</h2>
<pre><code>gofmt [flags] [path ...]</code></pre><h2>DESCRIPTION</h2>
<p>Gofmt formats Go programs. It uses tabs for indentation and blanks for alignment. Alignment assumes that an editor is using a fixed-width font.</p>
<p>Without an explicit path, it processes the standard input. Given a file, it operates on that file; given a directory, it operates on all .go files in that directory, recursively. (Files starting with a period are ignored.) By default, gofmt prints the reformatted sources to standard output.</p> <h2>OPTIONS</h2>
<dl> 
<dt><b>-cpuprofile</b> <i>string</i></dt> 
<dd>write cpu profile to this file</dd> 
<dt><b>-d</b></dt> 
<dd>display diffs instead of rewriting files</dd> 
<dt><b>-e</b></dt> 
<dd>report all errors (not just the first 10 on different lines)</dd> 
<dt><b>-l</b></dt> 
<dd>list files whose formatting differs from gofmt’s</dd> 
<dt><b>-r</b> <i>string</i></dt> 
<dd>rewrite rule (e.g., `a[b:len(a)] -&gt; a[b:]')</dd> 
<dt><b>-s</b></dt> 
<dd>simplify code</dd> 
<dt><b>-w</b></dt> 
<dd>write result to (source) file instead of stdout</dd>
</dl> <h2>AUTHOR</h2>
<p>This manual page was created using help2man and afterwards updating the output. It is maintained by the Debian Go Compiler Team &lt;team+go-compiler@tracker.debian.org&gt; for the Debian project (and may be used by others).</p>
