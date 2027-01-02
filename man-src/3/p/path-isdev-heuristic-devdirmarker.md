---
title: "Path::IsDev::Heuristic::DevDirMarker(3)"
name: "path-isdev-heuristic-devdirmarker"
section: "3"
letter: "p"
url: "/docs/linux/man/3-path-isdev-heuristic-devdirmarker/"
description: "Path::IsDev::Heuristic::DevDirMarker – Determine if a path contains a .devdir file"
---

<p>Path::IsDev::Heuristic::DevDirMarker – Determine if a path contains a .devdir file</p> <h2>VERSION</h2>
<p>version 1.001003</p> <h2>DESCRIPTION</h2>
<p>This Heuristic is a workaround that is likely viable in the event none of the other Heuristics work.</p>
<p>All this heuristic checks for is the presence of a special file called &quot;.devdir&quot;, which is intended as an explicit notation that &quot;This directory is a project root&quot;.</p>
<p>An example case where you might need such a Heuristic, is the scenario where you're not working with a Perl &quot;CPAN&quot; dist, but are instead working on a project in a different language, where Perl is simply there for build/test purposes.</p> <h2>METHODS</h2> <h3>&quot;files&quot;</h3>
<p>Matches files named:</p>

<pre>    .devdir
</pre> <h3>&quot;matches&quot;</h3>
<p>Matches if any of the files in &quot;files&quot; exist as children of the &quot;path&quot;</p> <h2>AUTHOR</h2>
<p>Kent Fredric &lt;kentnl@cpan.org&gt;</p> <h2>COPYRIGHT AND LICENSE</h2>
<p>This software is copyright (c) 2017 by Kent Fredric &lt;kentfredric@gmail.com&gt;.</p>
<p>This is free software; you can redistribute it and/or modify it under the same terms as the Perl 5 programming language system itself.</p>
