---
title: "Statistics::Basic(3)"
name: "statistics-basic"
section: "3"
letter: "s"
url: "/docs/linux/man/3-statistics-basic/"
description: "Statistics::Basic – A collection of very basic statistics modules"
---

<p>Statistics::Basic – A collection of very basic statistics modules</p> <h2>SYNOPSIS</h2>
<pre><code>    use Statistics::Basic qw(:all);</code></pre><p>These actually return objects, not numbers. The objects will interpolate as nicely formated numbers (using Number::Format). Or the actual number will be returned when the object is used as a number.</p><pre><code>    my $median = median( 1,2,3 );
    my $mean   = mean(  [1,2,3]); # array refs are ok too
    my $variance = variance( 1,2,3 );
    my $stddev   = stddev(   1,2,3 );</code></pre><p>Although passing unblessed numbers and array refs to these functions works, it's sometimes better to pass vector objects so the objects can reuse calculated values.</p><pre><code>    my $v1       = $mean-&gt;query_vector;
    my $variance = variance( $v1 );
    my $stddev   = stddev(   $v1 );</code></pre><p>Here, the mean used by the variance and the variance used by the standard deviation will not need to be recalculated. Now consider these two calculations.</p><pre><code>    my $covariance  = covariance(  [1 .. 3], [1 .. 3] );
    my $correlation = correlation( [1 .. 3], [1 .. 3] );</code></pre><p>The covariance above would need to be recalculated by the correlation when these functions are called this way. But, if we instead built vectors first, that wouldn't happen:</p><pre><code>    # $v1 is defined above
    my $v2  = vector(1,2,3);
    my $cov = covariance(  $v1, $v2 );
    my $cor = correlation( $v1, $v2 );</code></pre><p>Now $cor can reuse the variance calculated in $cov.</p><p>All of the functions above return objects that interpolate or evaluate as a single string or as a number. Statistics::Basic::LeastSquareFit and Statistics::Basic::Mode are different:</p><pre><code>    my $unimodal   = mode(1,2,3,3);
    my $multimodal = mode(1,2,3);
    print "The modes are: $unimodal and $multimodal.\n";
    print "The first is multimodal... " if $unimodal-&gt;is_multimodal;
    print "The second is multimodal.\n" if $multimodal-&gt;is_multimodal;</code></pre><p>In the first case, $unimodal will interpolate as a string and function correctly as a number. However, in the second case, trying to use $multimodal as a number will "croak" an error -- it still interpolates fine though.</p><pre><code>    my $lsf = leastsquarefit($v1, $v2);</code></pre><p>This $lsf will interpolate fine, showing "LSF( alpha: $alpha, beta: $beta )", but it will "croak" if you try to use the object as a number.</p><pre><code>    my $v3             = $multimodal-&gt;query;
    my ($alpha, $beta) = $lsf-&gt;query;
    my $average        = $mean-&gt;query;</code></pre><p>All of the objects allow you to explicitly query, if you're not in the mood to use overload.</p><pre><code>    my @answers = (
        $mode-&gt;query,
        $median-&gt;query,
        $stddev-&gt;query,
    );</code></pre><h2>SHORTCUTS</h2>
<p>The following shortcut functions can be used in place of calling the module's &quot;new()&quot; method directly.</p>
<p>They all take either array refs <b>or</b> lists as arguments, with the exception of the shortcuts that need two vectors to process (e.g. Statistics::Basic::Correlation).</p>
<dl> 
<dt><b></b><b>vector()</b><b></b></dt> 
<dd>Returns a Statistics::Basic::Vector object. Arguments to &quot;vector()&quot; can be any of: an array ref, a list of numbers, or a blessed vector object. If passed a blessed vector object, vector will just return the vector passed in.</dd> 
<dt><b></b><b>mean()</b><b></b> <b></b><b>average()</b><b></b> <b></b><b>avg()</b><b></b></dt> 
<dd>Returns a Statistics::Basic::Mean object. You can choose to call &quot;mean()&quot; as &quot;average()&quot; or &quot;avg()&quot;. Arguments can be any of: an array ref, a list of numbers, or a blessed vector object.</dd> 
<dt><b></b><b>median()</b><b></b></dt> 
<dd>Returns a Statistics::Basic::Median object. Arguments can be any of: an array ref, a list of numbers, or a blessed vector object.</dd> 
<dt><b></b><b>mode()</b><b></b></dt> 
<dd>Returns a Statistics::Basic::Mode object. Arguments can be any of: an array ref, a list of numbers, or a blessed vector object.</dd> 
<dt><b></b><b>variance()</b><b></b> <b></b><b>var()</b><b></b></dt> 
<dd>Returns a Statistics::Basic::Variance object. You can choose to call &quot;variance()&quot; as &quot;var()&quot;. Arguments can be any of: an array ref, a list of numbers, or a blessed vector object. If you will also be calculating the mean of the same list of numbers it's recommended to do this:  <pre>    my $vec  = vector(1,2,3);
    my $mean = mean($vec);
    my $var  = variance($vec);
    </pre> <p>This would also work:</p>  <pre>    my $mean = mean(1,2,3);
    my $var  = variance($mean-&gt;query_vector);
    </pre> <p>This will calculate the same mean twice:</p>  <pre>    my $mean = mean(1,2,3);
    my $var  = variance(1,2,3);
    </pre> <p>If you really only need the variance, ignore the above and this is fine:</p>  <pre>    my $variance = variance(1,2,3,4,5);
    </pre> </dd> 
<dt><b></b><b>stddev()</b><b></b></dt> 
<dd>Returns a Statistics::Basic::StdDev object. Arguments can be any of: an array ref, a list of numbers, or a blessed vector object. Pass a vector object to &quot;stddev()&quot; to avoid recalculating the variance and mean if applicable (see &quot;variance()&quot;).</dd> 
<dt><b></b><b>covariance()</b><b></b> <b></b><b>cov()</b><b></b></dt> 
<dd>Returns a Statistics::Basic::Covariance object. Arguments to &quot;covariance()&quot; or &quot;cov()&quot; must be array ref or vector objects. There must be precisely two arguments (or none, setting the vectors to two empty ones), and they must be the same length.</dd> 
<dt><b></b><b>correlation()</b><b></b> <b></b><b>cor()</b><b></b> <b></b><b>corr()</b><b></b></dt> 
<dd>Returns a Statistics::Basic::Correlation object. Arguments to &quot;correlation()&quot; or &quot;cor()&quot;/&quot;corr()&quot; must be array ref or vector objects. There must be precisely two arguments (or none, setting the vectors to two empty ones), and they must be the same length.</dd> 
<dt><b></b><b>leastsquarefit()</b><b></b> <b></b><b>LSF()</b><b></b> <b></b><b>lsf()</b><b></b></dt> 
<dd>Returns a Statistics::Basic::LeastSquareFit object. Arguments to &quot;leastsquarefit()&quot; or &quot;lsf()&quot;/&quot;LSF()&quot; must be array ref or vector objects. There must be precisely two arguments (or none, setting the vectors to two empty ones), and they must be the same length.</dd> 
<dt><b></b><b>computed()</b><b></b></dt> 
<dd>Returns a Statistics::Basic::ComputedVector object. Argument must be a blessed vector object. See the section on &quot;COMPUTED VECTORS&quot; for more information on this.</dd> 
<dt><b></b><b>handle_missing_values()</b><b></b> <b></b><b>handle_missing()</b><b></b></dt> 
<dd>Returns two Statistics::Basic::ComputedVector objects. Arguments to this function should be two vector arguments. See the section on &quot;MISSING VALUES&quot; for further information on this function.</dd>
</dl> <h2>COMPUTED VECTORS</h2>
<p>Sometimes it will be handy to have a vector computed from another (or at least that updates based on the first). Consider the case of outliers:</p>

<pre>    my @a = ( (1,2,3) x 7, 15 );
    my @b = ( (1,2,3) x 7 );
    my $v1 = vector(@a);
    my $v2 = vector(@b);
    my $v3 = computed($v1);
       $v3-&gt;set_filter(sub {
           my $m = mean($v1);
           my $s = stddev($v1);
           grep { abs($_-$m) &lt;= $s } @_;
       });
</pre>
<p>This filter sets $v3 to always be equal to $v1 such that all the elements that differ from the mean by more than a standard deviation are removed. As such, &quot;$v2&quot; eq &quot;$v3&quot; since 15 is clearly an outlier by inspection.</p>

<pre>    print &quot;$v1\n&quot;;
    print &quot;$v3\n&quot;;
</pre>
<p>... prints:</p>

<pre>    [1, 2, 3, 1, 2, 3, 1, 2, 3, 1, 2, 3, 1, 2, 3, 1, 2, 3, 1, 2, 3, 15]
    [1, 2, 3, 1, 2, 3, 1, 2, 3, 1, 2, 3, 1, 2, 3, 1, 2, 3, 1, 2, 3]
</pre> <h2>MISSING VALUES</h2>
<p>Something I get asked about quite a lot is, &quot;can S::B handle missing values?&quot; The answer used to be, &quot;that really depends on your data set, use grep,&quot; but I recently decided (5/29/09) that it was time to just go ahead and add this feature.</p>
<p>Strictly speaking, the feature was already there. You simply need to add a couple filters to your data. See &quot;t/75_filtered_missings.t&quot; for the test example.</p>
<p>This is what people usually mean when they ask if S::B can &quot;handle&quot; missing data:</p>

<pre>    my $v1 = vector(1,2,3,undef,4);
    my $v2 = vector(1,2,3,4, undef);
    my $v3 = computed($v1);
    my $v4 = computed($v2);
    $v3-&gt;set_filter(sub {
        my @v = $v2-&gt;query;
        map {$_[$_]} grep { defined $v[$_] and defined $_[$_] } 0 .. $#_;
    });
    $v4-&gt;set_filter(sub {
        my @v = $v1-&gt;query;
        map {$_[$_]} grep { defined $v[$_] and defined $_[$_] } 0 .. $#_;
    });
    print &quot;$v1 $v2\n&quot;; # prints: [1, 2, 3, _, 4] [1, 2, 3, 4, _]
    print &quot;$v3 $v4\n&quot;; # prints: [1, 2, 3] [1, 2, 3]
</pre>
<p>But I've made it even simpler. Since this is such a common request, I have provided a helper function to build the filters automatically:</p>

<pre>    my $v1 = vector(1,2,3,undef,4);
    my $v2 = vector(1,2,3,4, undef);
    my ($f1, $f2) = handle_missing_values($v1, $v2);
    print &quot;$f1 $f2\n&quot;; # prints: [1, 2, 3] [1, 2, 3]
</pre>
<p>Note that in practice, you would still manipulate (insert, and shift) $v1 and $v2, <i>not</i> the computed vectors. But for correlations and the like, you would use $f1 and $f2.</p>

<pre>    $v1-&gt;insert(5);
    $v2-&gt;insert(6);
    my $correlation = correlation($f1, $f2);
</pre>
<p>You can still insert on $f1 and $f2, but it updates the input vector rather than the computed one (which is just a filter handler).</p> <h2>REUSE DETAILS</h2>
<p>Most of the objects have a variety of query functions that allow you to extract the objects used within. Although, the objects are smart enough to prevent needless duplication. That is, the following would test would pass:</p>

<pre>    use Statistics::Basic qw(:all);
    my $v1 = vector(1,2,3,4,5);
    my $v2 = vector($v1);
    my $sd = stddev( $v1 );
    my $v3 = $sd-&gt;query_vector;
    my $m1 = mean( $v1 );
    my $m2 = $sd-&gt;query_mean;
    my $m3 = Statistics::Basic::Mean-&gt;new( $v1 );
    my $v4 = $m3-&gt;query_vector;
    use Scalar::Util qw(refaddr);
    use Test; plan tests =&gt; 5;
    ok( refaddr($v1), refaddr($v2) );
    ok( refaddr($v2), refaddr($v3) );
    ok( refaddr($m1), refaddr($m2) );
    ok( refaddr($m2), refaddr($m3) );
    ok( refaddr($v3), refaddr($v4) );
    # this is t/54_* in the distribution
</pre>
<p>Also, note that the mean is only calculated once even though we've calculated a variance and a standard deviation above.</p>
<p>Suppose you'd like a copy of the Statistics::Basic::Variance object that the Statistics::Basic::StdDev object is using. All of the objects within should be accessible with query functions as follows.</p> <h2>QUERY FUNCTIONS</h2>
<dl> 
<dt><b></b><b>query()</b><b></b></dt> 
<dd>This method exists in all of the objects. Statistics::Basic::LeastSquareFit is the only one that returns two values (alpha and beta) as a list. Statistics::Basic::Vector returns either the list of elements in the vector, or reference to that array (depending on the context). All of the other &quot;query()&quot; methods return a single number, the number the module purports to calculate.</dd> 
<dt><b></b><b>query_mean()</b><b></b></dt> 
<dd>Returns the Statistics::Basic::Mean object used by Statistics::Basic::Variance and Statistics::Basic::StdDev.</dd> 
<dt><b></b><b>query_mean1()</b><b></b></dt> 
<dd>Returns the first Statistics::Basic::Mean object used by Statistics::Basic::Covariance, Statistics::Basic::Correlation and Statistics::Basic::LeastSquareFit.</dd> 
<dt><b></b><b>query_mean2()</b><b></b></dt> 
<dd>Returns the second Statistics::Basic::Mean object used by Statistics::Basic::Covariance, and Statistics::Basic::Correlation.</dd> 
<dt><b></b><b>query_covariance()</b><b></b></dt> 
<dd>Returns the Statistics::Basic::Covariance object used by Statistics::Basic::Correlation and Statistics::Basic::LeastSquareFit.</dd> 
<dt><b></b><b>query_variance()</b><b></b></dt> 
<dd>Returns the Statistics::Basic::Variance object used by Statistics::Basic::StdDev.</dd> 
<dt><b></b><b>query_variance1()</b><b></b></dt> 
<dd>Returns the first Statistics::Basic::Variance object used by Statistics::Basic::LeastSquareFit.</dd> 
<dt><b></b><b>query_vector()</b><b></b></dt> 
<dd>Returns the Statistics::Basic::Vector object used by any of the single vector modules.</dd> 
<dt><b></b><b>query_vector1()</b><b></b></dt> 
<dd>Returns the first Statistics::Basic::Vector object used by any of the two vector modules.</dd> 
<dt><b></b><b>query_vector2()</b><b></b></dt> 
<dd>Returns the second Statistics::Basic::Vector object used by any of the two vector modules.</dd> 
<dt><b></b><b>is_multimodal()</b><b></b></dt> 
<dd>Statistics::Basic::Mode objects sometimes return Statistics::Basic::Vector objects instead of numbers. When &quot;is_multimodal()&quot; is true, the mode is a vector, not a scalar.</dd> 
<dt><b></b><b>y_given_x()</b><b></b></dt> 
<dd>Statistics::Basic::LeastSquareFit is meant for finding a line of best fit. This function can be used to find the &quot;y&quot; for a given &quot;x&quot; based on the calculated $beta (slope) and $alpha (y-offset).</dd> 
<dt><b></b><b>x_given_y()</b><b></b></dt> 
<dd>Statistics::Basic::LeastSquareFit is meant for finding a line of best fit. This function can be used to find the &quot;x&quot; for a given &quot;y&quot; based on the calculated $beta (slope) and $alpha (y-offset). <p>This function can produce divide-by-zero errors since it must divide by the slope to find the &quot;x&quot; value. (The slope should rarely be zero though, that's a vertical line and would represent very odd data points.)</p> </dd>
</dl> <h2>INSERT and SET FUNCTIONS</h2>
<p>These objects are all intended to be useful while processing long columns of data, like data you'd find in a database.</p>
<dl> 
<dt><b></b><b>insert()</b><b></b></dt> 
<dd>Vectors try to stay the same size when they accept new elements, FIFO style.  <pre>    my $v1 = vector(1,2,3); # a 3 touple
       $v1-&gt;insert(4); # still a 3 touple
    print &quot;$v1\n&quot;; # prints: [2, 3, 4]
    $v1-&gt;insert(7); # still a 3 touple
    print &quot;$v1\n&quot;; # prints: [3, 4, 7]
    </pre> <p>All of the other Statistics::Basic modules have this function too. The modules that track two vectors will need two arguments to insert though.</p>  <pre>    my $mean = mean([1,2,3]);
       $mean-&gt;insert(4);
    print &quot;mean: $mean\n&quot;; # prints 3 ... (2+3+4)/3
    my $correlation = correlation($mean-&gt;query_vector,
        $mean-&gt;query_vector-&gt;copy);
    print &quot;correlation: $correlation\n&quot;; # 1
    $correlation-&gt;insert(3,4);
    print &quot;correlation: $correlation\n&quot;; # 0.5
    </pre> <p>Also, note that the underlying vectors keep track of recalculating automatically.</p>  <pre>    my $v = vector(1,2,3);
    my $m = mean($v);
    my $s = stddev($v);
    </pre> <p>The mean has not been calculated yet.</p>  <pre>    print &quot;$s; $m\n&quot;; # 0.82; 2
    </pre> <p>The mean has been calculated once (even though the Statistics::Basic::StdDev uses it).</p>  <pre>    $v-&gt;insert(4); print &quot;$s; $m\n&quot;; 0.82; 3
    $m-&gt;insert(5); print &quot;$s; $m\n&quot;; 0.82; 4
    $s-&gt;insert(6); print &quot;$s; $m\n&quot;; 0.82; 5
    </pre> <p>The mean has been calculated thrice more and only thrice more.</p> </dd> 
<dt><b></b><b>append()</b><b></b> <b></b><b>ginsert()</b><b></b></dt> 
<dd>You can grow the vectors instead of sliding them (FIFO). For this, use &quot;append()&quot; (or &quot;ginsert()&quot;, same thing).  <pre>    my $v = vector(1,2,3);
    my $m = mean($v);
    my $s = stddev($v);
    $v-&gt;append(4); print &quot;$s; $m\n&quot;; 1.12; 2.5
    $m-&gt;append(5); print &quot;$s; $m\n&quot;; 1.41; 3
    $s-&gt;append(6); print &quot;$s; $m\n&quot;; 1.71; 1.71
    print &quot;$v\n&quot;; # [1, 2, 3, 4, 5, 6]
    print &quot;$s\n&quot;; # 1.71
    </pre> <p>Of course, with a correlation, or a covariance, it'd look more like this:</p>  <pre>    my $c = correlation([1,2,3], [3,4,5]);
       $c-&gt;append(7,7);
    print &quot;c=$c\n&quot;; # c=0.98
    </pre> </dd> 
<dt><b></b><b>set_vector()</b><b></b></dt> 
<dd>This allows you to set the vector to a known state. It takes either array ref or vector objects.  <pre>    my $v1 = vector(1,2,3);
    my $v2 = $v1-&gt;copy;
       $v2-&gt;set_vector([4,5,6]);
    my $m = mean();
    $m-&gt;set_vector([1,2,3]);
    $m-&gt;set_vector($v2);
    my $c = correlation();
    $c-&gt;set_vector($v1,$v2);
    $c-&gt;set_vector([1,2,3], [4,5,6]);
    </pre> </dd> 
<dt><b></b><b>set_size()</b><b></b></dt> 
<dd>This sets the size of the vector. When the vector is made bigger, the vector is filled to the new length with leading zeros (i.e., they are the first to be kicked out after new &quot;insert()&quot;s.  <pre>    my $v = vector(1,2,3);
       $v-&gt;set_size(7);
    print &quot;$v\n&quot;; # [0, 0, 0, 0, 1, 2, 3]
    my $m = mean();
       $m-&gt;set_size(7);
    print &quot;&quot;, $m-&gt;query_vector, &quot;\n&quot;;
     # [0, 0, 0, 0, 0, 0, 0]
    my $c = correlation([3],[3]);
       $c-&gt;set_size(7);
    print &quot;&quot;, $c-&gt;query_vector1, &quot;\n&quot;;
    print &quot;&quot;, $c-&gt;query_vector2, &quot;\n&quot;;
     # [0, 0, 0, 0, 0, 0, 3]
     # [0, 0, 0, 0, 0, 0, 3]
    </pre> </dd>
</dl> <h2>OPTIONS</h2>
<p>Each of the following options can be specified on package import like this.</p>

<pre>    use Statistics::Basic qw(unbias=0); # start with unbias disabled
    use Statistics::Basic qw(unbias=1); # start with unbias enabled
</pre>
<p>When specified on import, each option has certain defaults.</p>

<pre>    use Statistics::Basic qw(unbias); # start with unbias enabled
    use Statistics::Basic qw(nofill); # start with nofill enabled
    use Statistics::Basic qw(toler);  # start with toler disabled
    use Statistics::Basic qw(ipres);  # start with ipres=2
</pre>
<p>Additionally, with the exception of &quot;ignore_env&quot;, they can all be accessed via package variables of the same name in all upper case. Example:</p>

<pre>    # code code code
    $Statistics::Basic::UNBIAS = 0; # turn UNBIAS off
    # code code code
    $Statistics::Basic::UNBIAS = 1; # turn it back on
    # code code code
    { 
        local $Statistics::Basic::DEBUG_STATS_B = 1; # debug, this block only
    }
</pre>
<p>Special caveat: &quot;toler&quot; can in fact be changed via the package var (e.g., &quot;$Statistics::Basic::TOLER=0.0001&quot;). But, for speed reasons, it must be defined before any other packages are imported or it will not actually do anything when changed.</p>
<dl> 
<dt><b>unbias</b></dt> 
<dd>This module uses the <b>sum(X - mean(X))/N</b> definition of variance. <p>If you wish to use the <i>unbiased</i>, <b>sum(X-mean(X)/(N-1)</b> definition, then set the $Statistics::Basic::UNBIAS true (possibly with &quot;use Statistics::Basic qw(unbias)&quot;).</p> <p>This can be changed at any time with the package variable or at compile time.</p> <p>This feature was requested by &quot;Robert McGehee &lt;xxxxxxxx@wso.williams.edu&gt;&quot;.</p> <p>[NOTE 2008-11-06: &lt;http://cpanratings.perl.org/dist/Statistics-Basic&gt;, this can also be called &quot;<b>population (n)</b>&quot; vs &quot;<b>sample (n-1)</b>&quot; and is indeed fully addressed right here!]</p> </dd> 
<dt><b>ipres</b></dt> 
<dd>&quot;ipres&quot; defaults to 2. It is passed to Number::Format as the second argument to <b>format_number()</b> during string interpolation (see: overload).</dd> 
<dt><b>toler</b></dt> 
<dd>When set, $Statistics::Basic::TOLER (which is not enabled by default), instructs the stats objects to test true when <i>within</i> some tolerable range, pretty much like this:  <pre>    sub is_equal {
        return abs($_[0]-$_[1])&lt;$Statistics::Basic::TOLER
            if defined($Statistics::Basic::TOLER)
        return $_[0] == $_[1]
    }
    </pre> <p>For performance reasons, this must be defined before the import of any other Statistics::Basic modules or the modules will fail to overload the &quot;==&quot; operator.</p> <p>$Statistics::Basic::TOLER totally disabled:</p>  <pre>    use Statistics::Basic qw(:all toler);
    </pre> <p>$Statistics::Basic::TOLER disabled, but changeable:</p>  <pre>    use Statistics::Basic qw(:all toler=0);
    $Statistics::Basic::TOLER = 0.000_001;
    </pre> <p>You can <i>change</i> the tolerance at runtime, but it must be set (or unset) at compile time before the packages load.</p> </dd> 
<dt><b>nofill</b></dt> 
<dd>Normally when you set the size of a vector it automatically fills with zeros on the first-out side of the vector. You can disable the autofilling with this option. It can be changed at any time.</dd> 
<dt><b>debug</b></dt> 
<dd>Enable debugging with &quot;use Statistics::Basic qw(debug)&quot; or disable a specific level (including 0 to disable) with &quot;use Statistics::Basic qw(debug=2)&quot;. <p>This is also accessible at runtime using $Statistics::Basic::DEBUG_STATS_B and can be switched on and off at any time.</p> </dd> 
<dt><b>ignore_env</b></dt> 
<dd>Normally the defaults for these options can be changed in the environment of the program. Example:  <pre>    UNBIAS=1 perl ./myprog.pl
    </pre> <p>This does the same thing as &quot;$Statistics::Basic::UNBIAS=1&quot; or &quot;use Statistics::Basic qw(unbias)&quot; unless you disable the %ENV checking with this option.</p>  <pre>    use Statistics::Basic qw(ignore_env);
    </pre> </dd>
</dl> <h2>ENVIRONMENT VARIABLES</h2>
<p>You can change the defaults (assuming ignore_env is not used) from your bash prompt. Example:</p>

<pre>    DEBUG_STATS_B=1 perl ./myprog.pl
</pre>
<dl> 
<dt><b></b><b>$ENV</b><b>{DEBUG_STATS_B}</b></dt> 
<dd>Sets the default value of &quot;debug&quot;.</dd> 
<dt><b></b><b>$ENV</b><b>{UNBIAS}</b></dt> 
<dd>Sets the default value of &quot;unbias&quot;.</dd> 
<dt><b></b><b>$ENV</b><b>{NOFILL}</b></dt> 
<dd>Sets the default value of &quot;nofill&quot;.</dd> 
<dt><b></b><b>$ENV</b><b>{IPRES}</b></dt> 
<dd>Sets the default value of &quot;ipres&quot;.</dd> 
<dt><b></b><b>$ENV</b><b>{TOLER}</b></dt> 
<dd>Sets the default value of &quot;toler&quot;.</dd>
</dl> <h2>OVERLOADS</h2>
<p>All of the objects are true in numeric context. All of the objects print useful strings when evaluated as a string. Most of the objects evaluate usefully as numbers, although Statistics::Basic::Vector objects, Statistics::Basic::ComputedVector objects, and Statistics::Basic::LeastSquareFit objects do not -- they instead raise an error.</p> <h2>Author's note on Statistics::Descriptive</h2>
<p>I've been asked a couple times now why I don't link to Statistics::Descriptive in my see also section. As a rule, I only link to packages there that I think are related or that I actually used in the package construction. I've never personally used Descriptive, but it surely seems to do quite a lot more. In a sense, this package really doesn't do statistics, not like a scientist would think about it anyway. So I always figured people could find their own way to Descriptive anyway.</p>
<p>The one thing this package does do, that I don't think Descriptive does (correct me if I'm wrong) is time difference computations. If there are say, 200 things in the mean object, then after inserting (using this package) there'll still be 200 things, allowing the computation of a moving average, moving stddev, moving correlation, etc. You might argue that this is rarely needed, but it is really the only time I need to compute these things.</p>

<pre>  while( $data = $fetch_sth-&gt;fetchrow_arrayref ) {
      $mean-&gt;insert($data);
      $moving_avg_sth-&gt;execute(0 + $mean);
  }
</pre>
<p>Since I opened the topic I'd also like to mention that I find this package easier to use. That is a matter of taste and since I wrote this, you might say I'm a little biased. Your mileage may vary.</p> <h2>AUTHOR</h2>
<p>Paul Miller &quot;&lt;jettero@cpan.org&gt;&quot;</p>
<p>I am using this software in my own projects... If you find bugs, please please please let me know. :) Actually, let me know if you find it handy at all. Half the fun of releasing this stuff is knowing that people use it.</p> <h2>COPYRIGHT</h2>
<p>Copyright 2012 Paul Miller -- Licensed under the LGPL version 2.</p> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/1-perl/">perl</a></b>(1), Number::Format, overload, Statistics::Basic::Vector, Statistics::Basic::ComputedVector, Statistics::Basic::_OneVectorBase, Statistics::Basic::Mean, Statistics::Basic::Median, Statistics::Basic::Mode, Statistics::Basic::Variance, Statistics::Basic::StdDev, Statistics::Basic::_TwoVectorBase, Statistics::Basic::Correlation, Statistics::Basic::Covariance, Statistics::Basic::LeastSquareFit</p>
