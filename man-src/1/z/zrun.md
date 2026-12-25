---

title: "zrun(1)"
name: "zrun"
section: "1"
letter: "z"
url: "/docs/linux/man/1-zrun/"
description: "zrun – automatically uncompress arguments to command"
---

<p>zrun – automatically uncompress arguments to command</p> <h2>SYNOPSIS</h2>
<pre><code>zrun command file.gz [...]</code></pre><h2>DESCRIPTION</h2>
<p>Prefixing a shell command with &quot;zrun&quot; causes any compressed files that are arguments of the command to be transparently uncompressed to temp files (not pipes) and the uncompressed files fed to the command.</p>
<p>This is a quick way to run a command that does not itself support compressed files, without manually uncompressing the files.</p>
<p>The following compression types are supported: gz bz2 Z xz lzma lzo zstd</p>
<p>If zrun is linked to some name beginning with z, like zprog, and the link is executed, this is equivalent to executing &quot;zrun prog&quot;.</p> <h2>BUGS</h2>
<p>Modifications to the uncompressed temporary file are not fed back into the input file, so using this as a quick way to make an editor support compressed files won't work.</p> <h2>AUTHOR</h2>
<p>Copyright 2006 by Chung-chieh Shan &lt;ccshan@post.harvard.edu&gt;</p>
