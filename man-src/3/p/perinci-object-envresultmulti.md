---
title: "Perinci::Object::EnvResultMulti(3)"
name: "perinci-object-envresultmulti"
section: "3"
letter: "p"
url: "/docs/linux/man/3-perinci-object-envresultmulti/"
description: "Perinci::Object::EnvResultMulti – Represent enveloped result (multistatus)"
---

<p>Perinci::Object::EnvResultMulti – Represent enveloped result (multistatus)</p> <h2>VERSION</h2>
<p>This document describes version 0.311 of Perinci::Object::EnvResultMulti (from Perl distribution Perinci-Object), released on 2020-01-02.</p> <h2>SYNOPSIS</h2>
<pre><code> use Perinci::Object::EnvResultMulti;
 use Data::Dump; # for dd()
 sub myfunc {
     ...
     # if unspecified, the default status will be [200, "Success/no items"]
     my $envres = Perinci::Object::EnvResultMulti-&gt;new;
     # then you can add result for each item
     $envres-&gt;add_result(200, "OK", {item_id=&gt;1});
     $envres-&gt;add_result(202, "OK", {item_id=&gt;2, note=&gt;"blah"});
     $envres-&gt;add_result(404, "Not found", {item_id=&gt;3});
     ...
     # if you add a success status, the overall status will still be 200
     # if you add a non-success staus, the overall status will be 207, or
     # the non-success status (if no success has been added)
     # finally, return the result
     return $envres-&gt;as_struct;
     # the result from the above will be: [207, "Partial success", undef,
     # {results =&gt; [
     #     {success=&gt;200, message=&gt;"OK", item_id=&gt;1},
     #     {success=&gt;201, message=&gt;"OK", item_id=&gt;2, note=&gt;"blah"},
     #     {success=&gt;404, message=&gt;"Not found", item_id=&gt;3},
     # ]}]
 } # myfunc</code></pre><p>To add a payload for each result:</p><pre><code> my $envres = Perinci::Object::EnvResultMulti-&gt;new;
 $envres-&gt;add_result(200, "OK", {item_id=&gt;1, payload=&gt;"a"});
 $envres-&gt;add_result(200, "OK", {item_id=&gt;2, payload=&gt;"b"});
 $envres-&gt;add_result(200, "OK", {item_id=&gt;3, payload=&gt;"c"});
 return $envres-&gt;as_struct;
 # =&gt; [200, "All success", ["a","b","c"], ...]</code></pre><h2>DESCRIPTION</h2>
<p>This class is a subclass of Perinci::Object::EnvResult and provides a convenience method when you want to use multistatus/detailed per-item results (specified in Rinci 1.1.63: &quot;results&quot; result metadata property). In this case, response status can be 200, 207, or non-success. As you add more per-item results, this class will set/update the overall response status for you.</p> <h2>METHODS</h2> <h3>new($res) =&gt; OBJECT</h3>
<p>Create a new object from $res enveloped result array. If $res is not specified, the default is &quot;[200, &quot;Success/no items&quot;]&quot;.</p> <h3>$envres-&gt;add_result($status, $message, \%extra)</h3>
<p>Add an item result.</p>
<p>Extra keys:</p>
<ul> <li>item_id</li> <li>payload <p>If you want to add a payload for this result. The final overall payload will be an array composed from this payload.</p> </li>
</ul> <h2>HOMEPAGE</h2>
<p>Please visit the project's homepage at &lt;https://metacpan.org/release/Perinci-Object&gt;.</p> <h2>SOURCE</h2>
<p>Source repository is at &lt;https://github.com/perlancar/perl-Perinci-Object&gt;.</p> <h2>BUGS</h2>
<p>Please report any bugs or feature requests on the bugtracker website &lt;https://github.com/perlancar/perl-Perinci-Object/issues&gt;</p>
<p>When submitting a bug or request, please include a test-file or a patch to an existing test-file that illustrates the bug or desired feature.</p> <h2>SEE ALSO</h2>
<p>Perinci::Object</p>
<p>Perinci::Object::EnvResult</p> <h2>AUTHOR</h2>
<p>perlancar &lt;perlancar@cpan.org&gt;</p> <h2>COPYRIGHT AND LICENSE</h2>
<p>This software is copyright (c) 2021, 2017, 2016, 2015, 2014, 2013, 2012, 2011 by perlancar@cpan.org.</p>
<p>This is free software; you can redistribute it and/or modify it under the same terms as the Perl 5 programming language system itself.</p>
