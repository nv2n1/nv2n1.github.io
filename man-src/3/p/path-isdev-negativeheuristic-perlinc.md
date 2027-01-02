---
title: "Path::IsDev::NegativeHeuristic::PerlINC(3)"
name: "path-isdev-negativeheuristic-perlinc"
section: "3"
letter: "p"
url: "/docs/linux/man/3-path-isdev-negativeheuristic-perlinc/"
description: "Path::IsDev::NegativeHeuristic::PerlINC – White-list paths in Config.pm as being non-development roots."
---

<p>Path::IsDev::NegativeHeuristic::PerlINC – White-list paths in Config.pm as being non-development roots.</p> <h2>VERSION</h2>
<p>version 1.001003</p> <h2>METHODS</h2> <h3>&quot;paths&quot;</h3>
<p>Returns a unique list comprised of all the *exp library paths from &quot;Config.pm&quot;</p>

<pre>    uniq grep { defined and length } $Config{archlibexp}, $Config{privlibexp}, $Config{sitelibexp}, $Config{vendorlibexp};
</pre> <h3>&quot;excludes&quot;</h3>
<p>Excludes a path if its full path is any of &quot;paths&quot;</p> <h2>AUTHOR</h2>
<p>Kent Fredric &lt;kentnl@cpan.org&gt;</p> <h2>COPYRIGHT AND LICENSE</h2>
<p>This software is copyright (c) 2017 by Kent Fredric &lt;kentfredric@gmail.com&gt;.</p>
<p>This is free software; you can redistribute it and/or modify it under the same terms as the Perl 5 programming language system itself.</p>
