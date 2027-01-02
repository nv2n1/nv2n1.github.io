---
title: "CPS::Functional(3)"
name: "cps-functional"
section: "3"
letter: "c"
url: "/docs/linux/man/3-cps-functional/"
description: "\"CPS::Functional\" – functional utilities in Continuation-Passing Style"
---

<p>&quot;CPS::Functional&quot; – functional utilities in Continuation-Passing Style</p> <h2>SYNOPSIS</h2>
<pre><code> use CPS::Functional qw( kmap );
 use Example::HTTP::Client qw( k_get_http );
 use List::Util qw( sum );
 my @URLs = (
    "http://www.foo.com",
    "http://www.bar.com",
 );
 kmap( \@URLs,
    sub {
       my ( $item, $kret ) = @_;
       k_get_http( uri =&gt; $item, on_response =&gt; sub {
          my ( $response ) = @_;
          $kret-&gt;( $response-&gt;content_length );
       } );
    },
    sub {
       my ( @sizes ) = @_;
       say "Total length of all URLs: " . sum(@sizes);
    },
 );</code></pre><h2>DESCRIPTION</h2>
<p>This module provides CPS versions of data-flow functionals, such as Perl's &quot;map&quot; and &quot;grep&quot;, where function bodies are invoked and expected to return data, which the functional manages. They are built on top of the control-flow functionals provided by the &quot;CPS&quot; module itself.</p> <h2>FUNCTIONS</h2> <h3>kmap( \@items, \&amp;body, $k )</h3>
<p>CPS version of perl's &quot;map&quot; statement. Calls the &quot;body&quot; code once for each element in @items, capturing the list of values the body passes into its continuation. When the items are exhausted, $k is invoked and passed a list of all the collected values.</p>

<pre> $body-&gt;( $item, $kret )
    $kret-&gt;( @items_out )
 $k-&gt;( @all_items_out )
</pre> <h3>kgrep( \@items, \&amp;body, $k )</h3>
<p>CPS version of perl's &quot;grep&quot; statement. Calls the &quot;body&quot; code once for each element in @items, capturing those elements where the body's continuation was invoked with a true value. When the items are exhausted, $k is invoked and passed a list of the subset of @items which were selected.</p>

<pre> $body-&gt;( $item, $kret )
    $kret-&gt;( $select )
 $k-&gt;( @chosen_items )
</pre> <h3>kfoldl( \@items, \&amp;body, $k )</h3>
<p>CPS version of &quot;List::Util::reduce&quot;, which collapses (or &quot;folds&quot;) a list of values down to a single scalar, by successively accumulating values together.</p>
<p>If @items is empty, invokes $k immediately, passing in &quot;undef&quot;.</p>
<p>If @items contains a single value, invokes $k immediately, passing in just that single value.</p>
<p>Otherwise, initialises an accumulator variable with the first value in @items, then for each additional item, invokes the &quot;body&quot; passing in the accumulator and the next item, storing back into the accumulator the value that &quot;body&quot; passed to its continuation. When the @items are exhausted, it invokes $k, passing in the final value of the accumulator.</p>

<pre> $body-&gt;( $acc, $item, $kret )
    $kret-&gt;( $new_acc )
 $k-&gt;( $final_acc )
</pre>
<p>Technically, this is not a true Scheme/Haskell-style &quot;foldl&quot;, as it does not take an initial value. (It is what Haskell calls &quot;foldl1&quot;.) However, if such an initial value is required, this can be provided by</p>

<pre> kfoldl( [ $initial, @items ], \&amp;body, $k )
</pre> <h3>kfoldr( \@items, \&amp;body, $k )</h3>
<p>A right-associative version of &quot;kfoldl()&quot;. Where &quot;kfoldl()&quot; starts with the first two elements in @items and works forward, &quot;kfoldr()&quot; starts with the last two and works backward.</p>

<pre> $body-&gt;( $item, $acc, $kret )
    $kret-&gt;( $new_acc )
 $k-&gt;( $final_acc )
</pre>
<p>As before, an initial value can be provided by modifying the @items array, though note it has to be last this time:</p>

<pre> kfoldr( [ @items, $initial ], \&amp;body, $k )
</pre> <h3>kunfold( $seed, \&amp;body, $k )</h3>
<p>An inverse operation to &quot;kfoldl()&quot;; turns a single scalar into a list of items. Repeatedly calls the &quot;body&quot; code, capturing the values it returns, until it indicates the end of the loop, then invoke $k with the collected values.</p>

<pre> $body-&gt;( $seed, $kmore, $kdone )
    $kmore-&gt;( $new_seed, @items )
    $kdone-&gt;( @items )
 $k-&gt;( @all_items )
</pre>
<p>With each iteration, the &quot;body&quot; is invoked and passed the current $seed value and two continuations, $kmore and $kdone. If $kmore is invoked, the passed items, if any, are appended to the eventual result list. The &quot;body&quot; is then re-invoked with the new $seed value. If $klast is invoked, the passed items, if any, are appended to the return list, then the entire list is passed to $k.</p> <h2>EXAMPLES</h2>
<p>The following aren't necessarily examples of code which would be found in real programs, but instead, demonstrations of how to use the above functions as ways of controlling program flow.</p>
<p>Without dragging in large amount of detail on an asynchronous or event-driven framework, it is difficult to give a useful example of behaviour that CPS allows that couldn't be done just as easily without. Nevertheless, I hope the following examples will be useful to demonstrate use of the above functions, in a way which hints at their use in a real program.</p> <h3>Implementing &quot;join()&quot; using &quot;kfoldl()&quot;</h3>
<pre> use CPS::Functional qw( kfoldl );
 my @words = qw( My message here );
 kfoldl(
    \@words,
    sub {
       my ( $left, $right, $k ) = @_;
       $k-&gt;( &quot;$left $right&quot; );
    },
    sub {
       my ( $str ) = @_;
       print &quot;Joined up words: $str\n&quot;;
    }
 );
</pre> <h3>Implementing &quot;split()&quot; using &quot;kunfold()&quot;</h3>
<p>The following program illustrates the way that &quot;kunfold()&quot; can split a string, in a reverse way to the way &quot;kfoldl()&quot; can join it.</p>

<pre> use CPS::Functional qw( kunfold );
 my $str = &quot;My message here&quot;;
 kunfold(
    $str,
    sub {
       my ( $s, $kmore, $kdone ) = @_;
       if( $s =~ s/^(.*?) // ) {
          return $kmore-&gt;( $s, $1 );
       }
       else {
          return $kdone-&gt;( $s );
       }
    },
    sub {
       my @words = @_;
       print &quot;Words in message:\n&quot;;
       print &quot;$_\n&quot; for @words;
    }
 );
</pre> <h3>Generating Prime Numbers</h3>
<p>While the design of &quot;kunfold()&quot; is symmetric to &quot;kfoldl()&quot;, the seed value doesn't have to be successively broken apart into pieces. Another valid use for it may be storing intermediate values in computation, such as in this example, storing a list of known primes, to help generate the next one:</p>

<pre> use CPS::Functional qw( kunfold );
 
 kunfold(
    [ 2, 3 ],
    sub {
       my ( $vals, $kmore, $kdone ) = @_;
 
       return $kdone-&gt;() if @$vals &gt;= 50;
 
       PRIME: for( my $n = $vals-&gt;[-1] + 2; ; $n += 2 ) {
          $n % $_ == 0 and next PRIME for @$vals;
 
          push @$vals, $n;
          return $kmore-&gt;( $vals, $n );
       }
    },
    sub {
       my @primes = ( 2, 3, @_ );
       print &quot;Primes are @primes\n&quot;;
    }
 );
</pre> <h3>Forward-reading Program Flow</h3>
<p>One side benefit of the CPS control-flow methods which is unassociated with asynchronous operation, is that the flow of data reads in a more natural left-to-right direction, instead of the right-to-left flow in functional style. Compare</p>

<pre> sub square { $_ * $_ }
 sub add { $a + $b }
 print reduce( \&amp;add, map( square, primes(10) ) );
</pre>
<p>(because &quot;map&quot; is a language builtin but &quot;reduce&quot; is a function with &quot;(&amp;)&quot; prototype, it has a different way to pass in the named functions)</p>
<p>with</p>

<pre> my $ksquare = liftk { $_[0] * $_[0] };
 my $kadd = liftk { $_[0] + $_[1] };
 kprimes 10, sub {
    kmap \@_, $ksquare, sub {
       kfoldl \@_, $kadd, sub {
          print $_[0];
       }
    }
 };
</pre>
<p>This translates roughly to a functional vs imperative way to describe the problem:</p>

<pre> Print the sum of the squares of the first 10 primes.
 Take the first 10 primes. Square them. Sum them. Print.
</pre>
<p>Admittedly the closure creation somewhat clouds the point in this small example, but in a larger example, the real problem-solving logic would be larger, and stand out more clearly against the background boilerplate.</p> <h2>SEE ALSO</h2>
<dl> 
<dt>•</dt> 
<dd>CPS - manage flow of control in Continuation-Passing Style</dd>
</dl> <h2>AUTHOR</h2>
<p>Paul Evans &lt;leonerd@leonerd.org.uk&gt;</p>
