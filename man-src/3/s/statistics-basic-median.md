---
title: "Statistics::Basic::Median(3)"
name: "statistics-basic-median"
section: "3"
letter: "s"
url: "/docs/linux/man/3-statistics-basic-median/"
description: "Statistics::Basic::Median – find the median of a list"
---

<p>Statistics::Basic::Median – find the median of a list</p> <h2>SYNOPSIS</h2>
<p>Invoke it this way:</p><pre><code>    my $median = median(1,2,3);</code></pre><p>Or this way:</p><pre><code>    my $v1  = vector(1,2,3);
    my $med = median($v1);</code></pre><p>And then either query the values or print them like so:</p><pre><code>    print "The median of $v1: $med\n";
    my $mq = $med-&gt;query;
    my $m0 = 0+$med;</code></pre><p>Create a 20 point "moving" median like so:</p><pre><code>    use Statistics::Basic qw(:all nofill);
    my $sth = $dbh-&gt;prepare("select col1 from data where something");
    my $len = 20;
    my $med = median()-&gt;set_size($len);
    $sth-&gt;execute or die $dbh-&gt;errstr;
    $sth-&gt;bind_columns( my $val ) or die $dbh-&gt;errstr;
    while( $sth-&gt;fetch ) {
        $med-&gt;insert( $val );
        if( defined( $m = $med-&gt;query ) ) {
            print "Median: $m\n";
        }
        # This would also work:
        # print "Median: $med\n" if $med-&gt;query_filled;
    }</code></pre><h2>METHODS</h2>
<dl> 
<dt><b></b><b>new()</b><b></b></dt> 
<dd>The constructor takes a single array ref or a single Statistics::Basic::Vector as arguments. It returns a Statistics::Basic::Median object. <p>Note: normally you'd use the <b>median()</b> constructor, rather than building these by hand using &quot;new()&quot;.</p> </dd> 
<dt><b></b><b>_OVB::import()</b><b></b></dt> 
<dd>This module also inherits all the overloads and methods from Statistics::Basic::_OneVectorBase.</dd>
</dl> <h2>OVERLOADS</h2>
<p>This object is overloaded. It tries to return an appropriate string for the calculation or the value of the computation in numeric context.</p>
<p>In boolean context, this object is always true (even when empty).</p> <h2>AUTHOR</h2>
<p>Paul Miller &quot;&lt;jettero@cpan.org&gt;&quot;</p> <h2>COPYRIGHT</h2>
<p>Copyright 2012 Paul Miller -- Licensed under the LGPL</p> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/1-perl/">perl</a></b>(1), Statistics::Basic, Statistics::Basic::_OneVectorBase, Statistics::Basic::Vector</p>
