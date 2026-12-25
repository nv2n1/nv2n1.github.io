---

title: "sponge(1)"
name: "sponge"
section: "1"
letter: "s"
url: "/docs/linux/man/1-sponge/"
description: "sponge – soak up standard input and write to a file"
---

<p>sponge – soak up standard input and write to a file</p> <h2>SYNOPSIS</h2>
<pre><code>sed '...' file | grep '...' | sponge [-a] file</code></pre><h2>DESCRIPTION</h2>
<p><b>sponge</b> reads standard input and writes it out to the specified file. Unlike a shell redirect, <b>sponge</b> soaks up all its input before writing the output file. This allows constructing pipelines that read from and write to the same file.</p>
<p><b>sponge</b> preserves the permissions of the output file if it already exists.</p>
<p>When possible, <b>sponge</b> creates or updates the output file atomically by renaming a temp file into place. (This cannot be done if TMPDIR is not in the same filesystem.)</p>
<p>If the output file is a special file or symlink, the data will be written to it, non-atomically.</p>
<p>If no file is specified, <b>sponge</b> outputs to stdout.</p> <h2>OPTIONS</h2>
<p><b>-a</b></p>
<p>Replace the file with a new file that contains the file's original content, with the standard input appended to it. This is done atomically when possible.</p> <h2>AUTHOR</h2>
<p>Colin Watson and Tollef Fog Heen</p>
