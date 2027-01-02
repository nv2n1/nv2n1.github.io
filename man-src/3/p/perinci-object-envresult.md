---
title: "Perinci::Object::EnvResult(3)"
name: "perinci-object-envresult"
section: "3"
letter: "p"
url: "/docs/linux/man/3-perinci-object-envresult/"
description: "Perinci::Object::EnvResult – Represent enveloped result"
---

<p>Perinci::Object::EnvResult – Represent enveloped result</p> <h2>VERSION</h2>
<p>This document describes version 0.311 of Perinci::Object::EnvResult (from Perl distribution Perinci-Object), released on 2020-01-02.</p> <h2>SYNOPSIS</h2>
<pre><code> use Perinci::Object::EnvResult;
 use Data::Dump; # for dd()
 my $envres = Perinci::Object::EnvResult-&gt;new([200, "OK", [1, 2, 3]]);
 dd $envres-&gt;is_success, # 1
    $envres-&gt;status,     # 200
    $envres-&gt;message,    # "OK"
    $envres-&gt;payload,    # [1, 2, 3]
    $envres-&gt;meta,       # undef
    $envres-&gt;as_struct;  # [200, "OK", [1, 2, 3]]
 # setting status, message, result, extra
 $envres-&gt;status(404);
 $envres-&gt;message('Not found');
 $envres-&gt;payload(undef);
 $envres-&gt;meta({errno=&gt;-100});
 # shortcut: create a new OK result ([200, "OK"] or [200, "OK", $payload])
 $envres = Perinci::Object::EnvResult-&gt;new_ok();
 $envres = Perinci::Object::EnvResult-&gt;new_ok(42);</code></pre><h2>DESCRIPTION</h2>
<p>This class provides an object-oriented interface for enveloped result (see Rinci::function for more details).</p> <h2>METHODS</h2> <h3>new($res) =&gt; OBJECT</h3>
<p>Create a new object from $res enveloped result array.</p> <h3>new_ok([ $actual_res ]) =&gt; OBJECT</h3>
<p>Shortcut for &quot;new([200,&quot;OK&quot;,$actual_res])&quot;, or just &quot;new([200,&quot;OK&quot;])&quot; if $actual_res is not specified.</p> <h3>$envres-&gt;status</h3>
<p>Get or set status (the 1st element).</p> <h3>$envres-&gt;message</h3>
<p>Get or set message (the 2nd element).</p> <h3>$envres-&gt;payload</h3>
<p>Get or set the actual payload (the 3rd element).</p> <h3>$envres-&gt;meta</h3>
<p>Get or set result metadata (the 4th element).</p> <h3>$envres-&gt;as_struct</h3>
<p>Return the represented data structure.</p> <h3>$envres-&gt;is_success</h3>
<p>True if status is between 200-299.</p> <h2>HOMEPAGE</h2>
<p>Please visit the project's homepage at &lt;https://metacpan.org/release/Perinci-Object&gt;.</p> <h2>SOURCE</h2>
<p>Source repository is at &lt;https://github.com/perlancar/perl-Perinci-Object&gt;.</p> <h2>BUGS</h2>
<p>Please report any bugs or feature requests on the bugtracker website &lt;https://github.com/perlancar/perl-Perinci-Object/issues&gt;</p>
<p>When submitting a bug or request, please include a test-file or a patch to an existing test-file that illustrates the bug or desired feature.</p> <h2>SEE ALSO</h2>
<p>Perinci::Object</p> <h2>AUTHOR</h2>
<p>perlancar &lt;perlancar@cpan.org&gt;</p> <h2>COPYRIGHT AND LICENSE</h2>
<p>This software is copyright (c) 2021, 2017, 2016, 2015, 2014, 2013, 2012, 2011 by perlancar@cpan.org.</p>
<p>This is free software; you can redistribute it and/or modify it under the same terms as the Perl 5 programming language system itself.</p>
