---
title: "Path::IsDev::NegativeHeuristic::IsDev::IgnoreFile(3)"
name: "path-isdev-negativeheuristic-isdev-ignorefile"
section: "3"
letter: "p"
url: "/docs/linux/man/3-path-isdev-negativeheuristic-isdev-ignorefile/"
description: "Path::IsDev::NegativeHeuristic::IsDev::IgnoreFile – An explicit exclusion file heuristic"
---

<p>Path::IsDev::NegativeHeuristic::IsDev::IgnoreFile – An explicit exclusion file heuristic</p> <h2>VERSION</h2>
<p>version 1.001003</p> <h2>SYNOPSIS</h2>
<p>In a "::HeuristicSet":</p><pre><code>    sub negative_heuristics { return 'IsDev::IgnoreFile' }</code></pre><p>Then on your file system:</p><pre><code>    touch .path_isdev_ignore</code></pre><p>Then the given location will no longer be a possible candidate for being deemed a "dev" root directory.</p><p>However:</p><ul> <li>Its parents can still be deemed &quot;dev&quot; directories</li> <li>Its children can still be deemed &quot;dev&quot; directories</li>
</ul><h2>METHODS</h2> <h3>&quot;excludes_files&quot;</h3>
<p>Files valid for triggering this heuristic:</p>

<pre>    .path_isdev_ignore
</pre> <h3>&quot;excludes&quot;</h3>
<p>Returns an exclusion if any of &quot;excludes_files&quot; exists, and are files.</p> <h2>AUTHOR</h2>
<p>Kent Fredric &lt;kentnl@cpan.org&gt;</p> <h2>COPYRIGHT AND LICENSE</h2>
<p>This software is copyright (c) 2017 by Kent Fredric &lt;kentfredric@gmail.com&gt;.</p>
<p>This is free software; you can redistribute it and/or modify it under the same terms as the Perl 5 programming language system itself.</p>
