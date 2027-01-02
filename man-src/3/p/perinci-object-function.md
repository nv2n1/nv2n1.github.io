---
title: "Perinci::Object::Function(3)"
name: "perinci-object-function"
section: "3"
letter: "p"
url: "/docs/linux/man/3-perinci-object-function/"
description: "Perinci::Object::Function – Represent function metadata"
---

<p>Perinci::Object::Function – Represent function metadata</p> <h2>VERSION</h2>
<p>This document describes version 0.311 of Perinci::Object::Function (from Perl distribution Perinci-Object), released on 2020-01-02.</p> <h2>SYNOPSIS</h2>
<pre><code> use Perinci::Object;
 $SPEC{foo} = {
     v        =&gt; 1.1,
     args     =&gt; { b =&gt; {schema=&gt;'int', req=&gt;0} },
     features =&gt; {idempotent=&gt;1},
 };
 my $risub = risub $SPEC{foo};
 print $risub-&gt;feature('idempotent'), # 1
       $risub-&gt;arg('b')-&gt;{req},       # 0
       $risub-&gt;arg('a');              # undef</code></pre><h2>DESCRIPTION</h2>
<p>This class provides an object-oriented interface for function metadata.</p> <h2>METHODS</h2> <h3>new($meta) =&gt; OBJECT</h3>
<p>Create a new object from $meta. If $meta is undef, creates an empty metadata.</p> <h3>$risub-&gt;type =&gt; str</h3>
<p>Will return &quot;function&quot;.</p> <h3>$risub-&gt;features =&gt; HASH</h3>
<p>Return the &quot;features&quot; property.</p> <h3>$risub-&gt;feature(NAME[, VALUE])</h3>
<p>Get or set named feature (<b>features</b> property in metadata). If a feature doesn't exist, undef will be returned.</p> <h3>$risub-&gt;can_dry_run =&gt; BOOL</h3>
<p>Check whether function can do dry run, either from the &quot;dry_run&quot; feature, or from the &quot;tx&quot; feature. (Transaction can be used to emulate dry run, by calling the function with &quot;-tx_action =&gt; 'check_state'&quot; only.)</p> <h3>$risub-&gt;default_dry_run =&gt; BOOL</h3>
<p>Starting from Rinci 1.1.83, the &quot;dry_run&quot; feature property can be a hash instead of a bool, and can contain this pair &quot;default=&gt;1&quot; to specify that dry-run mode should be the default operation (e.g. for safety).</p> <h3>$risub-&gt;arg(NAME[, VALUE])</h3>
<p>Get or set argument (<b>args</b> property in metadata). If an argument doesn't exist, undef will be returned.</p> <h2>HOMEPAGE</h2>
<p>Please visit the project's homepage at &lt;https://metacpan.org/release/Perinci-Object&gt;.</p> <h2>SOURCE</h2>
<p>Source repository is at &lt;https://github.com/perlancar/perl-Perinci-Object&gt;.</p> <h2>BUGS</h2>
<p>Please report any bugs or feature requests on the bugtracker website &lt;https://github.com/perlancar/perl-Perinci-Object/issues&gt;</p>
<p>When submitting a bug or request, please include a test-file or a patch to an existing test-file that illustrates the bug or desired feature.</p> <h2>SEE ALSO</h2>
<p>Perinci::Object</p> <h2>AUTHOR</h2>
<p>perlancar &lt;perlancar@cpan.org&gt;</p> <h2>COPYRIGHT AND LICENSE</h2>
<p>This software is copyright (c) 2021, 2017, 2016, 2015, 2014, 2013, 2012, 2011 by perlancar@cpan.org.</p>
<p>This is free software; you can redistribute it and/or modify it under the same terms as the Perl 5 programming language system itself.</p>
