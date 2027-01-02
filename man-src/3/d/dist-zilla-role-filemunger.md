---
title: "Dist::Zilla::Role::FileMunger(3)"
name: "dist-zilla-role-filemunger"
section: "3"
letter: "d"
url: "/docs/linux/man/3-dist-zilla-role-filemunger/"
description: "Dist::Zilla::Role::FileMunger – something that alters a file's destination or content"
---

<p>Dist::Zilla::Role::FileMunger – something that alters a file's destination or content</p> <h2>VERSION</h2>
<p>version 6.037</p> <h2>DESCRIPTION</h2>
<p>A FileMunger has an opportunity to mess around with each file that will be included in the distribution. Each FileMunger's &quot;munge_files&quot; method is called once. By default, this method will just call the &quot;munge_file&quot; method (note the missing terminal 's') once for each file, excluding files with an encoding attribute of 'bytes'.</p>
<p>The &quot;munge_file&quot; method is expected to change attributes about the file before it is written out to the built distribution.</p>
<p>If you want to modify all files (including ones with an encoding of 'bytes') or want to select a more limited set of files, you can provide your own &quot;munge_files&quot; method.</p> <h2>PERL VERSION</h2>
<p>This module should work on any version of perl still receiving updates from the Perl 5 Porters. This means it should work on any version of perl released in the last two to three years. (That is, if the most recently released version is v5.40, then this module should work on both v5.40 and v5.38.)</p>
<p>Although it may work on older versions of perl, no guarantee is made that the minimum required version will not be increased. The version may be increased for any reason, and there is no promise that patches will be accepted to lower the minimum required perl.</p> <h2>AUTHOR</h2>
<p>Ricardo SIGNES 😏 &lt;cpan@semiotic.systems&gt;</p> <h2>COPYRIGHT AND LICENSE</h2>
<p>This software is copyright (c) 2026 by Ricardo SIGNES.</p>
<p>This is free software; you can redistribute it and/or modify it under the same terms as the Perl 5 programming language system itself.</p>
