---
title: "Perinci::Object(3)"
name: "perinci-object"
section: "3"
letter: "p"
url: "/docs/linux/man/3-perinci-object/"
description: "Perinci::Object – Object-oriented interface for Rinci metadata"
---

<p>Perinci::Object – Object-oriented interface for Rinci metadata</p> <h2>VERSION</h2>
<p>This document describes version 0.311 of Perinci::Object (from Perl distribution Perinci-Object), released on 2020-01-02.</p> <h2>SYNOPSIS</h2>
<pre><code> use Perinci::Object; # automatically exports risub(), rivar(), ripkg(),
                      # envres(), envresmulti(), envrestable(), riresmeta()
 use Data::Dump; # for dd()
 # OO interface to function metadata.
 my $risub = risub {
     v =&gt; 1.1,
     summary =&gt; 'Calculate foo and bar',
     "summary.alt.lang.id_ID" =&gt; 'Menghitung foo dan bar',
     args =&gt; { a1 =&gt; { schema =&gt; 'int*' }, a2 =&gt; { schema =&gt; 'str' } },
     features =&gt; { pure=&gt;1 },
 };
 dd $risub-&gt;type,                                 # "function"
    $risub-&gt;v,                                    # 1.1
    $risub-&gt;arg('a1'),                            # { schema=&gt;'int*' }
    $risub-&gt;arg('a3'),                            # undef
    $risub-&gt;feature('pure'),                      # 1
    $risub-&gt;feature('foo'),                       # undef
    $risub-&gt;langprop('summary'),                  # 'Calculate foo and bar'
    $risub-&gt;langprop({lang=&gt;'id_ID'}, 'summary'), # 'Menghitung foo dan bar'
 # setting arg and property
 $risub-&gt;arg('a3', 'array');  # will actually fail for 1.0 metadata
 $risub-&gt;feature('foo', 2);   # ditto
 # OO interface to variable metadata
 my $rivar = rivar { ... };
 # OO interface to package metadata
 my $ripkg = ripkg { ... };
 # OO interface to enveloped result
 my $envres = envres [200, "OK", [1, 2, 3]];
 dd $envres-&gt;is_success, # 1
    $envres-&gt;status,     # 200
    $envres-&gt;message,    # "OK"
    $envres-&gt;result,     # [1, 2, 3]
    $envres-&gt;meta;       # undef
 # setting status, message, result, extra
 $envres-&gt;status(404);
 $envres-&gt;message('Not found');
 $envres-&gt;result(undef);
 $envres-&gt;meta({errno=&gt;-100});
 # OO interface to function/method result metadata
 my $riresmeta = riresmeta { ... };
 # an example of using envresmulti()
 sub myfunc {
     ...
     my $envres = envresmulti();
     # add result for each item
     $envres-&gt;add_result(200, "OK", {item_id=&gt;1, payload=&gt;"a"});
     $envres-&gt;add_result(202, "OK", {item_id=&gt;2, note=&gt;"blah", payload=&gt;"b"});
     $envres-&gt;add_result(404, "Not found", {item_id=&gt;3});
     ...
     # finally, return the result
     return $envres-&gt;as_struct;
 }
 # an example of using envrestable()
 sub myfunc {
     ...
     my $envres = envrestable();
     $envres-&gt;add_field('foo');
     $envres-&gt;add_field('bar');
     ...
     return $envres-&gt;as_struct;
 }</code></pre><h2>DESCRIPTION</h2>
<p>Rinci works using pure data structures, but sometimes it's convenient to have an object-oriented interface (wrapper) for those data. This module provides just that.</p> <h2>FUNCTIONS</h2> <h3>rimeta $meta =&gt; OBJECT</h3>
<p>Exported by default. A shortcut for Perinci::Object::Metadata-&gt;new($meta).</p> <h3>risub $meta =&gt; OBJECT</h3>
<p>Exported by default. A shortcut for Perinci::Object::Function-&gt;new($meta).</p> <h3>rivar $meta =&gt; OBJECT</h3>
<p>Exported by default. A shortcut for Perinci::Object::Variable-&gt;new($meta).</p> <h3>ripkg $meta =&gt; OBJECT</h3>
<p>Exported by default. A shortcut for Perinci::Object::Package-&gt;new($meta).</p> <h3>envres $res =&gt; OBJECT</h3>
<p>Exported by default. A shortcut for Perinci::Object::EnvResult-&gt;new($res).</p> <h3>envresmulti $res =&gt; OBJECT</h3>
<p>Exported by default. A shortcut for Perinci::Object::EnvResultMulti-&gt;new($res).</p> <h3>envrestable $res =&gt; OBJECT</h3>
<p>Exported by default. A shortcut for Perinci::Object::EnvResultTable-&gt;new($res).</p> <h3>riresmeta $resmeta =&gt; OBJECT</h3>
<p>Exported by default. A shortcut for Perinci::Object::ResMeta-&gt;new($res).</p> <h2>HOMEPAGE</h2>
<p>Please visit the project's homepage at &lt;https://metacpan.org/release/Perinci-Object&gt;.</p> <h2>SOURCE</h2>
<p>Source repository is at &lt;https://github.com/perlancar/perl-Perinci-Object&gt;.</p> <h2>BUGS</h2>
<p>Please report any bugs or feature requests on the bugtracker website &lt;https://github.com/perlancar/perl-Perinci-Object/issues&gt;</p>
<p>When submitting a bug or request, please include a test-file or a patch to an existing test-file that illustrates the bug or desired feature.</p> <h2>SEE ALSO</h2>
<p>Rinci</p> <h2>AUTHOR</h2>
<p>perlancar &lt;perlancar@cpan.org&gt;</p> <h2>COPYRIGHT AND LICENSE</h2>
<p>This software is copyright (c) 2021, 2017, 2016, 2015, 2014, 2013, 2012, 2011 by perlancar@cpan.org.</p>
<p>This is free software; you can redistribute it and/or modify it under the same terms as the Perl 5 programming language system itself.</p>
