---
title: "Ref::Util(3)"
name: "ref-util"
section: "3"
letter: "r"
url: "/docs/linux/man/3-ref-util/"
description: "Ref::Util – Utility functions for checking references"
---

<p>Ref::Util – Utility functions for checking references</p> <h2>VERSION</h2>
<p>version 0.204</p> <h2>SYNOPSIS</h2>
<pre><code>    use Ref::Util qw( is_plain_arrayref is_plain_hashref );
    if ( is_plain_arrayref( $something ) ) {
        print for @{ $something };
    } elsif ( is_plain_hashref( $something ) ) {
        print for sort values %{ $something };
    }</code></pre><h2>DESCRIPTION</h2>
<p>Ref::Util introduces several functions to help identify references in a <b>smarter</b> (and usually faster) way. In short:</p>

<pre>    # conventional approach             # with Ref::Util
    ref( $foo ) eq 'ARRAY'              is_plain_arrayref( $foo )
    use Scalar::Util qw( reftype );
    reftype( $foo ) eq 'ARRAY'          is_arrayref( $foo )
</pre>
<p>The difference:</p>
<ul> <li>No comparison against a string constant <p>When you call &quot;ref&quot;, you stringify the reference and then compare it to some string constant (like &quot;ARRAY&quot; or &quot;HASH&quot;). Not just awkward, it's brittle since you can mispell the string.</p> <p>If you use Scalar::Util's &quot;reftype&quot;, you still compare it as a string:</p>  <pre>    if ( reftype($foo) eq 'ARRAY' ) { ... }
    </pre> </li> <li>Supports blessed variables <p><b>Note:</b> In future versions, the idea is to make the default functions use the <b>plain</b> variation, which means explicitly non-blessed references.</p> <p>If you want to explicitly check for <b>blessed</b> references, you should use the &quot;is_blessed_*&quot; functions. There will be an &quot;is_any_*&quot; variation which will act like the current main functions - not caring whether it's blessed or not.</p> <p>When calling &quot;ref&quot;, you receive either the reference type (<b>SCALAR</b>, <b>ARRAY</b>, <b>HASH</b>, etc.) or the package it's blessed into.</p> <p>When calling &quot;is_arrayref&quot; (et. al.), you check the variable flags, so even if it's blessed, you know what type of variable is blessed.</p>  <pre>    my $foo = bless {}, 'PKG';
    ref($foo) eq 'HASH'; # fails
    use Ref::Util 'is_hashref';
    my $foo = bless {}, 'PKG';
    is_hashref($foo); # works
    </pre> <p>On the other hand, in some situations it might be better to specifically exclude blessed references. The rationale for that might be that merely because some object happens to be implemented using a hash doesn't mean it's necessarily correct to treat it as a hash. For these situations, you can use &quot;is_plain_hashref&quot; and friends, which have the same performance benefits as &quot;is_hashref&quot;.</p> <p>There is also a family of functions with names like &quot;is_blessed_hashref&quot;; these return true for blessed object instances that are implemented using the relevant underlying type.</p> </li> <li>Supports tied variables and magic <p>Tied variables (used in Readonly, for example) are supported.</p>  <pre>    use Ref::Util qw&lt;is_plain_hashref&gt;;
    use Readonly;
    Readonly::Scalar my $rh2 =&gt; { a =&gt; { b =&gt; 2 } };
    is_plain_hashref($rh2); # success
    </pre> <p>Ref::Util added support for this in 0.100. Prior to this version the test would fail.</p> </li> <li>Ignores overloading <p>These functions ignore overloaded operators and simply check the variable type. Overloading will likely not ever be supported, since I deem it problematic and confusing.</p> <p>Overloading makes your variables opaque containers and hides away <b>what</b> they are and instead require you to figure out <b>how</b> to use them. This leads to code that has to test different abilities (in &quot;eval&quot;, so it doesn't crash) and to interfaces that get around what a person thought you would do with a variable. This would have been alright, except there is no clear way of introspecting it.</p> </li> <li>Ignores subtle types: <p>The following types, provided by Scalar::Util's &quot;reftype&quot;, are not supported:</p> </li>
</ul> <ul> <li>&quot;VSTRING&quot; <p>This is a &quot;PVMG&quot; (&quot;normal&quot; variable) with a flag set for VSTRINGs. Since this is not a reference, it is not supported.</p> </li> <li>&quot;LVALUE&quot; <p>A variable that delegates to another scalar. Since this is not a reference, it is not supported.</p> </li> <li>&quot;INVLIST&quot; <p>I couldn't find documentation for this type.</p> </li>
</ul> <p>Support might be added, if a good reason arises.</p> <dl> 
<dt>•</dt> 
<dd>Usually fast <p>When possible, Ref::Util uses Ref::Util::XS as its implementation. (If you don't have a C compiler available, it uses a pure Perl fallback that has all the other advantages of Ref::Util, but isn't as fast.)</p> <p>In fact, Ref::Util::XS has two alternative implementations available internally, depending on the features supported by the version of Perl you're using. For Perls that supports custom OPs, we actually add an OP (which is faster); for other Perls, the implementation that simply calls an XS function (which is still faster than the pure-Perl equivalent).</p> <p>See below for benchmark results.</p> </dd>
</dl> <h2>EXPORT</h2>
<p>Nothing is exported by default. You can ask for specific subroutines (described below) or ask for all subroutines at once:</p>

<pre>    use Ref::Util qw&lt;is_scalarref is_arrayref is_hashref ...&gt;;
    # or
    use Ref::Util ':all';
</pre> <h2>SUBROUTINES</h2> <h3>is_ref($ref)</h3>
<p>Check for a reference to anything.</p>

<pre>    is_ref([]);
</pre> <h3>is_scalarref($ref)</h3>
<p>Check for a scalar reference.</p>

<pre>    is_scalarref(\&quot;hello&quot;);
    is_scalarref(\30);
    is_scalarref(\$value);
</pre>
<p>Note that, even though a reference is itself a type of scalar value, a reference to another reference is not treated as a scalar reference:</p>

<pre>    !is_scalarref(\\1);
</pre>
<p>The rationale for this is two-fold. First, callers that want to decide how to handle inputs based on their reference type will usually want to treat a ref-ref and a scalar-ref differently. Secondly, this more closely matches the behavior of the &quot;ref&quot; built-in and of &quot;reftype&quot; in Scalar::Util, which report a ref-ref as &quot;REF&quot; rather than &quot;SCALAR&quot;.</p> <h3>is_arrayref($ref)</h3>
<p>Check for an array reference.</p>

<pre>    is_arrayref([]);
</pre> <h3>is_hashref($ref)</h3>
<p>Check for a hash reference.</p>

<pre>    is_hashref({});
</pre> <h3>is_coderef($ref)</h3>
<p>Check for a code reference.</p>

<pre>    is_coderef( sub {} );
</pre> <h3>is_regexpref($ref)</h3>
<p>Check for a regular expression (regex, regexp) reference.</p>

<pre>    is_regexpref( qr// );
</pre> <h3>is_globref($ref)</h3>
<p>Check for a glob reference.</p>

<pre>    is_globref( \*STDIN );
</pre> <h3>is_formatref($ref)</h3>
<p>Check for a format reference.</p>

<pre>    # set up format in STDOUT
    format STDOUT =
    .
    # now we can test it
    is_formatref( *main::STDOUT{'FORMAT'} );
</pre>
<p>This function is not available in Perl 5.6 and will trigger a &quot;croak()&quot;.</p> <h3>is_ioref($ref)</h3>
<p>Check for an IO reference.</p>

<pre>    is_ioref( *STDOUT{IO} );
</pre> <h3>is_refref($ref)</h3>
<p>Check for a reference to a reference.</p>

<pre>    is_refref( \[] ); # reference to array reference
</pre> <h3>is_plain_scalarref($ref)</h3>
<p>Check for an unblessed scalar reference.</p>

<pre>    is_plain_scalarref(\&quot;hello&quot;);
    is_plain_scalarref(\30);
    is_plain_scalarref(\$value);
</pre> <h3>is_plain_ref($ref)</h3>
<p>Check for an unblessed reference to anything.</p>

<pre>    is_plain_ref([]);
</pre> <h3>is_plain_arrayref($ref)</h3>
<p>Check for an unblessed array reference.</p>

<pre>    is_plain_arrayref([]);
</pre> <h3>is_plain_hashref($ref)</h3>
<p>Check for an unblessed hash reference.</p>

<pre>    is_plain_hashref({});
</pre> <h3>is_plain_coderef($ref)</h3>
<p>Check for an unblessed code reference.</p>

<pre>    is_plain_coderef( sub {} );
</pre> <h3>is_plain_globref($ref)</h3>
<p>Check for an unblessed glob reference.</p>

<pre>    is_plain_globref( \*STDIN );
</pre> <h3>is_plain_formatref($ref)</h3>
<p>Check for an unblessed format reference.</p>

<pre>    # set up format in STDOUT
    format STDOUT =
    .
    # now we can test it
    is_plain_formatref(bless *main::STDOUT{'FORMAT'} );
</pre> <h3>is_plain_refref($ref)</h3>
<p>Check for an unblessed reference to a reference.</p>

<pre>    is_plain_refref( \[] ); # reference to array reference
</pre> <h3>is_blessed_scalarref($ref)</h3>
<p>Check for a blessed scalar reference.</p>

<pre>    is_blessed_scalarref(bless \$value);
</pre> <h3>is_blessed_ref($ref)</h3>
<p>Check for a blessed reference to anything.</p>

<pre>    is_blessed_ref(bless [], $class);
</pre> <h3>is_blessed_arrayref($ref)</h3>
<p>Check for a blessed array reference.</p>

<pre>    is_blessed_arrayref(bless [], $class);
</pre> <h3>is_blessed_hashref($ref)</h3>
<p>Check for a blessed hash reference.</p>

<pre>    is_blessed_hashref(bless {}, $class);
</pre> <h3>is_blessed_coderef($ref)</h3>
<p>Check for a blessed code reference.</p>

<pre>    is_blessed_coderef( bless sub {}, $class );
</pre> <h3>is_blessed_globref($ref)</h3>
<p>Check for a blessed glob reference.</p>

<pre>    is_blessed_globref( bless \*STDIN, $class );
</pre> <h3>is_blessed_formatref($ref)</h3>
<p>Check for a blessed format reference.</p>

<pre>    # set up format for FH
    format FH =
    .
    # now we can test it
    is_blessed_formatref(bless *FH{'FORMAT'}, $class );
</pre> <h3>is_blessed_refref($ref)</h3>
<p>Check for a blessed reference to a reference.</p>

<pre>    is_blessed_refref( bless \[], $class ); # reference to array reference
</pre> <h2>BENCHMARKS</h2>
<p>Here is a benchmark comparing similar checks.</p>

<pre>    my $bench = Dumbbench-&gt;new(
        target_rel_precision =&gt; 0.005,
        initial_runs         =&gt; 20,
    );
    my $amount = 1e7;
    my $ref    = [];
    $bench-&gt;add_instances(
        Dumbbench::Instance::PerlSub-&gt;new(
            name =&gt; 'Ref::Util::is_plain_arrayref (CustomOP)',
            code =&gt; sub {
                Ref::Util::is_plain_arrayref($ref) for ( 1 .. $amount )
            },
        ),
        Dumbbench::Instance::PerlSub-&gt;new(
            name =&gt; 'ref(), reftype(), !blessed()',
            code =&gt; sub {
                ref $ref
                    &amp;&amp; Scalar::Util::reftype($ref) eq 'ARRAY'
                    &amp;&amp; !Scalar::Util::blessed($ref)
                    for ( 1 .. $amount );
            },
        ),
        Dumbbench::Instance::PerlSub-&gt;new(
            name =&gt; 'ref()',
            code =&gt; sub { ref($ref) eq 'ARRAY' for ( 1 .. $amount ) },
        ),
        Dumbbench::Instance::PerlSub-&gt;new(
            name =&gt; 'Data::Util::is_array_ref',
            code =&gt; sub { is_array_ref($ref) for ( 1 .. $amount ) },
        ),
    );
</pre>
<p>The results:</p>

<pre>    ref():                                   5.335e+00 +/- 1.8e-02 (0.3%)
    ref(), reftype(), !blessed():            1.5545e+01 +/- 3.1e-02 (0.2%)
    Ref::Util::is_plain_arrayref (CustomOP): 2.7951e+00 +/- 6.2e-03 (0.2%)
    Data::Util::is_array_ref:                5.9074e+00 +/- 7.5e-03 (0.1%)
</pre>
<p>(Rounded run time per iteration)</p>
<p>A benchmark against Data::Util:</p>

<pre>    Ref::Util::is_plain_arrayref: 3.47157e-01 +/- 6.8e-05 (0.0%)
    Data::Util::is_array_ref:     6.7562e-01 +/- 7.5e-04 (0.1%)
</pre> <h2>SEE ALSO</h2>
<ul> <li>Params::Classify</li> <li>Scalar::Util</li> <li>Data::Util</li>
</ul> <h2>THANKS</h2>
<p>The following people have been invaluable in their feedback and support.</p>
<ul> <li>Yves Orton</li> <li>Steffen Müller</li> <li>Jarkko Hietaniemi</li> <li>Mattia Barbon</li> <li>Zefram</li> <li>Tony Cook</li> <li>Sergey Aleynikov</li>
</ul> <h2>AUTHORS</h2>
<ul> <li>Aaron Crane</li> <li>Vikentiy Fesunov</li> <li>Sawyer X</li> <li>Gonzalo Diethelm</li> <li>p5pclub</li>
</ul> <h2>LICENSE</h2>
<p>This software is made available under the MIT Licence as stated in the accompanying LICENSE file.</p> <h2>AUTHORS</h2>
<ul> <li>Sawyer X &lt;xsawyerx@cpan.org&gt;</li> <li>Aaron Crane &lt;arc@cpan.org&gt;</li> <li>Vikenty Fesunov &lt;vyf@cpan.org&gt;</li> <li>Gonzalo Diethelm &lt;gonzus@cpan.org&gt;</li> <li>Karen Etheridge &lt;ether@cpan.org&gt;</li>
</ul> <h2>COPYRIGHT AND LICENSE</h2>
<p>This software is Copyright (c) 2017 by Sawyer X.</p>
<p>This is free software, licensed under:</p>

<pre>  The MIT (X11) License
</pre>
