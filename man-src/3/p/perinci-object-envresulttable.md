---
title: "Perinci::Object::EnvResultTable(3)"
name: "perinci-object-envresulttable"
section: "3"
letter: "p"
url: "/docs/linux/man/3-perinci-object-envresulttable/"
description: "Perinci::Object::EnvResultTable – Represent enveloped result (table)"
---

<p>Perinci::Object::EnvResultTable – Represent enveloped result (table)</p> <h2>VERSION</h2>
<p>This document describes version 0.311 of Perinci::Object::EnvResultTable (from Perl distribution Perinci-Object), released on 2020-01-02.</p> <h2>SYNOPSIS</h2>
<pre><code> use Perinci::Object::EnvResultTable;
 sub myfunc {
     ...
     my $envres = Perinci::Object::EnvResultTable-&gt;new;
     # add fields
     $envres-&gt;add_field('foo');
     $envres-&gt;add_field('foo');
     # finally, return the result
     return $envres-&gt;as_struct;
 }</code></pre><h2>DESCRIPTION</h2>
<p>This class is a subclass of Perinci::Object::EnvResult and provides convenience methods when you want to return table data.</p> <h2>METHODS</h2> <h3>new($res) =&gt; OBJECT</h3>
<p>Create a new object from $res enveloped result array.</p> <h3>$envres-&gt;add_field($name, %attrs)</h3>
<p>Add a table field. This will create/push an entry to the &quot;table.fields&quot; result metadata array.</p> <h2>HOMEPAGE</h2>
<p>Please visit the project's homepage at &lt;https://metacpan.org/release/Perinci-Object&gt;.</p> <h2>SOURCE</h2>
<p>Source repository is at &lt;https://github.com/perlancar/perl-Perinci-Object&gt;.</p> <h2>BUGS</h2>
<p>Please report any bugs or feature requests on the bugtracker website &lt;https://github.com/perlancar/perl-Perinci-Object/issues&gt;</p>
<p>When submitting a bug or request, please include a test-file or a patch to an existing test-file that illustrates the bug or desired feature.</p> <h2>SEE ALSO</h2>
<p>Perinci::Object</p>
<p>Perinci::Object::EnvResult</p> <h2>AUTHOR</h2>
<p>perlancar &lt;perlancar@cpan.org&gt;</p> <h2>COPYRIGHT AND LICENSE</h2>
<p>This software is copyright (c) 2021, 2017, 2016, 2015, 2014, 2013, 2012, 2011 by perlancar@cpan.org.</p>
<p>This is free software; you can redistribute it and/or modify it under the same terms as the Perl 5 programming language system itself.</p>
