---
title: "Carp::Assert::More(3)"
name: "carp-assert-more"
section: "3"
letter: "c"
url: "/docs/linux/man/3-carp-assert-more/"
description: "Carp::Assert::More – Convenience assertions for common situations"
---

<p>Carp::Assert::More – Convenience assertions for common situations</p> <h2>VERSION</h2>
<p>Version 2.9.0</p> <h2>SYNOPSIS</h2>
<p>A set of convenience functions for common assertions.</p><pre><code>    use Carp::Assert::More;
    my $obj = My::Object;
    assert_isa( $obj, 'My::Object', 'Got back a correct object' );</code></pre><h2>DESCRIPTION</h2>
<p>Carp::Assert::More is a convenient set of assertions to make the habit of writing assertions even easier.</p>
<p>Everything in here is effectively syntactic sugar. There's no technical difference between calling one of these functions:</p>

<pre>    assert_datetime( $foo );
    assert_isa( $foo, 'DateTime' );
</pre>
<p>that are provided by Carp::Assert::More and calling these assertions from Carp::Assert</p>

<pre>    assert( defined $foo );
    assert( ref($foo) eq 'DateTime' );
</pre>
<p>My intent here is to make common assertions easy so that we as programmers have no excuse to not use them.</p> <h2>SIMPLE ASSERTIONS</h2> <h3>assert( $condition [, $name] )</h3>
<p>Asserts that $condition is a true value. This is the same as &quot;assert&quot; in &quot;Carp::Assert&quot;, provided as a convenience.</p> <h3>assert_is( $string, $match [,$name] )</h3>
<p>Asserts that <i>$string</i><i></i> is the same string value as <i></i><i>$match</i><i></i>.</p>
<p>&quot;undef&quot; is not converted to an empty string. If both strings are &quot;undef&quot;, they match. If only one string is &quot;undef&quot;, they don't match.</p> <h3>assert_isnt( $string, $unmatch [,$name] )</h3>
<p>Asserts that <i>$string</i><i></i> does NOT have the same string value as <i></i><i>$unmatch</i><i></i>.</p>
<p>&quot;undef&quot; is not converted to an empty string.</p> <h3>assert_cmp( $x, $op, $y [,$name] )</h3>
<p>Asserts that the relation &quot;$x $op $y&quot; is true. It lets you know why the comparsison failed, rather than simply that it did fail, by giving better diagnostics than a plain assert(), as well as showing the operands in the stacktrace.</p>
<p>Plain assert():</p>

<pre>    assert( $nitems &lt;= 10, 'Ten items or fewer in the express lane' );
    Assertion (Ten items or fewer in the express lane) failed!
    Carp::Assert::assert(&quot;&quot;, &quot;Ten items or fewer in the express lane&quot;) called at foo.pl line 12
</pre>
<p>With assert_cmp():</p>

<pre>    assert_cmp( $nitems, '&lt;=', 10, 'Ten items or fewer in the express lane' );
    Assertion (Ten items or fewer in the express lane) failed!
    Failed: 14 &lt;= 10
    Carp::Assert::More::assert_cmp(14, &quot;&lt;=&quot;, 10, &quot;Ten items or fewer in the express lane&quot;) called at foo.pl line 11
</pre>
<p>The following operators are supported:</p>
<ul> <li>== numeric equal</li> <li>!= numeric not equal</li> <li>&gt; numeric greater than</li> <li>&gt;= numeric greater than or equal</li> <li>&lt; numeric less than</li> <li>&lt;= numeric less than or equal</li> <li>lt string less than</li> <li>le string less than or equal</li> <li>gt string less than</li> <li>ge string less than or equal</li>
</ul>
<p>There is no support for &quot;eq&quot; or &quot;ne&quot; because those already have &quot;assert_is&quot; and &quot;assert_isnt&quot;, respectively.</p>
<p>If either $x or $y is undef, the assertion will fail.</p>
<p>If the operator is numeric, and $x or $y are not numbers, the assertion will fail.</p> <h3>assert_like( $string, qr/regex/ [,$name] )</h3>
<p>Asserts that <i>$string</i><i></i> matches <i>qr/regex/</i>.</p>
<p>The assertion fails either the string or the regex are undef.</p> <h3>assert_unlike( $string, qr/regex/ [,$name] )</h3>
<p>Asserts that <i>$string</i><i></i> matches <i>qr/regex/</i>.</p>
<p>The assertion fails if the regex is undef.</p> <h3>assert_defined( $this [, $name] )</h3>
<p>Asserts that <i>$this</i><i></i> is defined.</p> <h3>assert_undefined( $this [, $name] )</h3>
<p>Asserts that <i>$this</i><i></i> is not defined.</p> <h3>assert_nonblank( $this [, $name] )</h3>
<p>Asserts that <i>$this</i><i></i> is not a reference and is not an empty string.</p> <h2>BOOLEAN ASSERTIONS</h2>
<p>These boolean assertions help make diagnostics more useful.</p>
<p>If you use &quot;assert&quot; with a boolean condition:</p>

<pre>    assert( $x &amp;&amp; $y, 'Both X and Y should be true' );
</pre>
<p>you can't tell why it failed:</p>

<pre>    Assertion (Both X and Y should be true) failed!
     at .../Carp/Assert/More.pm line 123
            Carp::Assert::More::assert(undef, 'Both X and Y should be true') called at foo.pl line 16
</pre>
<p>But if you use &quot;assert_and&quot;:</p>

<pre>    assert_and( $x, $y, 'Both X and Y should be true' );
</pre>
<p>the stacktrace tells you which half of the expression failed.</p>

<pre>    Assertion (Both X and Y should be true) failed!
     at .../Carp/Assert/More.pm line 123
            Carp::Assert::More::assert_and('thing', undef, 'Both X and Y should be true') called at foo.pl line 16
</pre> <h3>assert_and( $x, $y [, $name] )</h3>
<p>Asserts that both $x and $y are true.</p> <h3>assert_or( $x, $y [, $name] )</h3>
<p>Asserts that at least one of $x or $y are true.</p> <h3>assert_xor( $x, $y [, $name] )</h3>
<p>Asserts that $x is true, or $y is true, but not both.</p> <h2>NUMERIC ASSERTIONS</h2> <h3>assert_numeric( $n [, $name] )</h3>
<p>Asserts that $n looks like a number, according to &quot;Scalar::Util::looks_like_number&quot;. &quot;undef&quot; will always fail.</p> <h3>assert_integer( $this [, $name ] )</h3>
<p>Asserts that <i>$this</i><i></i> is an integer, which may be zero or negative.</p>

<pre>    assert_integer( 0 );      # pass
    assert_integer( 14 );     # pass
    assert_integer( -14 );    # pass
    assert_integer( '14.' );  # FAIL
</pre> <h3>assert_nonzero( $this [, $name ] )</h3>
<p>Asserts that the numeric value of <i>$this</i><i></i> is defined and is not zero.</p>

<pre>    assert_nonzero( 0 );    # FAIL
    assert_nonzero( -14 );  # pass
    assert_nonzero( '14.' );  # pass
</pre> <h3>assert_positive( $this [, $name ] )</h3>
<p>Asserts that <i>$this</i><i></i> is defined, numeric and greater than zero.</p>

<pre>    assert_positive( 0 );    # FAIL
    assert_positive( -14 );  # FAIL
    assert_positive( '14.' );  # pass
</pre> <h3>assert_nonnegative( $this [, $name ] )</h3>
<p>Asserts that <i>$this</i><i></i> is defined, numeric and greater than or equal to zero.</p>

<pre>    assert_nonnegative( 0 );      # pass
    assert_nonnegative( -14 );    # FAIL
    assert_nonnegative( '14.' );  # pass
    assert_nonnegative( 'dog' );  # pass
</pre> <h3>assert_negative( $this [, $name ] )</h3>
<p>Asserts that the numeric value of <i>$this</i><i></i> is defined and less than zero.</p>

<pre>    assert_negative( 0 );       # FAIL
    assert_negative( -14 );     # pass
    assert_negative( '14.' );   # FAIL
</pre> <h3>assert_nonzero_integer( $this [, $name ] )</h3>
<p>Asserts that the numeric value of <i>$this</i><i></i> is defined, an integer, and not zero.</p>

<pre>    assert_nonzero_integer( 0 );      # FAIL
    assert_nonzero_integer( -14 );    # pass
    assert_nonzero_integer( '14.' );  # FAIL
</pre> <h3>assert_positive_integer( $this [, $name ] )</h3>
<p>Asserts that the numeric value of <i>$this</i><i></i> is defined, an integer and greater than zero.</p>

<pre>    assert_positive_integer( 0 );     # FAIL
    assert_positive_integer( -14 );   # FAIL
    assert_positive_integer( '14.' ); # FAIL
    assert_positive_integer( '14' );  # pass
</pre> <h3>assert_nonnegative_integer( $this [, $name ] )</h3>
<p>Asserts that the numeric value of <i>$this</i><i></i> is defined, an integer, and not less than zero.</p>

<pre>    assert_nonnegative_integer( 0 );      # pass
    assert_nonnegative_integer( -14 );    # FAIL
    assert_nonnegative_integer( '14.' );  # FAIL
</pre> <h3>assert_negative_integer( $this [, $name ] )</h3>
<p>Asserts that the numeric value of <i>$this</i><i></i> is defined, an integer, and less than zero.</p>

<pre>    assert_negative_integer( 0 );      # FAIL
    assert_negative_integer( -14 );    # pass
    assert_negative_integer( '14.' );  # FAIL
</pre> <h3>assert_numeric_between( $n, $lo, $hi [, $name ] )</h3>
<p>Asserts that the value of <i>$this</i><i></i> is defined, numeric and between $lo and $hi, inclusive.</p>

<pre>    assert_numeric_between( 15, 10, 100 );  # pass
    assert_numeric_between( 10, 15, 100 );  # FAIL
    assert_numeric_between( 3.14, 1, 10 );  # pass
</pre> <h3>assert_integer_between( $n, $lo, $hi [, $name ] )</h3>
<p>Asserts that the value of <i>$this</i><i></i> is defined, an integer, and between $lo and $hi, inclusive.</p>

<pre>    assert_integer_between( 15, 10, 100 );  # pass
    assert_integer_between( 10, 15, 100 );  # FAIL
    assert_integer_between( 3.14, 1, 10 );  # FAIL
</pre> <h2>REFERENCE ASSERTIONS</h2> <h3>assert_isa( $this, $type [, $name ] )</h3>
<p>Asserts that <i>$this</i><i></i> is an object of type <i></i><i>$type</i><i></i>.</p> <h3>assert_isa_in( $obj, \@types [, $description] )</h3>
<p>Assert that the blessed $obj isa one of the types in &quot;\@types&quot;.</p>

<pre>    assert_isa_in( $obj, [ 'My::Foo', 'My::Bar' ], 'Must pass either a Foo or Bar object' );
</pre> <h3>assert_empty( $this [, $name ] )</h3>
<p><i>$this</i><i></i> must be a ref to either a hash or an array. Asserts that that collection contains no elements. Will assert (with its own message, not <i></i><i>$name</i><i></i>) unless given a hash or array ref. It is OK if <i></i><i>$this</i><i></i> has been blessed into objecthood, but the semantics of checking an object to see if it does not have keys (for a hashref) or returns 0 in scalar context (for an array ref) may not be what you want.</p>

<pre>    assert_empty( 0 );       # FAIL
    assert_empty( 'foo' );   # FAIL
    assert_empty( undef );   # FAIL
    assert_empty( {} );      # pass
    assert_empty( [] );      # pass
    assert_empty( {foo=&gt;1} );# FAIL
    assert_empty( [1,2,3] ); # FAIL
</pre> <h3>assert_nonempty( $this [, $name ] )</h3>
<p><i>$this</i><i></i> must be a ref to either a hash or an array. Asserts that that collection contains at least 1 element. Will assert (with its own message, not <i></i><i>$name</i><i></i>) unless given a hash or array ref. It is OK if <i></i><i>$this</i><i></i> has been blessed into objecthood, but the semantics of checking an object to see if it has keys (for a hashref) or returns &gt;0 in scalar context (for an array ref) may not be what you want.</p>

<pre>    assert_nonempty( 0 );       # FAIL
    assert_nonempty( 'foo' );   # FAIL
    assert_nonempty( undef );   # FAIL
    assert_nonempty( {} );      # FAIL
    assert_nonempty( [] );      # FAIL
    assert_nonempty( {foo=&gt;1} );# pass
    assert_nonempty( [1,2,3] ); # pass
</pre> <h3>assert_nonref( $this [, $name ] )</h3>
<p>Asserts that <i>$this</i><i></i> is not undef and not a reference.</p> <h3>assert_hashref( $ref [,$name] )</h3>
<p>Asserts that <i>$ref</i><i></i> is defined, and is a reference to a (possibly empty) hash.</p>
<p><b>NB:</b> This method returns <i>false</i> for objects, even those whose underlying data is a hashref. This is as it should be, under the assumptions that:</p>
<dl> 
<dt>(a)</dt> 
<dd>you shouldn't rely on the underlying data structure of a particular class, and</dd> 
<dt>(b)</dt> 
<dd>you should use &quot;assert_isa&quot; instead.</dd>
</dl> <h3>assert_hashref_nonempty( $ref [,$name] )</h3>
<p>Asserts that <i>$ref</i><i></i> is defined and is a reference to a hash with at least one key/value pair.</p> <h3>assert_arrayref( $ref [, $name] )</h3> <h3>assert_listref( $ref [,$name] )</h3>
<p>Asserts that <i>$ref</i><i></i> is defined, and is a reference to an array, which may or may not be empty.</p>
<p><b>NB:</b> The same caveat about objects whose underlying structure is a hash (see &quot;assert_hashref&quot;) applies here; this method returns false even for objects whose underlying structure is an array.</p>
<p>&quot;assert_listref&quot; is an alias for &quot;assert_arrayref&quot; and may go away in the future. Use &quot;assert_arrayref&quot; instead.</p> <h3>assert_arrayref_nonempty( $ref [, $name] )</h3>
<p>Asserts that <i>$ref</i><i></i> is reference to an array that has at least one element in it.</p> <h3>assert_arrayref_of( $ref, $type [, $name] )</h3>
<p>Asserts that <i>$ref</i><i></i> is reference to an array, and any/all elements are of type <i></i><i>$type</i><i></i>.</p>
<p>For example:</p>

<pre>    my @users = get_users();
    assert_arrayref_of( \@users, 'My::User' );
</pre> <h3>assert_arrayref_nonempty_of( $ref, $type [, $name] )</h3>
<p>Asserts that <i>$ref</i><i></i> is reference to an array, that it has at least one element, and that all elements are of type <i></i><i>$type</i><i></i>.</p>
<p>This is the same function as &quot;assert_arrayref_of&quot;, except that it also requires at least one element.</p> <h3>assert_arrayref_all( $aref, $sub [, $name] )</h3>
<p>Asserts that <i>$aref</i><i></i> is reference to an array that has at least one element in it. Each element of the array is passed to subroutine <i></i><i>$sub</i><i></i> which is assumed to be an assertion.</p>
<p>For example:</p>

<pre>    my $aref_of_counts = get_counts();
    assert_arrayref_all( $aref, \&amp;assert_positive_integer, 'Counts are positive' );
</pre>
<p>Whatever is passed as <i>$name</i><i></i>, a string saying &quot;Element #N&quot; will be appended, where N is the zero-based index of the array.</p> <h3>assert_aoh( $ref [, $name ] )</h3>
<p>Verifies that $array is an arrayref, and that every element is a hashref.</p>
<p>The array $array can be an empty arraref and the assertion will pass.</p> <h3>assert_coderef( $ref [,$name] )</h3>
<p>Asserts that <i>$ref</i><i></i> is defined, and is a reference to a closure.</p> <h3>assert_regex( $ref [,$name] )</h3>
<p>Asserts that <i>$ref</i><i></i> is defined, and is a reference to a regex.</p>
<p>It is functionally the same as &quot;assert_isa( $ref, 'Regexp' )&quot;.</p> <h2>TYPE-SPECIFIC ASSERTIONS</h2> <h3>assert_datetime( $date )</h3>
<p>Asserts that $date is a DateTime object.</p> <h2>SET AND HASH MEMBERSHIP</h2> <h3>assert_in( $string, \@inlist [,$name] );</h3>
<p>Asserts that <i>$string</i><i></i> matches one of the elements of <i>\@inlist</i>. <i></i><i>$string</i><i></i> may be undef.</p>
<p><i>\@inlist</i> must be an array reference of non-ref strings. If any element is a reference, the assertion fails.</p> <h3>assert_exists( \%hash, $key [,$name] )</h3> <h3>assert_exists( \%hash, \@keylist [,$name] )</h3>
<p>Asserts that <i>%hash</i><i></i> is indeed a hash, and that <i></i><i>$key</i><i></i> exists in <i></i><i>%hash</i><i></i>, or that all of the keys in <i></i><i>@keylist</i><i></i> exist in <i></i><i>%hash</i><i></i>.</p>

<pre>    assert_exists( \%custinfo, 'name', 'Customer has a name field' );
    assert_exists( \%custinfo, [qw( name addr phone )],
                            'Customer has name, address and phone' );
</pre> <h3>assert_lacks( \%hash, $key [,$name] )</h3> <h3>assert_lacks( \%hash, \@keylist [,$name] )</h3>
<p>Asserts that <i>%hash</i><i></i> is indeed a hash, and that <i></i><i>$key</i><i></i> does NOT exist in <i></i><i>%hash</i><i></i>, or that none of the keys in <i></i><i>@keylist</i><i></i> exist in <i></i><i>%hash</i><i></i>. The list @keylist cannot be empty.</p>

<pre>    assert_lacks( \%users, 'root', 'Root is not in the user table' );
    assert_lacks( \%users, [qw( root admin nobody )], 'No bad usernames found' );
</pre> <h3>assert_all_keys_in( \%hash, \@names [, $name ] )</h3>
<p>Asserts that each key in %hash is in the list of @names.</p>
<p>This is used to ensure that there are no extra keys in a given hash.</p>

<pre>    assert_all_keys_in( $obj, [qw( height width depth )], '$obj can only contain height, width and depth keys' );
</pre>
<p>You can pass an empty list of @names.</p> <h3>assert_keys_are( \%hash, \@keys [, $name ] )</h3>
<p>Asserts that the keys for %hash are exactly @keys, no more and no less.</p> <h2>CONTEXT ASSERTIONS</h2> <h3>assert_context_nonvoid( [$name] )</h3>
<p>Verifies that the function currently being executed has not been called in void context. This is to ensure the calling function is not ignoring the return value of the executing function.</p>
<p>Given this function:</p>

<pre>    sub something {
        ...
        assert_context_nonvoid();
        return $important_value;
    }
</pre>
<p>These calls to &quot;something&quot; will pass:</p>

<pre>    my $val = something();
    my @things = something();
</pre>
<p>but this will fail:</p>

<pre>    something();
</pre>
<p>If the $name argument is not passed, a default message of &quot;&lt;funcname&gt; must not be called in void context&quot; is provided.</p> <h3>assert_context_void( [$name] )</h3>
<p>Verifies that the function currently being executed has been called in void context. This is for functions that do not return anything meaningful.</p>
<p>Given this function:</p>

<pre>    sub something {
        ...
        assert_context_void();
        return; # No meaningful value.
    }
</pre>
<p>These calls to &quot;something&quot; will fail:</p>

<pre>    my $val = something();
    my @things = something();
</pre>
<p>but this will pass:</p>

<pre>    something();
</pre>
<p>If the $name argument is not passed, a default message of &quot;&lt;funcname&gt; must be called in void context&quot; is provided.</p> <h3>assert_context_scalar( [$name] )</h3>
<p>Verifies that the function currently being executed has been called in scalar context. This is to ensure the calling function is not ignoring the return value of the executing function.</p>
<p>Given this function:</p>

<pre>    sub something {
        ...
        assert_context_scalar();
        return $important_value;
    }
</pre>
<p>This call to &quot;something&quot; will pass:</p>

<pre>    my $val = something();
</pre>
<p>but these will fail:</p>

<pre>    something();
    my @things = something();
</pre>
<p>If the $name argument is not passed, a default message of &quot;&lt;funcname&gt; must be called in scalar context&quot; is provided.</p> <h3>assert_context_list( [$name] )</h3>
<p>Verifies that the function currently being executed has been called in list context.</p>
<p>Given this function:</p>

<pre>    sub something {
        ...
        assert_context_scalar();
        return @values;
    }
</pre>
<p>This call to &quot;something&quot; will pass:</p>

<pre>    my @vals = something();
</pre>
<p>but these will fail:</p>

<pre>    something();
    my $thing = something();
</pre>
<p>If the $name argument is not passed, a default message of &quot;&lt;funcname&gt; must be called in list context&quot; is provided.</p> <h2>UTILITY ASSERTIONS</h2> <h3>assert_fail( [$name] )</h3>
<p>Assertion that always fails. assert_fail($msg) is exactly the same as calling &quot;assert(0,$msg)&quot;, but it eliminates that case where you accidentally use assert($msg), which of course never fires.</p> <h2>COPYRIGHT &amp; LICENSE</h2>
<p>Copyright 2005-2025 Andy Lester</p>
<p>This program is free software; you can redistribute it and/or modify it under the terms of the Artistic License version 2.0.</p> <h2>ACKNOWLEDGEMENTS</h2>
<p>Thanks to Eric A. Zarko, Bob Diss, Pete Krawczyk, David Storrs, Dan Friedman, Allard Hoeve, Thomas L. Shinnick, and Leland Johnson for code and fixes.</p>
