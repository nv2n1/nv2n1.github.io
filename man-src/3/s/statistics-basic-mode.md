---
title: "Statistics::Basic::Mode(3)"
name: "statistics-basic-mode"
section: "3"
letter: "s"
url: "/docs/linux/man/3-statistics-basic-mode/"
description: "Statistics::Basic::Mode – find the mode of a list"
---

<p>Statistics::Basic::Mode – find the mode of a list</p> <h2>SYNOPSIS</h2>
<p>Invoke it this way:</p><pre><code>    my $mode = mode(1,2,3,3);</code></pre><p>Or this way:</p><pre><code>    my $v1  = vector(1,2,3,3);
    my $mod = mode($v1);</code></pre><p>And then either query the values or print them like so:</p><pre><code>    print "The mod of $v1: $mod\n";
    my $mq = $mod-&gt;query;
    my $m0 = 0+$mod; # this will croak occasionally, see below</code></pre><p>The mode of an array is not necessarily a scalar. The mode of this vector is a vector:</p><pre><code>    my $mod = mode(1,2,3);
    my $v2  = $mod-&gt;query;
    print "hrm, there's three elements in this mode: $mod\n"
        if $mod-&gt;is_multimodal;</code></pre><p>Create a 20 point "moving" mode like so:</p><pre><code>    use Statistics::Basic qw(:all nofill);
    my $sth = $dbh-&gt;prepare("select col1 from data where something");
    my $len = 20;
    my $mod = mode()-&gt;set_size($len);
    $sth-&gt;execute or die $dbh-&gt;errstr;
    $sth-&gt;bind_columns( my $val ) or die $dbh-&gt;errstr;
    while( $sth-&gt;fetch ) {
        $mod-&gt;insert( $val );
        if( defined( my $m = $mod-&gt;query ) ) {
            print "Mode: $m\n";
        }
        print "Mode: $mod\n" if $mod-&gt;query_filled;
    }</code></pre><h2>METHODS</h2>
<dl> 
<dt><b></b><b>new()</b><b></b></dt> 
<dd>The constructor takes a list of values, a single array ref, or a single Statistics::Basic::Vector as arguments. It returns a Statistics::Basic::Mode object. <p>Note: normally you'd use the <b>mean()</b> constructor, rather than building these by hand using &quot;new()&quot;.</p> </dd> 
<dt><b></b><b>is_multimodal()</b><b></b></dt> 
<dd>Statistics::Basic::Mode objects sometimes return Statistics::Basic::Vector objects instead of numbers. When &quot;is_multimodal()&quot; is true, the mode is a vector, not a scalar.</dd> 
<dt><b></b><b>_OVB::import()</b><b></b></dt> 
<dd>This module also inherits all the overloads and methods from Statistics::Basic::_OneVectorBase.</dd>
</dl> <h2>OVERLOADS</h2>
<p>This object is overloaded. It tries to return an appropriate string for the calculation or the value of the computation in numeric context.</p>
<p>In boolean context, this object is always true (even when empty).</p>
<p>If evaluated as a string, Statistics::Basic::Mode will try to format a number (like any other Statistics::Basic object), but if the object &quot;<b>is_multimodal()</b>&quot;, it will instead return a Statistics::Basic::Vector for stringification.</p>

<pre>    $x = mode(1,2,3);
    $y = mode(1,2,2);
    print &quot;$x, $y\n&quot;; # prints: [1, 2, 3], 2
</pre>
<p>If evaluated as a number, a Statistics::Basic::Mode will raise an error when the object &quot;<b>is_multimodal()</b>&quot;.</p> <h2>AUTHOR</h2>
<p>Paul Miller &quot;&lt;jettero@cpan.org&gt;&quot;</p> <h2>COPYRIGHT</h2>
<p>Copyright 2012 Paul Miller -- Licensed under the LGPL</p> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/1-perl/">perl</a></b>(1), Statistics::Basic, Statistics::Basic::_OneVectorBase, Statistics::Basic::Vector</p>
