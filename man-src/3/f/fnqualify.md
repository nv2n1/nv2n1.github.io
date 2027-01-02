---
title: "fnqualify(3)"
name: "fnqualify"
section: "3"
letter: "f"
url: "/docs/linux/man/3-fnqualify/"
description: "fnqualify – qualify a filename"
---

<p>fnqualify – qualify a filename</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;publib.h&gt;
size_t fnqualify(char *result, const char *path, size_t max);</code></pre><h2>DESCRIPTION</h2>
<p><i>fname_qualify</i> qualifies a filename. This means that if the input name is not an absolute name (i.e. starts from the root directory, e.g. is <b>foo</b>, not <b>/tmp/foo</b>), the current directory will be prepended to it. Also, tilde conversion is done: if the filename begins with a tilde (~), the tilde is replaced with the home directory of the user, and if it begins with a tilde and a username, both are replaced with the home directory of the given user.</p>
<p>Simplifications like replacing /./ with /, and /foo/../bar with /bar are not done because of problems with symbolic links.</p> <h2>RETURNS</h2>
<p>The function returns -1 if there was some error, or the total size of the full name otherwise. The return value may be greater than the maximum size given by the last argument; only as much as allowed by that is actually written, though.</p> <h2>SEE ALSO</h2>
<p>publib(3), fname(3)</p> <h2>AUTHOR</h2>
<p>Lars Wirzenius (lars.wirzenius@helsinki.fi)</p>
