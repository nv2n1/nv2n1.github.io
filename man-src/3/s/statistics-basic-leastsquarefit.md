---
title: "Statistics::Basic::LeastSquareFit(3)"
name: "statistics-basic-leastsquarefit"
section: "3"
letter: "s"
url: "/docs/linux/man/3-statistics-basic-leastsquarefit/"
description: "Statistics::Basic::LeastSquareFit – find the least square fit for two lists"
---

<p>Statistics::Basic::LeastSquareFit – find the least square fit for two lists</p> <h2>SYNOPSIS</h2>
<p>A machine to calculate the Least Square Fit of given vectors x and y.</p><p>The module returns the alpha and beta filling this formula:</p><pre><code>    $y = $beta * $x + $alpha</code></pre><p>for a given set of x and y co-ordinate pairs.</p><p>Say you have the set of Cartesian coordinates:</p><pre><code>    my @points = ( [1,1], [2,2], [3,3], [4,4] );</code></pre><p>The simplest way to find the LSF is as follows:</p><pre><code>    my $lsf = lsf()-&gt;set_size(int @points);
       $lsf-&gt;insert(@$_) for @points;</code></pre><p>Or this way:</p><pre><code>    my $xv  = vector( map {$_-&gt;[0]} @points );
    my $yv  = vector( map {$_-&gt;[1]} @points );
    my $lsf = lsf($xv, $yv);</code></pre><p>And then either query the values or print them like so:</p><pre><code>    print "The LSF for $xv and $yv: $lsf\n";
    my ($yint, $slope) =
    my ($alpha, $beta) = $lsf-&gt;query;</code></pre><p>LSF is meant for finding a line of best fit. $beta is the slope of the line and $alpha is the y-offset. Suppose you want to draw the line. Use these to calculate the "x" for a given "y" or vice versa:</p><pre><code>    my $y = $lsf-&gt;y_given_x( 7 );
    my $x = $lsf-&gt;x_given_y( 7 );
(Note that "x_given_y()" can sometimes produce a divide-by-zero error since it has to divide by the $beta.)</code></pre><p>Create a 20 point "moving" LSF like so:</p><pre><code>    use Statistics::Basic qw(:all nofill);
    my $sth = $dbh-&gt;prepare("select x,y from points where something");
    my $len = 20;
    my $lsf = lsf()-&gt;set_size($len);
    $sth-&gt;execute or die $dbh-&gt;errstr;
    $sth-&gt;bind_columns( my ($x, $y) ) or die $dbh-&gt;errstr;
    my $count = $len;
    while( $sth-&gt;fetch ) {
        $lsf-&gt;insert( $x, $y );
        if( defined( my ($yint, $slope) = $lsf-&gt;query ) {
            print "LSF: y= $slope*x + $yint\n";
        }
        # This would also work:
        # print "$lsf\n" if $lsf-&gt;query_filled;
    }</code></pre><h2>METHODS</h2>
<p>This list of methods skips the methods inherited from Statistics::Basic::_TwoVectorBase (things like <b>insert()</b>, and <b>ginsert()</b>).</p>
<dl> 
<dt><b></b><b>new()</b><b></b></dt> 
<dd>Create a new Statistics::Basic::LeastSquareFit object. This function takes two arguments -- which can either be arrayrefs or Statistics::Basic::Vector objects. This function is called when the <b>leastsquarefirt()</b> shortcut-function is called.</dd> 
<dt><b></b><b>query()</b><b></b></dt> 
<dd>LSF is meant for finding a line of best fit. $beta is the slope of the line and $alpha is the y-offset.  <pre>    my ($alpha, $beta) = $lsf-&gt;query;
    </pre> </dd> 
<dt><b></b><b>y_given_x()</b><b></b></dt> 
<dd>Automatically calculate the y-value on the line for a given x-value.  <pre>    my $y = $lsf-&gt;y_given_x( 7 );
    </pre> </dd> 
<dt><b></b><b>x_given_y()</b><b></b></dt> 
<dd>Automatically calculate the x-value on the line for a given y-value.  <pre>    my $x = $lsf-&gt;x_given_y( 7 );
    </pre> <p>&quot;x_given_y()&quot; can sometimes produce a divide-by-zero error since it has to divide by the $beta. This might be helpful:</p>  <pre>    if( defined( my $x = eval { $lsf-&gt;x_given_y(7) } ) ) {
        warn &quot;there is no x value for 7&quot;;
    } else {
        print &quot;x (given y=7): $x\n&quot;;
    }
    </pre> </dd> 
<dt><b></b><b>query_vector1()</b><b></b></dt> 
<dd>Return the Statistics::Basic::Vector for the first vector used in the computation of alpha and beta.</dd> 
<dt><b></b><b>query_vector2()</b><b></b></dt> 
<dd>Return the Statistics::Basic::Vector object for the second vector used in the computation of alpha and beta.</dd> 
<dt><b></b><b>query_mean1()</b><b></b></dt> 
<dd>Returns the Statistics::Basic::Mean object for the first vector used in the computation of alpha and beta.</dd> 
<dt><b></b><b>query_variance1()</b><b></b></dt> 
<dd>Returns the Statistics::Basic::Variance object for the first vector used in the computation of alpha and beta.</dd> 
<dt><b></b><b>query_covariance()</b><b></b></dt> 
<dd>Returns the Statistics::Basic::Covariance object used in the computation of alpha and beta.</dd>
</dl> <h2>OVERLOADS</h2>
<p>This object is overloaded. It tries to return an appropriate string for the calculation, but raises an error in numeric context.</p>
<p>In boolean context, this object is always true (even when empty).</p> <h2>AUTHOR</h2>
<p>Paul Miller &quot;&lt;jettero@cpan.org&gt;&quot;</p> <h2>COPYRIGHT</h2>
<p>Copyright 2012 Paul Miller -- Licensed under the LGPL</p> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/1-perl/">perl</a></b>(1), Statistics::Basic, Statistics::Basic::_TwoVectorBase, Statistics::Basic::Vector</p>
