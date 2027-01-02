---
title: "Statistics::Basic::Covariance(3)"
name: "statistics-basic-covariance"
section: "3"
letter: "s"
url: "/docs/linux/man/3-statistics-basic-covariance/"
description: "Statistics::Basic::Covariance – find the covariance between two lists"
---

<p>Statistics::Basic::Covariance – find the covariance between two lists</p> <h2>SYNOPSIS</h2>
<p>Invoke it this way:</p><pre><code>    my $covariance = covariance( [1,2,3], [1,2,3] );</code></pre><p>Or this way:</p><pre><code>    my $v1  = vector(1,2,3);
    my $v2  = vector(1,2,3);
    my $cov = cov($v1,$v2);</code></pre><p>And then either query the values or print them like so:</p><pre><code>    print "The covariance between $v1 and $v2: $covariance\n";
    my $cq = $cov-&gt;query;
    my $c0 = 0+$cov;</code></pre><p>Create a 20 point "moving" covariance like so:</p><pre><code>    use Statistics::Basic qw(:all nofill);
    my $sth = $dbh-&gt;prepare("select col1,col2 from data where something");
    my $len = 20;
    my $cov = cov();
       $cov-&gt;set_size($len);
    $sth-&gt;execute or die $dbh-&gt;errstr;
    $sth-&gt;bind_columns( my ($lhs, $rhs) ) or die $dbh-&gt;errstr;
    my $count = $len;
    while( $sth-&gt;fetch ) {
        $cov-&gt;insert( $lhs, $rhs );
        if( defined( my $c = $cov-&gt;query ) ) {
            print "Covariance: $c\n";
        }
        # This would also work:
        # print "Covariance: $cov\n" if $cov-&gt;query_filled;
    }</code></pre><h2>METHODS</h2>
<p>This list of methods skips the methods inherited from Statistics::Basic::_TwoVectorBase (things like <b>query()</b>, <b>insert()</b>, and <b>ginsert()</b>).</p>
<dl> 
<dt><b></b><b>new()</b><b></b></dt> 
<dd>Create a new Statistics::Basic::Covariance object. This function takes two arguments -- which can either be arrayrefs or Statistics::Basic::Vector objects. This function is called when the <b>covariance()</b> shortcut-function is called.</dd> 
<dt><b></b><b>query_vector1()</b><b></b></dt> 
<dd>Return the Statistics::Basic::Vector for the first vector.</dd> 
<dt><b></b><b>query_vector2()</b><b></b></dt> 
<dd>Return the Statistics::Basic::Vector object for the second vector.</dd> 
<dt><b></b><b>query_mean1()</b><b></b></dt> 
<dd>Returns the Statistics::Basic::Mean object for the first vector.</dd> 
<dt><b></b><b>query_mean2()</b><b></b></dt> 
<dd>Returns the Statistics::Basic::Mean object for the second vector.</dd>
</dl> <h2>OVERLOADS</h2>
<p>This object is overloaded. It tries to return an appropriate string for the calculation or the value of the computation in numeric context.</p>
<p>In boolean context, this object is always true (even when empty).</p> <h2>AUTHOR</h2>
<p>Paul Miller &quot;&lt;jettero@cpan.org&gt;&quot;</p> <h2>COPYRIGHT</h2>
<p>Copyright 2012 Paul Miller -- Licensed under the LGPL</p> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/1-perl/">perl</a></b>(1), Statistics::Basic, Statistics::Basic::_TwoVectorBase, Statistics::Basic::Vector</p>
