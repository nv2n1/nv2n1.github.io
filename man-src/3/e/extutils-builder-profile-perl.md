---
title: "ExtUtils::Builder::Profile::Perl(3)"
name: "extutils-builder-profile-perl"
section: "3"
letter: "e"
url: "/docs/linux/man/3-extutils-builder-profile-perl/"
description: "ExtUtils::Builder::Profile::Perl – A profile for compiling and linking against perl"
---

<p>ExtUtils::Builder::Profile::Perl – A profile for compiling and linking against perl</p> <h2>VERSION</h2>
<p>version 0.037</p> <h2>SYNOPSIS</h2>
<pre><code> $planner-&gt;load_extension('ExtUtils::Builder::BuildTools::FromPerl', '0.034',
    profiles =&gt; ['@Perl'],
 );</code></pre><h2>DESCRIPTION</h2>
<p>This is a profile for compiling against perl, whether you're compiling an XS extension or embedding it into your application.</p> <h2>AUTHOR</h2>
<p>Leon Timmermans &lt;fawaka@gmail.com&gt;</p> <h2>COPYRIGHT AND LICENSE</h2>
<p>This software is copyright (c) 2012 by Leon Timmermans.</p>
<p>This is free software; you can redistribute it and/or modify it under the same terms as the Perl 5 programming language system itself.</p>
