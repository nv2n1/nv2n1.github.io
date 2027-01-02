---
title: "Path::IsDev::Role::NegativeHeuristic(3)"
name: "path-isdev-role-negativeheuristic"
section: "3"
letter: "p"
url: "/docs/linux/man/3-path-isdev-role-negativeheuristic/"
description: "Path::IsDev::Role::NegativeHeuristic – Base role for Negative Heuristic things."
---

<p>Path::IsDev::Role::NegativeHeuristic – Base role for Negative Heuristic things.</p> <h2>VERSION</h2>
<p>version 1.001003</p> <h2>ROLE REQUIRES</h2> <h3>&quot;excludes&quot;</h3>
<p>Implementing classes must provide this method.</p>

<pre>    return : 1 / undef
             1     -&gt; this path is not a development directory as far as this heuristic is concerned
             undef -&gt; this path is a development directory as far as this heuristic is concerned
    args : ( $class , $result_object )
        $class         -&gt; method will be invoked on packages, not objects
        $result_object -&gt; will be a Path::IsDev::Result
</pre>
<p>Additionally, consuming classes <b>should</b> set &quot;$result_object-&gt;result( undef )&quot; prior to returning true.</p>
<p>Composing roles <b>should</b> also invoke &quot;$result_object-&gt;add_reason( $self, $result_value, $descriptive_reason_for_result, \%contextinfo )&quot;.</p>
<p>See &quot;Path::IsDev::Result&quot; for details</p> <h2>METHODS</h2> <h3>&quot;name&quot;</h3>
<p>Returns the name to use in debugging.</p>
<p>By default, this is derived from the classes name with the &quot;PIDNH&quot; prefix removed:</p>

<pre>    Path::IsDev::NegativeHeuristic::IsDev::IgnoreFile-&gt;name()
    → &quot;- ::IsDev::IgnoreFile&quot;
</pre> <h3>&quot;heuristic_type&quot;</h3>
<p>Returns a description of the general heuristic type</p>

<pre>    negative heuristic
</pre> <h2>AUTHOR</h2>
<p>Kent Fredric &lt;kentnl@cpan.org&gt;</p> <h2>COPYRIGHT AND LICENSE</h2>
<p>This software is copyright (c) 2017 by Kent Fredric &lt;kentfredric@gmail.com&gt;.</p>
<p>This is free software; you can redistribute it and/or modify it under the same terms as the Perl 5 programming language system itself.</p>
