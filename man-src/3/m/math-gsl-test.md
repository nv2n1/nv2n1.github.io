---
title: "Math::GSL::Test(3)"
name: "math-gsl-test"
section: "3"
letter: "m"
url: "/docs/linux/man/3-math-gsl-test/"
description: "Math::GSL::Test – Assertions and such"
---

<p>Math::GSL::Test – Assertions and such</p> <h2>SYNOPSIS</h2>
<pre><code>    use Math::GSL::Test qw/:all/;
    ok_similar($x,$y, $msg, $eps);</code></pre><h3><b>is_windows()</b></h3><p>Returns true if current system is Windows-like.</p><h3>is_similar($x,$y;$eps,$similarity_function)</h3><pre><code>    is_similar($x,$y);
    is_similar($x, $y, 1e-7);
    is_similar($x,$y, 1e-3, sub { ... } );</code></pre><p>Return true if $x and $y are within $eps of each other, i.e.</p><pre><code>    abs($x-$y) &lt;= $eps</code></pre><p>If passed a code reference $similarity_function, it will pass $x and $y as parameters to it and will check to see if</p><pre><code>    $similarity_function-&gt;($x,$y_) &lt;= $eps</code></pre><p>The default value of $eps is 1e-8. Don't try sending anything to the Moon with this value...</p><h3>verify( $results, $class)</h3><p>Takes a hash reference of key/value pairs where the keys are bits of code, which when evaluated should be within some tolerance of the value. For example:</p><pre><code>    my $results = {
                    'gsl_cdf_ugaussian_P(2.0)'        =&gt; [ 0.977250, 1e-5 ],
                    'gsl_cdf_ugaussian_Q(2.0)'        =&gt; [ 0.022750, 1e-7 ],
                    'gsl_cdf_ugaussian_Pinv(0.977250)'=&gt; [ 2.000000 ],
                  };
    verify($results, 'Math::GSL::CDF');</code></pre><p>When no tolerance is given, a value of 1e-8 = 0.00000001 is used. One may use $GSL_NAN and $GSL_INF in comparisons and this routine will use the gsl_isnan() and gsl_isinf() routines to compare them.</p><p>Note: Needing to pass in the class name is honky. This may change.</p><h3>ok_status( $got_status; $expected_status )</h3><pre><code>    ok_status( $status );                  # defaults to checking for $GSL_SUCCESS
    ok_status( $status, $GSL_ECONTINUE );</code></pre><p>Pass a test if the GSL status codes match, with a default expected status of $GSL_SUCCESS. This function also stringifies the status codes into meaningful messages when it fails.</p><h3>is_status_ok($status)</h3><pre><code>    is_status_ok( $status );</code></pre><p>Return true if $status is $GSL_SUCCESS, false otherwise.</p><h3>ok_similar( $x, $y, $msg, $eps)</h3><pre><code>    ok_similar( $x, $y);
    ok_similar( $x, $y, 'reason');
    ok_similar( $x, $y, 'reason', 1e-4);</code></pre><p>Pass a test if is_similar($x,$y,$msg,$eps) is true, otherwise fail.</p><h3>is_similar_relative( $x, $y, $msg, $eps )</h3><pre><code>    is_similar_relative($x, $y, $eps );</code></pre><p>Returns true if $x has a relative error with respect to $y less than $eps. The current default for $eps is the same as is_similar(), i.e. 1e-8. This doesn't seem very useful. What should the default be?</p><h3>ok_similar_relative( $x, $y, $msg, $eps )</h3><pre><code>    ok_similar_relative($x, $y, $msg, $eps );</code></pre><p>Pass a test if $x has a relative error with respect to $y less than $eps.</p>
