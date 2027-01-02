---
title: "Iterator::Simple(3)"
name: "iterator-simple"
section: "3"
letter: "i"
url: "/docs/linux/man/3-iterator-simple/"
description: "Iterator::Simple – Simple iterator and utilities"
---

<p>Iterator::Simple – Simple iterator and utilities</p> <h2>SYNOPSIS</h2>
<pre><code>  use Iterator::Simple;
  
  sub foo {
    my $max = shift;
    my $i = 0;
    iterator {
      return if $i &gt; $max;
      $i++;
    }
  }
  
  my $iterator = foo(20); # yields 0,1,2, ..., 19, 20;
  $iterator = imap { $_ + 2 } $iterator; # yields 2,3,4,5, ... ,20,21,22
  $iterator = igrep { $_ % 2 } $iterator; # yields 3,5,7,9, ... ,17,19,21
  
  # iterable object
  $iterator = iter([qw(foo bar baz)]); # iterator from array ref
  $iterator = iter(IO::File-&gt;new($filename)); # iterator from GLOB
  
  # filters
  $iterator = ichain($itr1, $itr2); # chain iterators;
  $iterator = izip($itr1, $itr2); # zip iterators;
  $iterator = ienumerate $iterator; # add index;
  
  # general filter
  $iterator = ifilter $iterator, sub {
    return $_ if /^A/;
    return;
  }
  
  # how to iterate
  while(defined($_ = $iterator-&gt;())) {
    print;
  }
  
  while(defined($_ = $iterator-&gt;next)) {
    print;
  }
  
  while(&lt;iterator&gt;) {
    print;
  }</code></pre><h2>DESCRIPTION</h2>
<p>Iterator::Simple is yet another general-purpose iterator utilities.</p>
<p>Rather simple, but powerful and fast iterator.</p> <h2>FUNCTIONS</h2>
<p>Iterator::Simple doesn't export any functions by default. please import them like:</p>

<pre>  use Iterator::Simple qw(iter list imap);
</pre>
<p>For all functions:</p>

<pre>  use Iterator::Simple qw(:all);
</pre>
<dl> 
<dt>iterator { CODE }</dt> 
<dd>Iterator constructor. CODE returns a value on each call, and if it is exhausted, returns undef. Therefore, you cannot yields undefined value as a meaning value. If you want, you could use Iterator module which can do that. <p>Generally, you can implement iterator as a closure like:</p>  <pre>  use Iterator::Simple qw(iterator);
  
  sub fibonacci {
    my($s1, $s2, $max) = @_;
    
    iterator {
      my $rv;
      ($rv, $s1, $s2) = ($s1, $s2, $s1 + $s2);
      return if $rv &gt; $max;
      return $rv;
    }
  }
  
  my $iterator = fiboacci(1, 1, 1000);
    </pre> <p>You can iterate it in several ways:</p> </dd>
</dl> <ul> <li>just call it  <pre>  while(defined($_ = $iterator-&gt;())) {
    print &quot;$_\n&quot;;
  }
    </pre> </li> <li>&quot;next&quot; method  <pre>  while(defined($_ = $iterator-&gt;next)) {
    print &quot;$_\n&quot;;
  }
    </pre> </li> <li>&lt;&gt; operator  <pre>  while(&lt;$iterator&gt;) {
    print &quot;$_\n&quot;;
  }
    </pre> </li>
</ul> 
<dl> 
<dt>is_iterator($object)</dt> 
<dd>If $object is an iterator created by Iterator::Simple, returns true. False otherwise.</dd> 
<dt>iter($object)</dt> 
<dd>This function auto detects what $object is, and automatically turns it into an iterator. Supported objects are:</dd>
</dl> <ul> <li>Iterator made with Iterator::Simple.</li> <li>Object that implements &quot;__iter__&quot; method.</li> <li>Object that overloads '&lt;&gt;' or has &quot;next&quot; method.</li> <li>Object that overloads '&amp;{}'.(as iterator function.)</li> <li>Object that overloads '@{}'.(with &quot;iarray()&quot;)</li> <li>ARRAY reference. (&quot;iarray()&quot;)</li> <li>CODE reference. (as iterator function.)</li> <li>GLOB reference.</li> <li>nothing (&quot;iter()&quot;.) (empty iterator.)</li>
</ul> <p>If it fails to convert, runtime error.</p> <dl> 
<dt>is_iterable($object)</dt> 
<dd>return true if $object can be converted with &quot;iter($object)&quot;</dd> 
<dt>list($object)</dt> 
<dd>This function converts $object into single array referece.</dd>
</dl> <ul> <li>ARRAY reference.</li> <li>GLOB reference.</li> <li>Iterator made with Iterator::Simple.</li> <li>Object that overloads '@{}' operator.</li> <li>Object that implements '__iter__' method.</li> <li>Object that overloads '&lt;&gt;' operator or has &quot;next&quot; method.</li> <li>nothing (i.e. <b>list()</b> returns []);</li>
</ul> <p>If it fails to convert, runtime error.</p>
<p>Note that after &quot;list($iterator)&quot;, that iterator is not usable any more.</p> <dl> 
<dt>imap { CODE } $iterable</dt> 
<dd>This is the iterator version of &quot;map&quot;. Returns an iterator which yields the value from source iterator modified by CODE.</dd> 
<dt>igrep { CODE } $iterable</dt> 
<dd>This is the iterator version of &quot;grep&quot;. Returns an iterator which yields the value from source iterator only when CODE returns true value.</dd> 
<dt>iflatten $iterable</dt> 
<dd>When $iterable yields another iterator, iterate it first.  <pre>  $subitr = iter([10, 11,12]);
  $source = iter([ 1, 2, $subitr, 4]);
  
  $flattened = iflatten $source;
  
  # yields 1, 2, 10, 11, 12, 4.
    </pre> </dd> 
<dt>ifilter $iterable, sub{ CODE }</dt> 
<dd>This is the combination of imap, igrep, iflatten. it supports modify (imap) , skip (igrep), and inflate (iflatten). but it should be faster than combination of them. <p>For example:</p>  <pre>  $combination = iflatten
    imap { $_ eq 'baz' ? iter(['whoa', 'who']) : &quot;:$_:&quot; }
    igrep { $_ ne 'bar' }
    iter [ 'foo', 'bar', 'baz', 'fiz' ];
  $itr = iter [ 'foo', 'bar', 'baz', 'fiz' ];
  $filterd = ifilter $itr, sub {
    return if $_ eq 'bar'; #skip
    return iter(['whoa', 'who']) if $_ eq 'baz'; #inflate
    return &quot;:$_:&quot;; # modify
  };
    </pre> <p>Both of them will yields ':foo:', 'whoa', 'who', ':fiz:'.</p> </dd> 
<dt>ichain($iterable, $iterable2, ...)</dt> 
<dd>This function returns an iterator which chains one or more iterators. Iterates each iterables in order as is, until each iterables are exhausted. <p>Example:</p>  <pre>  $itr1 = iter(['foo', 'bar', 'baz']);
  $itr2 = iter(['hoge', 'hage']);
  
  $chained = ichain($itr1, $itr2);
  
  # yields 'foo', 'bar', 'baz', 'hoge', 'hage'.
    </pre> </dd> 
<dt>ienumerate($iterable)</dt> 
<dd>This function returns an iterator yields like:  <pre>  $ary = iter(['foo', 'bar', 'baz', ... ]);
  
  $iter = ienumerate $ary;
  
  # yields [0, 'foo'], [1, 'bar'], [2, 'baz'], ...
    </pre> </dd> 
<dt>izip($iterable, $iterable2, ...);</dt> 
<dd>Accepts one or more iterables, returns an iterator like:  <pre>  $animals = iter(['dogs', 'cats', 'pigs']);
  $says = iter(['bowwow', 'mew', 'oink']);
  
  $zipped = izip($animals, $says);
  
  # yields ['dogs','bowwow'], ['cats','mew'], ['pigs', 'oink'].
    </pre> <p>Note that when one of source iterables is exhausted, zipped iterator will be exhausted also.</p> </dd> 
<dt>islice($iterable, $start, $end, $step)</dt> 
<dd>Same as islice of itertools in Python. If $end is undef or negative value, it iterates source until it is exhausted. $step defaults to 1. 0 or negative step value is prohibited.  <pre>  $iter = iter([0,1,2,3,4,5,6,7,8,9,10,11,12]);
  
  $sliced = islice($iter, 3, 13, 2);
  # yields 3, 5, 7, 9, 11.
    </pre> </dd> 
<dt>ihead($count, $iterable)</dt> 
<dd> <pre>  islice($iterable, 0, $count, 1);
    </pre> </dd> 
<dt>iskip($count, $iterable)</dt> 
<dd> <pre>  islice($iterable, $count, undef, 1);
    </pre> </dd> 
<dt>iarray($arrayref);</dt> 
<dd>Turns array reference into an iterator. Used in &quot;iter($arrayref)&quot;. You do not have to use this function directly, because &quot;iter($arrayref)&quot; is sufficient.</dd>
</dl> <h2>OO INTERFACE</h2>
<p>Iterator used in Iterator::Simple is just a code reference blessed in Iterator::Simple::Iterator. This class implements several method and overloads some operators.</p>
<dl> 
<dt>Itrator::Simple::Iterator-&gt;new($coderef)</dt> 
<dd>Just bless $coderef in Iterator::Simple::Iterator and returns it.</dd> 
<dt>$iterator-&gt;next</dt> 
<dd>Call underlying code.</dd> 
<dt>$iterator-&gt;__iter__</dt> 
<dd>Returns self. You don't need to use this.</dd> 
<dt>Overloaded operators.</dt> 

</dl> <ul> <li>Read filehandle operator '&lt;&gt;' <p>Overloading '&lt;&gt;' makes this possible like:</p>  <pre>  print while &lt;$iterator&gt;;
    </pre> </li> <li>Pipe.. bit_OR? .. No, pipe!  <pre>  $iterator | $coderef1 | $coderef2;
    </pre> <p>is equivalent to:</p>  <pre>  $iterator-&gt;filter($coderef1)-&gt;filter($coderef2);
    </pre> <p>is equivalent to:</p>  <pre>  ifilter(ifilter($iterator, $coderef1), $coderef2);
    </pre> </li>
</ul> 
<dl> 
<dt>$iterator-&gt;filter($coderef)</dt> 
 
<dt>$iterator-&gt;<b>flatten()</b></dt> 
 
<dt>$iterator-&gt;chain($another, ..)</dt> 
 
<dt>$iterator-&gt;zip($another, ..)</dt> 
 
<dt>$iterator-&gt;<b>enumerate()</b></dt> 
 
<dt>$iterator-&gt;slice($start, $end, $step)</dt> 
 
<dt>$iterator-&gt;head($count)</dt> 
 
<dt>$iterator-&gt;skip($count)</dt> 
<dd>For example, $iterator-&gt;<b>flatten()</b> is equivalent to &quot;iflatten $iterator&quot;.</dd>
</dl> <h2>TIPS</h2>
<p>All iterator transformation function calls &quot;iter&quot; function on all source iterables. So you can pass just array reference, GLOB ref, etc.</p>
<p>These examples completely do the right thing:</p>

<pre>  imap { $_ + 2 } [1, 2, 3, ... ];
  ienumerate(\*STDIN);
  
  # DBIx::Class::ResultSet has 'next' method.
  ifilter $dbic_resultset, sub {CODE};
</pre>
<p>You can implement &quot;__iter__&quot; method on your objects in your application. By doing that, your object will be Iterator::Simple friendly :).</p>
<p>Note that &quot;__iter__&quot; method must return an iterator.</p> <h2>Why Not Iterator.pm</h2>
<p>There is another iterator module in CPAN, named Iterator and Iterator::Util made by Eric J. Roode that is great solution. Why yet another iterator module? The answer is *Speed*. You use iterator because you have too many data to manipulate in memory, therefore iterator could be called thousands of times, speed is important.</p>
<p>For this simple example:</p>

<pre>  use Iterator::Util qw(iarray imap igrep);
  
  for(1 .. 100) {
    my $itr = igrep { $_ % 2 } imap { $_ + 2 } iarray([1 .. 1000]);
    my @result;
    while($itr-&gt;isnt_exhausted) {
      push @result, $itr-&gt;value;
    }
  }
</pre>
<p>meanwhile:</p>

<pre>  use Iterator::Simple qw(iarray imap igrep);
  
  for(1 .. 100) {
    my $itr = igrep { $_ % 2 } imap { $_ + 2 } iarray([1 .. 1000]);
    my @result;
    while(defined($_ = $itr-&gt;())) {
      push @result, $_;
    }
  }
</pre>
<p>Iterator::Simple is about ten times faster!</p>
<p>That is natural because Iterator::Simple iterator is just a code reference, while Iterator.pm iterator is full featured class instance. But Iterator::Simple is sufficient for usual demands.</p>
<p>One of most downside of Iterator::Simple is, you cannot yields undef value as a meaning value, because Iterator::Simple thinks it as a exhausted sign. If you need to do that, you have to yield something which represents undef value.</p>
<p>Also, Iterator::Simple cannot determine iterator is exhausted until next iteration, while Iterator.pm has 'is(nt)_exhausted' method which is useful in some situation.</p> <h2>AUTHOR</h2>
<p>Rintaro Ishizaki &lt;rintaro@cpan.org&gt;</p> <h2>LICENSE</h2>
<p>This library is free software; you can redistribute it and/or modify it under the same terms as Perl itself.</p> <h2>SEE ALSO</h2>
<ul> <li>Iterator - Feature rich another iterator class.</li> <li>Iterator::Util - Utilities which uses Iterator. Many of filter functions are from this module.</li>
</ul>
