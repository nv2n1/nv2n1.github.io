---
title: "ostree-ls(1)"
name: "ostree-ls"
section: "1"
letter: "o"
url: "/docs/linux/man/1-ostree-ls/"
description: "ostree-ls – List file paths"
---

<p>ostree-ls – List file paths</p> <h2>SYNOPSIS</h2>
<pre><code>ostree ls [OPTIONS...] {COMMIT} [PATHS...]</code></pre><h2>DESCRIPTION</h2>
<p>Prints a list of file paths within the given commit, and within the given path(s) if specified. The first letter of the file line output specifies the type: &quot;-&quot; for regular file, &quot;d&quot; for directory, &quot;l&quot; for symbolic link. See EXAMPLE section for more detail on the specific output.</p> <h2>OPTIONS</h2>
<p><b>--dironly</b>,<b>-d</b></p>
<p>Do not recurse into directory arguments.</p>
<p><b>--recursive</b>,<b>-R</b></p>
<p>Print directories recursively.</p>
<p><b>--checksum</b>,<b>-C</b></p>
<p>Print checksum.</p>
<p><b>--xattrs</b>,<b>-X</b></p>
<p>Print extended attributes.</p>
<p><b>--nul-filenames-only</b></p>
<p>Print only filenames, NUL separated.</p> <h2>EXAMPLE</h2>
<p><b>$ ostree ls my-branch</b></p>
 <pre>        d00644 0 0    0 /
        -00644 0 0    2 /helloworld.txt
        d00755 0 0    0 /testdirectory</pre> <p>Here, the first column is the file-type symbol (as explained in the DESCRIPTION section) followed by the S_IFMT file type. The next two columns (here: 0 0) are respectively the user ID and group ID for the file. After the break, the next number represents that file's standard size. The final column is the file path.</p>
