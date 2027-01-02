---
title: "Code::TidyAll::Role::Tempdir(3)"
name: "code-tidyall-role-tempdir"
section: "3"
letter: "c"
url: "/docs/linux/man/3-code-tidyall-role-tempdir/"
description: "Code::TidyAll::Role::Tempdir – Provides a _tempdir attribute for Code::TidyAll classes"
---

<p>Code::TidyAll::Role::Tempdir – Provides a _tempdir attribute for Code::TidyAll classes</p> <h2>VERSION</h2>
<p>version 0.85</p> <h2>SYNOPSIS</h2>
<pre><code>    package Whatever;
    use Moo;
    with 'Code::TidyAll::Role::Tempdir';</code></pre><h2>DESCRIPTION</h2>
<p>A role to add tempdir attributes to classes.</p> <h2>ATTRIBUTES</h2>
<dl> 
<dt>_tempdir</dt> 
<dd>The temp directory. Lazily constructed if not passed</dd> 
<dt>no_cleanup</dt> 
<dd>A boolean indicating if the temp directory created by the &quot;_tempdir&quot; builder should not automatically clean up after itself</dd>
</dl> <h2>SUPPORT</h2>
<p>Bugs may be submitted at &lt;https://github.com/houseabsolute/perl-code-tidyall/issues&gt;.</p> <h2>SOURCE</h2>
<p>The source code repository for Code-TidyAll can be found at &lt;https://github.com/houseabsolute/perl-code-tidyall&gt;.</p> <h2>AUTHORS</h2>
<ul> <li>Jonathan Swartz &lt;swartz@pobox.com&gt;</li> <li>Dave Rolsky &lt;autarch@urth.org&gt;</li>
</ul> <h2>COPYRIGHT AND LICENSE</h2>
<p>This software is copyright (c) 2011 - 2025 by Jonathan Swartz.</p>
<p>This is free software; you can redistribute it and/or modify it under the same terms as the Perl 5 programming language system itself.</p>
<p>The full text of the license can be found in the <i>LICENSE</i> file included with this distribution.</p>
