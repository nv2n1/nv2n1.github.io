---
title: "Test::PDL(3)"
name: "test-pdl"
section: "3"
letter: "t"
url: "/docs/linux/man/3-test-pdl/"
description: "Test::PDL – Test Perl Data Language arrays (a.k.a. ndarrays) for equality"
---

<p>Test::PDL – Test Perl Data Language arrays (a.k.a. ndarrays) for equality</p> <h2>SYNOPSIS</h2>
<pre><code>        use PDL;
        use Test::More tests =&gt; 3;
        use Test::PDL qw( is_pdl :deep );
        # an example of a test that succeeds
        $got      = sequence 5;
        $expected = pdl( 0,1,2,3,4 );
        is_pdl( $got, $expected, 'sequence() works as expected' );
        #   OUTPUT:
        # ok 1 - sequence() works as expected
        # if a test fails, detailed diagnostics are printed; the output is
        # similar to that of is() from L&lt;Test::More&gt;
        $got      = pdl( 0,-1,-2,3,4 );
        $expected = sequence 5;
        is_pdl( $got, $expected, 'demonstrate the output of a failing test' );
        #   OUTPUT:
        # not ok 2 - demonstrate the output of a failing test
        #
        #   Failed test 'demonstrate the output of a failing test'
        #   at maint/pod.t line 16.
        #     2/5 values do not match
        #          got: Double   D [5]        (P    ) [0 -1 -2 3 4]
        #     expected: Double   D [5]        (P    ) [0 1 2 3 4]
        # First &lt;=5 values differ at:
        # [
        #  [1]
        #  [2]
        # ]
        # Those 'got' values: [-1 -2]
        # Those 'expected' values: [1 2]
        # ndarrays within other data structures can be tested with Test::Deep
        use Test::Deep qw( cmp_deeply );
        $got      = { name =&gt; 'Histogram', data =&gt; long( 17,0,1 ) };
        $expected = { name =&gt; 'Histogram', data =&gt; test_long( 17,0,0,1 ) };
        cmp_deeply( $got, $expected, 'demonstrate the output of a failing deep comparison' );
        #   OUTPUT:
        # not ok 3 - demonstrate the output of a failing deep comparison
        #
        #   Failed test 'demonstrate the output of a failing deep comparison'
        #   at maint/pod.t line 30.
        # Comparing $data-&gt;{"data"} as an ndarray:
        # dimensions do not match in extent
        #    got : Long     D [3]        (P    ) [17 0 1]
        # expect : Long     D [4]        (P    ) [17 0 0 1]</code></pre><h2>DESCRIPTION</h2>
<p>With Test::PDL, you can compare two ndarrays for equality. The comparison is performed as thoroughly as possible, comparing types, dimensions, bad value patterns, and finally the values themselves. The exact behaviour can be configured by setting certain package-wide defaults (see %DEFAULTS below), or by supplying options in a function call. Test::PDL is mostly useful in test scripts.</p>
<p>Test::PDL is to be used with the Perl Data Language (PDL).</p>
<p>By default, Test::PDL exports only one function: <b>is_pdl()</b>. The other functions are exported on demand only. The export tag &quot;:deep&quot; exports <b>test_pdl()</b> and one function for each PDL type constructor (like <b>short()</b>, <b>double()</b>, etc.), prefixed with &quot;test_&quot;: <b>test_short()</b>, <b>test_double()</b>, ...</p> <h2>VARIABLES</h2> <h3>%DEFAULTS</h3>
<p>The default comparison criteria used by Test::PDL can be configured by setting the values in the %DEFAULTS hash. This can be done directly, by addressing %Test::PDL::DEFAULTS directly.</p>
<dl> 
<dt>atol</dt> 
<dd>The absolute tolerance used to compare values. Initially set to 1e-6.</dd> 
<dt>require_equal_types</dt> 
<dd>If true, only ndarrays with equal type can be considered equal. If false, the types of the ndarrays being compared is not taken into consideration. Defaults to true: types must match for the comparison to succeed. If you want to write tests like  <pre>        is_pdl( $got, pdl([ 1, 3, 5, 6 ]) );
    </pre> <p>without having to worry about the type of the ndarray being exactly <i>double</i> (which is the default type of the <b>pdl()</b> constructor), set <i>require_equal_types</i> equal to 0.</p> </dd> 
<dt>rtol</dt> 
<dd>The relative tolerance used to compare values. Initially set to 1e-6.</dd>
</dl> <h2>FUNCTIONS</h2> <h3>import</h3>
<p>Custom importer that recognizes configuration defaults specified at use time, as in</p>

<pre>        use Test::PDL -require_equal_types =&gt; 0;
</pre> <h3>is_pdl</h3>
<p>Run a test comparing an ndarray to an expected ndarray, and fail with detailed diagnostics if they don't compare equal.</p>

<pre>        is_pdl( $got, $expected );
        is_pdl( $got, $expected, $test_name );
        is_pdl( $got, $expected, { test_name =&gt; $test_name } );
        is_pdl( $got, $expected, { atol =&gt; $absolute_tolerance, ... } );
</pre>
<p>Yields ok if the first two arguments are ndarrays that compare equal, not ok if the ndarrays are different, or if at least one is not an ndarray. Prints a diagnostic when the comparison fails, with the reason and a brief printout of both arguments. See the documentation of <b>eq_pdl()</b> for the comparison criteria. $test_name is optional.</p>
<p>Named after <b>is()</b> from Test::More.</p> <h3>eq_pdl</h3>
<p>Return true if two ndarrays compare equal, false otherwise. In list context, additionally returns a diagnostic string.</p>

<pre>        my $equal = eq_pdl( $got, $expected );
        my $equal = eq_pdl( $got, $expected, { atol =&gt; $absolute_tolerance, ... } );
        my( $equal, $diag ) = eq_pdl( $got, $expected );
        my( $equal, $diag ) = eq_pdl( $got, $expected, { atol =&gt; $absolute_tolerance, ... } );
</pre>
<p><b>eq_pdl()</b> contains just the comparison part of <b>is_pdl()</b>, without the infrastructure required to write tests with Test::More. It could be used as part of a larger test in which the equality of two ndarrays must be verified. By itself, <b>eq_pdl()</b> does not generate any output, so it should be safe to use outside test suites.</p>
<p>In list context, <b>eq_pdl()</b> returns a list with three elements, the first one being a boolean whether the ndarrays compared equal, the second being a diagnostic string explaining why the comparison failed (or the empty string, if it didn't fail). The third is either the mask of not-equal if the values didn't match, or &quot;undef&quot;. This is useful in combination with Test::Deep, but might also be useful on its own.</p>
<p><b>eq_pd()</b> does not need Test::Builder, so you can use it as part of something else, without side effects (like generating output).</p>
<p>The criteria for equality are the following:</p>
<ul> <li>Both arguments must be ndarrays for the comparison to succeed. Currently, there is no implicit conversion from scalar to ndarray.</li> <li>The type of both ndarrays must be equal if (and only if) <i>require_equal_types</i> is true.</li> <li>The number of dimensions must be equal. That is, a two-dimensional ndarray only compares equal with another two-dimensional ndarray.</li> <li>The extent of the dimensions are compared one by one and must match. That is, a ndarray with dimensions (5,4) cannot compare equal with an ndarray of dimensions (5,3). Note that degenerate dimensions are not treated specially, and thus a ndarray with dimensions (5,4,1) is considered different from an ndarray with dimensions (5,4).</li> <li>For ndarrays that conform in type and shape, the bad value pattern is examined. If the two ndarrays have bad values in different positions, the ndarrays are considered different. Note that two ndarrays may compare equal even though their bad flag is different, if there are no bad values.</li> <li>And last but not least, the values themselves are examined one by one. As of 0.21, both integer and floating-point types are compared approximately. The approximate comparison is implemented using a combination of relative and absolute tolerances, which can be set by supplying an argument to &quot;use Test::PDL&quot;, or by supplying an optional hash to this function. By default, the absolute and relative tolerances are both equal to 1e-6. The user can specify a pure relative tolerance by specifying &quot;atol =&gt; 0&quot;, and a pure absolute tolerance by specifying &quot;rtol =&gt; 0&quot;. If both tolerances are specified, values compare equal if <i>either</i> their difference is lower than or equal to the absolute tolerance <i>or</i> their relative difference (with respect to the expected value) is lower than or equal to the relative tolerance. For expected values equal to zero, relative differences (with respect to the expected value) make no sense, and the use of combined absolute and relative tolerances is recommended.</li>
</ul> <h3>test_pdl</h3>
<p>Special comparison to be used in conjunction with Test::Deep to test ndarrays inside data structures.</p>

<pre>        my $expected = { ..., some_field =&gt; test_pdl( 1,2,-7 ), ... };
        my $expected = [ ..., test_short( 1,2,-7 ), ... ];
</pre>
<p>Suppose you want to compare data structures that happen to contain ndarrays. You use <b>is_deeply()</b> (from Test::More) or <b>cmp_deeply()</b> (from Test::Deep) to compare the structures element by element. Unfortunately, you cannot just write</p>

<pre>        my $got = my_sub( ... );
        my $expected = {
                ...,
                some_field =&gt; pdl( ... ),
                ...
        };
        is_deeply $got, $expected;
</pre>
<p>Neither does <b>cmp_deeply()</b> work in the same situation. <b>is_deeply()</b> tries to compare the ndarrays using the (overloaded) &quot;==&quot; comparison operator, which doesn't work. It simply dies with an error message saying that multidimensional ndarrays cannot be compared, whereas <b>cmp_deeply()</b> performs only a shallow comparison of the references.</p>
<p>What you need is a special comparison, which is provided by this function, to be used with <b>cmp_deeply()</b>. You need to rewrite $expected as follows</p>

<pre>        my $expected = {
                ...,
                some_field =&gt; test_pdl( ... ),
                ...
        };
        cmp_deeply $got, $expected;
</pre>
<p>Note that you need to write <b>test_pdl()</b> instead of <b>pdl()</b>. You could achieve the same thing with</p>

<pre>        my $expected = {
                ...,
                some_field =&gt; code( sub { eq_pdl( shift, pdl( ... ) ) } ),
                ...
        };
</pre>
<p>but the diagnostics provided by <b>test_pdl()</b> are better, and it's easier to use. <b>test_pdl()</b> accepts the same arguments as the PDL constructor <b>pdl()</b> does. If you need to compare an ndarray with a type different from the default type, use one of the provided <b>test_byte()</b>, <b>test_short()</b>, <b>test_long()</b>, etc.:</p>

<pre>        my $expected = { data =&gt; test_short( -4,-9,13 ) };
</pre>
<p>If you need to manipulate the expected value, you should keep in mind that the return value of <b>test_pdl()</b> and the like are not ndarrays. Therefore, in-place modification of the expected value won't work:</p>

<pre>        my $expected = { data =&gt; test_short( -99,-9,13 )-&gt;inplace-&gt;setvaltobad( -99 ) }; # won't work!
</pre>
<p>You should rather do</p>

<pre>        my $expected = { data =&gt; test_pdl( short(-99,-9,13)-&gt;inplace-&gt;setvaltobad(-99) ) };
</pre>
<p><b>test_pdl()</b> will correctly set the type of the expected value to <i>short</i> in the above example.</p> <h2>BUGS</h2>
<p>None reported so far.</p> <h2>SEE ALSO</h2>
<p>PDL, Test::More, Test::Deep, Test::PDL::Deep</p> <h2>ACKNOWLEDGMENTS</h2>
<p>Thanks to PDL Porters Joel Berger, Chris Marshall, and David Mertens for feedback and improvements.</p>
<p>Thanks to Ed J, Zakariyya Mughal, and Diab Jerius for feedback, improvements, maintenance of the code, and encouragement!</p>
