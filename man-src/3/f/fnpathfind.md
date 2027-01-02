---
title: "fnpathfind(3)"
name: "fnpathfind"
section: "3"
letter: "f"
url: "/docs/linux/man/3-fnpathfind/"
description: "fnpathfind – find a file in a list of directories"
---

<p>fnpathfind – find a file in a list of directories</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;publib.h&gt;
int fnpathfind(const char *path, const char *tgt,
                     char *res, size_t max);</code></pre><h2>DESCRIPTION</h2>
<p><i>pathfind</i> looks for a file in a list of directories. The argument `path' is a colon separated list of directories, typically the contents of an environment variable like PATH, MANPATH, or CDPATH. The function will go through the directories in the path and look in each directory for a file given in argument `target' until it finds it. Only an exact match is reported, no wild cards or globbing.</p>
<p>The names that are matched are formed by taking an element from the path and prepending it to target. An empty element means the current directory, as does the name &quot;.&quot;.</p>
<p>The function returns -1 for failure (not found or error), or the total size for the full name (the full name may have been truncated when stored into result).</p> <h2>BUGS</h2>
<p>The function uses dynamic memory allocation and may therefore fail due to insufficient memory.</p>
<p>It is not trivial to know in which directory the search ended. This makes is difficult to continue the search.</p> <h2>SEE ALSO</h2>
<p>publib(3), fname(3)</p> <h2>AUTHOR</h2>
<p>Lars Wirzenius (lars.wirzenius@helsinki.fi)</p>
