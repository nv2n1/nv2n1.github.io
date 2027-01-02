---
title: "Data::Sah::Normalize(3)"
name: "data-sah-normalize"
section: "3"
letter: "d"
url: "/docs/linux/man/3-data-sah-normalize/"
description: "Data::Sah::Normalize – Normalize Sah schema"
---

<p>Data::Sah::Normalize – Normalize Sah schema</p> <h2>VERSION</h2>
<p>This document describes version 0.051 of Data::Sah::Normalize (from Perl distribution Data-Sah-Normalize), released on 2021-07-29.</p> <h2>SYNOPSIS</h2>
<pre><code> use Data::Sah::Normalize qw(normalize_clset normalize_schema);
 my $nclset = normalize_clset({'!a'=&gt;1}); # -&gt; {a=&gt;1, 'a.op'=&gt;'not'}
 my $nsch   = normalize_schema("int");    # -&gt; ["int", {}]</code></pre><h2>DESCRIPTION</h2>
<p>This often-needed functionality is split from the main Data::Sah to keep it in a small and minimal-dependencies package.</p> <h2>CONTRIBUTOR</h2>
<p>Steven Haryanto &lt;sharyanto@cpan.org&gt;</p> <h2>FUNCTIONS</h2> <h3>normalize_clset($clset) =&gt; HASH</h3>
<p>Normalize a clause set (hash). Return a shallow copy of the original hash. Die on failure.</p>
<p>TODO: option to recursively normalize clause which contains sah clauses (e.g. &quot;of&quot;).</p> <h3>normalize_schema($sch) =&gt; ARRAY</h3>
<p>Normalize a Sah schema (scalar or array). Return an array. Produce a 2-level copy of schema, so it's safe to add/delete/modify the normalized schema's clause set, but clause set's values are still references to the original. Die on failure.</p>
<p>TODO: recursively normalize clause which contains sah clauses (e.g. &quot;of&quot;).</p> <h2>HOMEPAGE</h2>
<p>Please visit the project's homepage at &lt;https://metacpan.org/release/Data-Sah-Normalize&gt;.</p> <h2>SOURCE</h2>
<p>Source repository is at &lt;https://github.com/perlancar/perl-Data-Sah-Normalize&gt;.</p> <h2>BUGS</h2>
<p>Please report any bugs or feature requests on the bugtracker website &lt;https://rt.cpan.org/Public/Dist/Display.html?Name=Data-Sah-Normalize&gt;</p>
<p>When submitting a bug or request, please include a test-file or a patch to an existing test-file that illustrates the bug or desired feature.</p> <h2>SEE ALSO</h2>
<p>Sah, Data::Sah</p> <h2>AUTHOR</h2>
<p>perlancar &lt;perlancar@cpan.org&gt;</p> <h2>COPYRIGHT AND LICENSE</h2>
<p>This software is copyright (c) 2021, 2018, 2015, 2014 by perlancar@cpan.org.</p>
<p>This is free software; you can redistribute it and/or modify it under the same terms as the Perl 5 programming language system itself.</p>
