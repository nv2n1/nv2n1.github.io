---
title: "Data::OptList(3)"
name: "data-optlist"
section: "3"
letter: "d"
url: "/docs/linux/man/3-data-optlist/"
description: "Data::OptList – parse and validate simple name/value option pairs"
---

<p>Data::OptList – parse and validate simple name/value option pairs</p> <h2>VERSION</h2>
<p>version 0.114</p> <h2>SYNOPSIS</h2>
<pre><code>  use Data::OptList;
  my $options = Data::OptList::mkopt([
    qw(key1 key2 key3 key4),
    key5 =&gt; { ... },
    key6 =&gt; [ ... ],
    key7 =&gt; sub { ... },
    key8 =&gt; { ... },
    key8 =&gt; [ ... ],
  ]);</code></pre><p>...is the same thing, more or less, as:</p><pre><code>  my $options = [
    [ key1 =&gt; undef,        ],
    [ key2 =&gt; undef,        ],
    [ key3 =&gt; undef,        ],
    [ key4 =&gt; undef,        ],
    [ key5 =&gt; { ... },      ],
    [ key6 =&gt; [ ... ],      ],
    [ key7 =&gt; sub { ... },  ],
    [ key8 =&gt; { ... },      ],
    [ key8 =&gt; [ ... ],      ],
  ]);</code></pre><h2>DESCRIPTION</h2>
<p>Hashes are great for storing named data, but if you want more than one entry for a name, you have to use a list of pairs. Even then, this is really boring to write:</p>

<pre>  $values = [
    foo =&gt; undef,
    bar =&gt; undef,
    baz =&gt; undef,
    xyz =&gt; { ... },
  ];
</pre>
<p>Just look at all those undefs! Don't worry, we can get rid of those:</p>

<pre>  $values = [
    map { $_ =&gt; undef } qw(foo bar baz),
    xyz =&gt; { ... },
  ];
</pre>
<p>Aaaauuugh! We've saved a little typing, but now it requires thought to read, and thinking is even worse than typing... and it's got a bug! It looked right, didn't it? Well, the &quot;xyz =&gt; { ... }&quot; gets consumed by the map, and we don't get the data we wanted.</p>
<p>With Data::OptList, you can do this instead:</p>

<pre>  $values = Data::OptList::mkopt([
    qw(foo bar baz),
    xyz =&gt; { ... },
  ]);
</pre>
<p>This works by assuming that any defined scalar is a name and any reference following a name is its value.</p> <h2>PERL VERSION</h2>
<p>This library should run on perls released even a long time ago. It should work on any version of perl released in the last five years.</p>
<p>Although it may work on older versions of perl, no guarantee is made that the minimum required version will not be increased. The version may be increased for any reason, and there is no promise that patches will be accepted to lower the minimum required perl.</p> <h2>FUNCTIONS</h2> <h3>mkopt</h3>
<pre>  my $opt_list = Data::OptList::mkopt($input, \%arg);
</pre>
<p>Valid arguments are:</p>

<pre>  moniker        - a word used in errors to describe the opt list; encouraged
  require_unique - if true, no name may appear more than once
  must_be        - types to which opt list values are limited (described below)
  name_test      - a coderef used to test whether a value can be a name
                   (described below, but you probably don't want this)
</pre>
<p>This produces an array of arrays; the inner arrays are name/value pairs. Values will be either &quot;undef&quot; or a reference.</p>
<p>Positional parameters may be used for compatibility with the old &quot;mkopt&quot; interface:</p>

<pre>  my $opt_list = Data::OptList::mkopt($input, $moniker, $req_uni, $must_be);
</pre>
<p>Valid values for $input:</p>

<pre> undef    -&gt; []
 hashref  -&gt; [ [ key1 =&gt; value1 ] ... ] # non-ref values become undef
 arrayref -&gt; every name followed by a non-name becomes a pair: [ name =&gt; ref ]
             every name followed by undef becomes a pair: [ name =&gt; undef ]
             otherwise, it becomes [ name =&gt; undef ] like so:
             [ &quot;a&quot;, &quot;b&quot;, [ 1, 2 ] ] -&gt; [ [ a =&gt; undef ], [ b =&gt; [ 1, 2 ] ] ]
</pre>
<p>By default, a <i>name</i> is any defined non-reference. The &quot;name_test&quot; parameter can be a code ref that tests whether the argument passed it is a name or not. This should be used rarely. Interactions between &quot;require_unique&quot; and &quot;name_test&quot; are not yet particularly elegant, as &quot;require_unique&quot; just tests string equality. <b>This may change.</b></p>
<p>The &quot;must_be&quot; parameter is either a scalar or array of scalars; it defines what kind(s) of refs may be values. If an invalid value is found, an exception is thrown. If no value is passed for this argument, any reference is valid. If &quot;must_be&quot; specifies that values must be CODE, HASH, ARRAY, or SCALAR, then Params::Util is used to check whether the given value can provide that interface. Otherwise, it checks that the given value is an object of the kind.</p>
<p>In other words:</p>

<pre>  [ qw(SCALAR HASH Object::Known) ]
</pre>
<p>Means:</p>

<pre>  _SCALAR0($value) or _HASH($value) or _INSTANCE($value, 'Object::Known')
</pre> <h3>mkopt_hash</h3>
<pre>  my $opt_hash = Data::OptList::mkopt_hash($input, $moniker, $must_be);
</pre>
<p>Given valid &quot;mkopt&quot; input, this routine returns a reference to a hash. It will throw an exception if any name has more than one value.</p> <h2>EXPORTS</h2>
<p>Both &quot;mkopt&quot; and &quot;mkopt_hash&quot; may be exported on request.</p> <h2>AUTHOR</h2>
<p>Ricardo Signes &lt;cpan@semiotic.systems&gt;</p> <h2>CONTRIBUTORS</h2>
<ul> <li>Olivier Mengué &lt;dolmen@cpan.org&gt;</li> <li>Ricardo Signes &lt;rjbs@semiotic.systems&gt;</li>
</ul> <h2>COPYRIGHT AND LICENSE</h2>
<p>This software is copyright (c) 2006 by Ricardo Signes.</p>
<p>This is free software; you can redistribute it and/or modify it under the same terms as the Perl 5 programming language system itself.</p>
