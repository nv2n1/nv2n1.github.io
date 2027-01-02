---
title: "Path::IsDev::NegativeHeuristic::HomeDir(3)"
name: "path-isdev-negativeheuristic-homedir"
section: "3"
letter: "p"
url: "/docs/linux/man/3-path-isdev-negativeheuristic-homedir/"
description: "Path::IsDev::NegativeHeuristic::HomeDir – User home directories are not development roots"
---

<p>Path::IsDev::NegativeHeuristic::HomeDir – User home directories are not development roots</p> <h2>VERSION</h2>
<p>version 1.001003</p> <h2>METHODS</h2> <h3>&quot;paths&quot;</h3>
<p>Excludes any values returned by &quot;File::HomeDir&quot;</p>

<pre>    uniq grep { defined and length }
      File::HomeDir-&gt;my_home,
      File::HomeDir-&gt;my_desktop,
      File::HomeDir-&gt;my_music,
      File::HomeDir-&gt;my_pictures,
      File::HomeDir-&gt;my_videos,
      File::HomeDir-&gt;my_data;
</pre> <h3>&quot;excludes&quot;</h3>
<p>Excludes any path that matches a &quot;realpath&quot; of a &quot;File::HomeDir&quot; path</p> <h2>AUTHOR</h2>
<p>Kent Fredric &lt;kentnl@cpan.org&gt;</p> <h2>COPYRIGHT AND LICENSE</h2>
<p>This software is copyright (c) 2017 by Kent Fredric &lt;kentfredric@gmail.com&gt;.</p>
<p>This is free software; you can redistribute it and/or modify it under the same terms as the Perl 5 programming language system itself.</p>
