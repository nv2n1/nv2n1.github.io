---
title: "Dist::Zilla::Role::ArchiveBuilder(3)"
name: "dist-zilla-role-archivebuilder"
section: "3"
letter: "d"
url: "/docs/linux/man/3-dist-zilla-role-archivebuilder/"
description: "Dist::Zilla::Role::ArchiveBuilder – something that builds archives"
---

<p>Dist::Zilla::Role::ArchiveBuilder – something that builds archives</p> <h2>VERSION</h2>
<p>version 6.037</p> <h2>DESCRIPTION</h2>
<p>Plugins implementing this role have their &quot;build_archive&quot; method called when it is time to build the archive.</p> <h2>PERL VERSION</h2>
<p>This module should work on any version of perl still receiving updates from the Perl 5 Porters. This means it should work on any version of perl released in the last two to three years. (That is, if the most recently released version is v5.40, then this module should work on both v5.40 and v5.38.)</p>
<p>Although it may work on older versions of perl, no guarantee is made that the minimum required version will not be increased. The version may be increased for any reason, and there is no promise that patches will be accepted to lower the minimum required perl.</p> <h2>METHODS</h2> <h3>build_archive</h3>
<p>This method takes three arguments, and returns a Path::Tiny instance containing the path to the archive.</p>
<dl> 
<dt>archive_basename</dt> 
<dd>This is the name of the archive (including &quot;-TRIAL&quot; if appropriate) without the format extension (that is the &quot;.tar.gz&quot; part). The plugin implementing this role should add the appropriate full path including extension as the returned Path::Tiny instance. Not including the extension allows the plugin to choose its own format.</dd> 
<dt>built_in</dt> 
<dd>This is a Path::Tiny where the distribution has been built.</dd> 
<dt>dist_basename</dt> 
<dd>This method will return the dist's basename (e.g. &quot;Dist-Name-1.01&quot; as a Path::Tiny. The basename is used as the top-level directory in the tarball. It does not include &quot;-TRIAL&quot;, even if building a trial dist.</dd>
</dl> <h2>AUTHOR</h2>
<p>Ricardo SIGNES 😏 &lt;cpan@semiotic.systems&gt;</p> <h2>COPYRIGHT AND LICENSE</h2>
<p>This software is copyright (c) 2026 by Ricardo SIGNES.</p>
<p>This is free software; you can redistribute it and/or modify it under the same terms as the Perl 5 programming language system itself.</p>
