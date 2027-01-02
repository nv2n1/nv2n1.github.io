---
title: "Dist::Zilla::Role::FileFinder(3)"
name: "dist-zilla-role-filefinder"
section: "3"
letter: "d"
url: "/docs/linux/man/3-dist-zilla-role-filefinder/"
description: "Dist::Zilla::Role::FileFinder – something that finds files within the distribution"
---

<p>Dist::Zilla::Role::FileFinder – something that finds files within the distribution</p> <h2>VERSION</h2>
<p>version 6.037</p> <h2>DESCRIPTION</h2>
<p>A FileFinder plugin locates files within the distribution. This role exists so that sets of files can be easily described in one configuration section and then used by one or more other plugin.</p>
<p>Plugins implementing this role must provide a &quot;find_files&quot; method which will be called with no arguments and must return an arrayref of files. (This arrayref should not be re-used, as it may be altered once returned.)</p>
<p>For example, imagine a simple glob-like FileFinder that expects configuration like this:</p>

<pre>  [Glob / RootModules]
  glob = *.pm
</pre>
<p>This sets up a FileFinder named &quot;RootModules&quot; which will contain all <i>pm</i> files in the root directory.</p>
<p>Another plugin that knows how to use FileFinder plugins might be configured like this:</p>

<pre>  [ModuleRelocator]
  finder = RootModules
  relocate_to = attic
</pre>
<p>Finders may operate on any rules they like, checking file size, content, name, or other properties. They should re-perform their &quot;finding&quot; on each call to &quot;find_files&quot; as the files in the distribution may have changed.</p> <h2>PERL VERSION</h2>
<p>This module should work on any version of perl still receiving updates from the Perl 5 Porters. This means it should work on any version of perl released in the last two to three years. (That is, if the most recently released version is v5.40, then this module should work on both v5.40 and v5.38.)</p>
<p>Although it may work on older versions of perl, no guarantee is made that the minimum required version will not be increased. The version may be increased for any reason, and there is no promise that patches will be accepted to lower the minimum required perl.</p> <h2>AUTHOR</h2>
<p>Ricardo SIGNES 😏 &lt;cpan@semiotic.systems&gt;</p> <h2>COPYRIGHT AND LICENSE</h2>
<p>This software is copyright (c) 2026 by Ricardo SIGNES.</p>
<p>This is free software; you can redistribute it and/or modify it under the same terms as the Perl 5 programming language system itself.</p>
