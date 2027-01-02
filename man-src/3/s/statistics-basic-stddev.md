---
title: "Statistics::Basic::StdDev(3)"
name: "statistics-basic-stddev"
section: "3"
letter: "s"
url: "/docs/linux/man/3-statistics-basic-stddev/"
description: "Statistics::Basic::StdDev – find the standard deviation of a list"
---

<p>Statistics::Basic::StdDev – find the standard deviation of a list</p> <h2>SYNOPSIS</h2>
<p>Invoke it this way:</p><pre><code>    my $stddev = stddev(1,2,3);</code></pre><p>Or this way:</p><pre><code>    my $v1  = vector(1,2,3);
    my $std = stddev($v1);</code></pre><p>And then either query the values or print them like so:</p><pre><code>    print "The stddev of $v1: $std\n";
    my $sq = $std-&gt;query;
    my $s0 = 0+$std;</code></pre><p>Create a 20 point "moving" stddev like so:</p><pre><code>    use Statistics::Basic qw(:all nofill);
    my $sth = $dbh-&gt;prepare("select col1 from data where something");
    my $len = 20;
    my $std = stddev()-&gt;set_size($len);
    $sth-&gt;execute or die $dbh-&gt;errstr;
    $sth-&gt;bind_columns( my $val ) or die $dbh-&gt;errstr;
    while( $sth-&gt;fetch ) {
        $std-&gt;insert( $val );
        if( defined( my $s = $std-&gt;query ) ) {
            print "StdDev: $s\n";
        }
        # This would also work:
        # print "StdDev: $s\n" $std-&gt;query_filled;
    }</code></pre><h2>METHODS</h2>
<dl> 
<dt><b></b><b>new()</b><b></b></dt> 
<dd>The constructor takes a list of values, a single array ref, or a single Statistics::Basic::Vector as arguments. It returns a Statistics::Basic::StdDev object. <p>Note: normally you'd use the <b>mean()</b> constructor, rather than building these by hand using &quot;new()&quot;.</p> </dd> 
<dt><b></b><b>query_mean()</b><b></b></dt> 
<dd>Returns the Statistics::Basic::Mean object used in the standard deviation computation.</dd> 
<dt><b></b><b>_OVB::import()</b><b></b></dt> 
<dd>This module also inherits all the overloads and methods from Statistics::Basic::_OneVectorBase.</dd>
</dl> <h2>OVERLOADS</h2>
<p>This object is overloaded. It tries to return an appropriate string for the calculation or the value of the computation in numeric context.</p>
<p>In boolean context, this object is always true (even when empty).</p> <h2>AUTHOR</h2>
<p>Paul Miller &quot;&lt;jettero@cpan.org&gt;&quot;</p>
<p>I am using this software in my own projects... If you find bugs, please please please let me know. :) Actually, let me know if you find it handy at all. Half the fun of releasing this stuff is knowing that people use it.</p> <h2>COPYRIGHT</h2>
<p>Copyright 2012 Paul Miller -- Licensed under the LGPL</p> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/1-perl/">perl</a></b>(1), Statistics::Basic, Statistics::Basic::_OneVectorBase, Statistics::Basic::Vector</p>
