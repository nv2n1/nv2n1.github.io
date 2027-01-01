---
title: "Sub::HandlesVia::HandlerLibrary::Array(3)"
name: "sub-handlesvia-handlerlibrary-array"
section: "3"
letter: "s"
url: "/docs/linux/man/3-sub-handlesvia-handlerlibrary-array/"
description: "Sub::HandlesVia::HandlerLibrary::Array – library of array-related methods"
---

<p>Sub::HandlesVia::HandlerLibrary::Array – library of array-related methods</p> <h2>SYNOPSIS</h2>
<pre><code>  package My::Class {
    use Moo;
    use Sub::HandlesVia;
    use Types::Standard 'ArrayRef';
    has attr =&gt; (
      is =&gt; 'rwp',
      isa =&gt; ArrayRef,
      handles_via =&gt; 'Array',
      handles =&gt; {
        'my_accessor' =&gt; 'accessor',
        'my_all' =&gt; 'all',
        'my_all_true' =&gt; 'all_true',
        'my_any' =&gt; 'any',
        'my_apply' =&gt; 'apply',
        'my_clear' =&gt; 'clear',
        'my_count' =&gt; 'count',
        'my_delete' =&gt; 'delete',
        'my_elements' =&gt; 'elements',
        'my_first' =&gt; 'first',
        'my_first_index' =&gt; 'first_index',
        'my_flatten' =&gt; 'flatten',
        'my_flatten_deep' =&gt; 'flatten_deep',
        'my_for_each' =&gt; 'for_each',
        'my_for_each_pair' =&gt; 'for_each_pair',
        'my_get' =&gt; 'get',
        'my_grep' =&gt; 'grep',
        'my_head' =&gt; 'head',
        'my_indexed' =&gt; 'indexed',
        'my_insert' =&gt; 'insert',
        'my_is_empty' =&gt; 'is_empty',
        'my_join' =&gt; 'join',
        'my_map' =&gt; 'map',
        'my_max' =&gt; 'max',
        'my_maxstr' =&gt; 'maxstr',
        'my_min' =&gt; 'min',
        'my_minstr' =&gt; 'minstr',
        'my_natatime' =&gt; 'natatime',
        'my_not_all_true' =&gt; 'not_all_true',
        'my_pairfirst' =&gt; 'pairfirst',
        'my_pairgrep' =&gt; 'pairgrep',
        'my_pairkeys' =&gt; 'pairkeys',
        'my_pairmap' =&gt; 'pairmap',
        'my_pairs' =&gt; 'pairs',
        'my_pairvalues' =&gt; 'pairvalues',
        'my_pick_random' =&gt; 'pick_random',
        'my_pop' =&gt; 'pop',
        'my_print' =&gt; 'print',
        'my_product' =&gt; 'product',
        'my_push' =&gt; 'push',
        'my_reduce' =&gt; 'reduce',
        'my_reductions' =&gt; 'reductions',
        'my_reset' =&gt; 'reset',
        'my_reverse' =&gt; 'reverse',
        'my_sample' =&gt; 'sample',
        'my_set' =&gt; 'set',
        'my_shallow_clone' =&gt; 'shallow_clone',
        'my_shift' =&gt; 'shift',
        'my_shuffle' =&gt; 'shuffle',
        'my_shuffle_in_place' =&gt; 'shuffle_in_place',
        'my_sort' =&gt; 'sort',
        'my_sort_in_place' =&gt; 'sort_in_place',
        'my_splice' =&gt; 'splice',
        'my_sum' =&gt; 'sum',
        'my_tail' =&gt; 'tail',
        'my_uniq' =&gt; 'uniq',
        'my_uniq_in_place' =&gt; 'uniq_in_place',
        'my_uniqnum' =&gt; 'uniqnum',
        'my_uniqnum_in_place' =&gt; 'uniqnum_in_place',
        'my_uniqstr' =&gt; 'uniqstr',
        'my_uniqstr_in_place' =&gt; 'uniqstr_in_place',
        'my_unshift' =&gt; 'unshift',
      },
    );
  }</code></pre><h2>DESCRIPTION</h2>
<p>This is a library of methods for Sub::HandlesVia.</p> <h2>DELEGATABLE METHODS</h2> <h3>&quot;accessor( $index, $value? )&quot;</h3>
<p>Arguments: <b>Int</b>, <b>Optional[Any]</b>.</p>
<p>Acts like &quot;get&quot; if given just an index, or &quot;set&quot; if given an index and value.</p>

<pre>  my $object = My::Class-&gt;new( attr =&gt; [ 'foo', 'bar', 'baz' ] );
  $object-&gt;my_accessor( 1, 'quux' );
  say Dumper( $object-&gt;attr ); ## ==&gt; [ 'foo', 'quux', 'baz' ]
  say $object-&gt;my_accessor( 2 ); ## ==&gt; 'baz'
</pre> <h3>all()</h3>
<p>All elements in the array, in list context.</p>

<pre>  my $object = My::Class-&gt;new( attr =&gt; [ 'foo', 'bar' ] );
  my @list = $object-&gt;my_all;
  say Dumper( \@list ); ## ==&gt; [ 'foo', 'bar' ]
</pre> <h3>all_true( $coderef )</h3>
<p>Arguments: <b>CodeRef</b>.</p>
<p>Like List::Util::all().</p> <h3>any( $coderef )</h3>
<p>Arguments: <b>CodeRef</b>.</p>
<p>Like List::Util::any().</p>

<pre>  my $object = My::Class-&gt;new( attr =&gt; [ 'foo', 'bar', 'baz' ] );
  my $truth  = $object-&gt;my_any( sub { /a/ } );
  say $truth; ## ==&gt; true
</pre> <h3>apply( $coderef )</h3>
<p>Arguments: <b>CodeRef</b>.</p>
<p>Executes the coderef (which should modify $_) against each element of the array; returns the resulting array in list context.</p> <h3>clear()</h3>
<p>Empties the array.</p>

<pre>  my $object = My::Class-&gt;new( attr =&gt; [ 'foo' ] );
  $object-&gt;my_clear;
  say Dumper( $object-&gt;attr ); ## ==&gt; []
</pre> <h3>count()</h3>
<p>The number of elements in the referenced array.</p>

<pre>  my $object = My::Class-&gt;new( attr =&gt; [ 'foo', 'bar' ] );
  say $object-&gt;my_count; ## ==&gt; 2
</pre> <h3>delete( $index )</h3>
<p>Arguments: <b>Int</b>.</p>
<p>Removes the indexed element from the array and returns it. Elements after it will be &quot;moved up&quot;.</p> <h3>elements()</h3>
<p>All elements in the array, in list context. (Essentially the same as &quot;all&quot;.)</p>

<pre>  my $object = My::Class-&gt;new( attr =&gt; [ 'foo', 'bar' ] );
  my @list = $object-&gt;my_elements;
  say Dumper( \@list ); ## ==&gt; [ 'foo', 'bar' ]
</pre> <h3>first( $coderef )</h3>
<p>Arguments: <b>CodeRef</b>.</p>
<p>Like List::Util::first().</p>

<pre>  my $object = My::Class-&gt;new( attr =&gt; [ 'foo', 'bar', 'baz' ] );
  my $found  = $object-&gt;my_first( sub { /a/ } );
  say $found; ## ==&gt; 'bar'
</pre> <h3>first_index( $coderef )</h3>
<p>Arguments: <b>CodeRef</b>.</p>
<p>Like List::MoreUtils::first_index().</p>

<pre>  my $object = My::Class-&gt;new( attr =&gt; [ 'foo', 'bar', 'baz' ] );
  my $found  = $object-&gt;my_first_index( sub { /z$/ } );
  say $found; ## ==&gt; 2
</pre> <h3>flatten()</h3>
<p>All elements in the array, in list context. (Essentially the same as &quot;all&quot;.)</p>

<pre>  my $object = My::Class-&gt;new( attr =&gt; [ 'foo', 'bar' ] );
  my @list = $object-&gt;my_flatten;
  say Dumper( \@list ); ## ==&gt; [ 'foo', 'bar' ]
</pre> <h3>flatten_deep( $depth? )</h3>
<p>Arguments: <b>Optional[Int]</b>.</p>
<p>Flattens the arrayref into a list, including any nested arrayrefs. (Has the potential to loop infinitely.)</p>

<pre>  my $object = My::Class-&gt;new( attr =&gt; [ 'foo', [ 'bar', [ 'baz' ] ] ] );
  say Dumper( [ $object-&gt;my_flatten_deep ] ); ## ==&gt; [ 'foo', 'bar', 'baz' ]
  my $object2 = My::Class-&gt;new( attr =&gt; [ 'foo', [ 'bar', [ 'baz' ] ] ] );
  say Dumper( [ $object-&gt;my_flatten_deep(1) ] ); ## ==&gt; [ 'foo', 'bar', [ 'baz' ] ]
</pre> <h3>for_each( $coderef )</h3>
<p>Arguments: <b>CodeRef</b>.</p>
<p>Chainable method which executes the coderef on each element of the array. The coderef will be passed two values: the element and its index. The element will also be available as $_.</p>

<pre>  my $object = My::Class-&gt;new( attr =&gt; [ 'foo', 'bar', 'baz' ] );
  $object-&gt;my_for_each( sub { say &quot;Item $_[1] is $_[0].&quot; } );
</pre> <h3>for_each_pair( $coderef )</h3>
<p>Arguments: <b>CodeRef</b>.</p>
<p>Chainable method which executes the coderef on each pair of elements in the array. The coderef will be passed the two elements.</p> <h3>get( $index )</h3>
<p>Arguments: <b>Int</b>.</p>
<p>Returns a single element from the array by index.</p>

<pre>  my $object = My::Class-&gt;new( attr =&gt; [ 'foo', 'bar', 'baz' ] );
  say $object-&gt;my_get(  0 ); ## ==&gt; 'foo'
  say $object-&gt;my_get(  1 ); ## ==&gt; 'bar'
  say $object-&gt;my_get( -1 ); ## ==&gt; 'baz'
</pre> <h3>grep( $coderef )</h3>
<p>Arguments: <b>CodeRef</b>.</p>
<p>Like &quot;grep&quot; from perlfunc.</p> <h3>head( $count )</h3>
<p>Arguments: <b>Int</b>.</p>
<p>Returns the first $count elements of the array in list context.</p> <h3>indexed()</h3>
<p>Like &quot;indexed&quot; from builtin.</p> <h3>&quot;insert( $index, $value )&quot;</h3>
<p>Arguments: <b>Int</b>, <b>Any</b>.</p>
<p>Inserts a value into the array with the given index. Elements after it will be &quot;moved down&quot;.</p>

<pre>  my $object = My::Class-&gt;new( attr =&gt; [ 'foo', 'bar', 'baz' ] );
  $object-&gt;my_insert( 1, 'quux' );
  say Dumper( $object-&gt;attr ); ## ==&gt; [ 'foo', 'quux', 'bar', 'baz' ]
</pre> <h3>is_empty()</h3>
<p>Boolean indicating if the referenced array is empty.</p>

<pre>  my $object = My::Class-&gt;new( attr =&gt; [ 'foo', 'bar' ] );
  say $object-&gt;my_is_empty; ## ==&gt; false
  $object-&gt;_set_attr( [] );
  say $object-&gt;my_is_empty; ## ==&gt; true
</pre> <h3>join( $with? )</h3>
<p>Arguments: <b>Optional[Str]</b>.</p>
<p>Returns a string joining all the elements in the array; if $with is omitted, defaults to a comma.</p>

<pre>  my $object = My::Class-&gt;new( attr =&gt; [ 'foo', 'bar', 'baz' ] );
  say $object-&gt;my_join;        ## ==&gt; 'foo,bar,baz'
  say $object-&gt;my_join( '|' ); ## ==&gt; 'foo|bar|baz'
</pre> <h3>map( $coderef )</h3>
<p>Arguments: <b>CodeRef</b>.</p>
<p>Like &quot;map&quot; from perlfunc.</p> <h3>max()</h3>
<p>Like List::Util::max().</p> <h3>maxstr()</h3>
<p>Like List::Util::maxstr().</p> <h3>min()</h3>
<p>Like List::Util::min().</p> <h3>minstr()</h3>
<p>Like List::Util::minstr().</p> <h3>&quot;natatime( $n, $callback? )&quot;</h3>
<p>Arguments: <b>Int</b>, <b>Optional[CodeRef]</b>.</p>
<p>Given just a number, returns an iterator which reads that many elements from the array at a time. If also given a callback, calls the callback repeatedly with those values.</p>

<pre>  my $object = My::Class-&gt;new( attr =&gt; [ 'foo', 'bar', 'baz' ] );
  my $iter   = $object-&gt;my_natatime( 2 );
  say Dumper( [ $iter-&gt;() ] ); ## ==&gt; [ 'foo', 'bar' ]
  say Dumper( [ $iter-&gt;() ] ); ## ==&gt; [ 'baz' ]
</pre> <h3>not_all_true( $coderef )</h3>
<p>Arguments: <b>CodeRef</b>.</p>
<p>Like List::Util::notall().</p> <h3>pairfirst( $coderef )</h3>
<p>Arguments: <b>CodeRef</b>.</p>
<p>Like List::Util::pairfirst().</p> <h3>pairgrep( $coderef )</h3>
<p>Arguments: <b>CodeRef</b>.</p>
<p>Like List::Util::pairgrep().</p> <h3>pairkeys()</h3>
<p>Like List::Util::pairkeys().</p> <h3>pairmap( $coderef )</h3>
<p>Arguments: <b>CodeRef</b>.</p>
<p>Like List::Util::pairmap().</p> <h3>pairs()</h3>
<p>Like List::Util::pairs().</p> <h3>pairvalues()</h3>
<p>Like List::Util::pairvalues().</p> <h3>pick_random( $count )</h3>
<p>Arguments: <b>Optional[Int]</b>.</p>
<p>If no $count is given, returns one element of the array at random. If $count is given, creates a new array with that many random elements from the original array (or fewer if the original array is not long enough) and returns that as an arrayref or list depending on context</p> <h3>pop()</h3>
<p>Removes the last element from the array and returns it.</p>

<pre>  my $object = My::Class-&gt;new( attr =&gt; [ 'foo', 'bar', 'baz' ] );
  say $object-&gt;my_pop; ## ==&gt; 'baz'
  say $object-&gt;my_pop; ## ==&gt; 'bar'
  say Dumper( $object-&gt;attr ); ## ==&gt; [ 'foo' ]
</pre> <h3>&quot;print( $fh?, $with? )&quot;</h3>
<p>Arguments: <b>Optional[FileHandle]</b>, <b>Optional[Str]</b>.</p>
<p>Prints a string joining all the elements in the array; if $fh is omitted, defaults to STDOUT; if $with is omitted, defaults to a comma.</p> <h3>product()</h3>
<p>Like List::Util::product().</p> <h3>push( @values )</h3>
<p>Adds elements to the end of the array.</p>

<pre>  my $object = My::Class-&gt;new( attr =&gt; [ 'foo' ] );
  $object-&gt;my_push( 'bar', 'baz' );
  say Dumper( $object-&gt;attr ); ## ==&gt; [ 'foo', 'bar', 'baz' ]
</pre> <h3>reduce( $coderef )</h3>
<p>Arguments: <b>CodeRef</b>.</p>
<p>Like List::Util::reduce().</p> <h3>reductions( $coderef )</h3>
<p>Arguments: <b>CodeRef</b>.</p>
<p>Like List::Util::reductions().</p> <h3>reset()</h3>
<p>Resets the attribute to its default value, or an empty arrayref if it has no default.</p>

<pre>  my $object = My::Class-&gt;new( attr =&gt; [ 'foo', 'bar', 'baz' ] );
  $object-&gt;my_reset;
  say Dumper( $object-&gt;attr ); ## ==&gt; []
</pre> <h3>reverse()</h3>
<p>Returns the reversed array in list context.</p> <h3>sample( $count )</h3>
<p>Arguments: <b>Int</b>.</p>
<p>Like List::Util::sample().</p> <h3>&quot;set( $index, $value )&quot;</h3>
<p>Arguments: <b>Int</b>, <b>Any</b>.</p>
<p>Sets the element with the given index to the supplied value.</p>

<pre>  my $object = My::Class-&gt;new( attr =&gt; [ 'foo', 'bar', 'baz' ] );
  $object-&gt;my_set( 1, 'quux' );
  say Dumper( $object-&gt;attr ); ## ==&gt; [ 'foo', 'quux', 'baz' ]
</pre> <h3>shallow_clone()</h3>
<p>Creates a new arrayref with the same elements as the original.</p> <h3>shift()</h3>
<p>Removes an element from the start of the array and returns it.</p>

<pre>  my $object = My::Class-&gt;new( attr =&gt; [ 'foo', 'bar', 'baz' ] );
  say $object-&gt;my_shift; ## ==&gt; 'foo'
  say $object-&gt;my_shift; ## ==&gt; 'bar'
  say Dumper( $object-&gt;attr ); ## ==&gt; [ 'baz' ]
</pre> <h3>shuffle()</h3>
<p>Returns the array in a random order; can be called in list context or scalar context and will return an arrayref in the latter case.</p> <h3>shuffle_in_place()</h3>
<p>Rearranges the array in a random order, and changes the attribute to point to the new order.</p> <h3>sort( $coderef? )</h3>
<p>Arguments: <b>Optional[CodeRef]</b>.</p>
<p>Like &quot;sort&quot; from perlfunc.</p> <h3>sort_in_place( $coderef? )</h3>
<p>Arguments: <b>Optional[CodeRef]</b>.</p>
<p>Like &quot;sort&quot; from perlfunc, but changes the attribute to point to the newly sorted array.</p> <h3>&quot;splice( $index, $length, @values )&quot;</h3>
<p>Like &quot;splice&quot; from perlfunc.</p> <h3>sum()</h3>
<p>Like List::Util::sum0().</p> <h3>tail( $count )</h3>
<p>Arguments: <b>Int</b>.</p>
<p>Returns the last $count elements of the array in list context.</p> <h3>uniq()</h3>
<p>Returns the array filtered to remove duplicates; can be called in list context or scalar context and will return an arrayref in the latter case.</p> <h3>uniq_in_place()</h3>
<p>Filters the array to remove duplicates, and changes the attribute to point to the filtered array.</p> <h3>uniqnum()</h3>
<p>Returns the array filtered to remove duplicates numerically; can be called in list context or scalar context and will return an arrayref in the latter case.</p> <h3>uniqnum_in_place()</h3>
<p>Filters the array to remove duplicates numerically, and changes the attribute to point to the filtered array.</p> <h3>uniqstr()</h3>
<p>Returns the array filtered to remove duplicates stringwise; can be called in list context or scalar context and will return an arrayref in the latter case.</p> <h3>uniqstr_in_place()</h3>
<p>Filters the array to remove duplicates stringwise, and changes the attribute to point to the filtered array.</p> <h3>unshift( @values )</h3>
<p>Adds an element to the start of the array.</p>

<pre>  my $object = My::Class-&gt;new( attr =&gt; [ 'foo' ] );
  $object-&gt;my_unshift( 'bar', 'baz' );
  say Dumper( $object-&gt;attr ); ## ==&gt; [ 'bar', 'baz', 'foo' ]
</pre> <h2>SHORTCUT CONSTANTS</h2>
<p>This module provides some shortcut constants for indicating a list of delegations.</p>

<pre>  package My::Class {
    use Moo;
    use Sub::HandlesVia;
    use Sub::HandlesVia::HandlerLibrary::Array qw( HandleQueue );
    
    has things =&gt; (
      is          =&gt; 'ro',
      handles_via =&gt; 'Array',
      handles     =&gt; HandleQueue,
      default     =&gt; sub { [] },
    );
  }
</pre>
<p>These shortcuts can be combined using the &quot; | &quot; operator.</p>

<pre>    has things =&gt; (
      is          =&gt; 'ro',
      handles_via =&gt; 'Array',
      handles     =&gt; HandleQueue | HandleStack,
      default     =&gt; sub { [] },
    );
</pre> <h3>&quot;HandleQueue&quot;</h3>
<p>Creates delegations named like &quot;things_is_empty&quot;, &quot;things_size&quot;, &quot;things_enqueue&quot;, &quot;things_dequeue&quot;, and &quot;things_peek&quot;.</p> <h3>&quot;HandleStack&quot;</h3>
<p>Creates delegations named like &quot;things_is_empty&quot;, &quot;things_size&quot;, &quot;things_push&quot;, &quot;things_pop&quot;, and &quot;things_peek&quot;.</p> <h2>EXTENDED EXAMPLES</h2> <h3>Using for_each</h3>
<pre>  use strict;
  use warnings;
  
  package My::Plugin {
    use Moo::Role;
    sub initialize {}
    sub finalize {}
  }
  
  package My::Processor {
    use Moo;
    use Sub::HandlesVia;
    use Types::Standard qw( ArrayRef ConsumerOf );
    
    has plugins =&gt; (
      is =&gt; 'ro',
      isa =&gt; ArrayRef[ ConsumerOf['My::Plugin'] ],
      handles_via =&gt; 'Array',
      handles =&gt; {
        add_plugin =&gt; 'push',
        plugin_do =&gt; 'for_each',
      },
      default =&gt; sub { [] },
    );
    
    sub _do_stuff {
      return;
    }
    
    sub run_process {
      my ( $self, @args ) = @_;
      $self-&gt;plugin_do( sub {
        my $plugin = shift;
        $plugin-&gt;initialize( $self, @args );
      } );
      $self-&gt;_do_stuff( @args );
      $self-&gt;plugin_do( sub {
        my $plugin = shift;
        $plugin-&gt;finalize( $self, @args );
      } );
    }
  }
  
  my $p = My::Processor-&gt;new();
  
  package My::Plugin::Noisy {
    use Moo; with 'My::Plugin';
    sub initialize {
      my ( $self, $processor, @args ) = @_;
      say &quot;initialize @args&quot;; ## ==&gt; 'initialize 1 2 3'
    }
    sub finalize {
      my ( $self, $processor, @args ) = @_;
      say &quot;finalize @args&quot;; ## ==&gt; 'finalize 1 2 3'
    }
  }
  
  $p-&gt;add_plugin( My::Plugin::Noisy-&gt;new );
  
  $p-&gt;run_process( 1, 2, 3 );
</pre> <h3>Job queue using push and shift</h3>
<pre>  use strict;
  use warnings;
  use Try::Tiny;
  
  package My::JobQueue {
    use Moo;
    use Sub::HandlesVia;
    use Types::Standard qw( Bool ArrayRef CodeRef HasMethods is_Object );
    use Try::Tiny;
    
    has auto_requeue =&gt; (
      is =&gt; 'ro',
      isa =&gt; Bool,
      default =&gt; 0,
    );
    
    has jobs =&gt; (
      is =&gt; 'ro',
      isa =&gt; ArrayRef[ CodeRef | HasMethods['run'] ],
      handles_via =&gt; 'Array',
      handles =&gt; {
        add_job =&gt; 'push',
        _get_job =&gt; 'shift',
        is_empty =&gt; 'is_empty',
      },
      default =&gt; sub { [] },
    );
    
    sub _handle_failed_job {
      my ( $self, $job ) = @_;
      $self-&gt;add_job( $job ) if $self-&gt;auto_requeue;
    }
    
    sub run_jobs {
      my $self = shift;
      while ( not $self-&gt;is_empty ) {
        my $job = $self-&gt;_get_job;
        try {
          is_Object($job) ? $job-&gt;run() : $job-&gt;();
        }
        catch {
          $self-&gt;_handle_failed_job( $job );
        };
      }
    }
  }
  
  my $q = My::JobQueue-&gt;new();
  
  my $str = '';
  $q-&gt;add_job( sub { $str .= 'A' } );
  $q-&gt;add_job( sub { $str .= 'B' } );
  $q-&gt;add_job( sub { $str .= 'C' } );
  
  $q-&gt;run_jobs;
  
  say $str; ## ==&gt; 'ABC'
  
  # Attempt to push invalid value on the queue
  #
  try {
    $q-&gt;add_job( &quot;jobs cannot be strings&quot; );
  }
  catch {
    say $q-&gt;is_empty;  ## ==&gt; true
  };
</pre> <h2>BUGS</h2>
<p>Please report any bugs to &lt;https://github.com/tobyink/p5-sub-handlesvia/issues&gt;.</p> <h2>SEE ALSO</h2>
<p>Sub::HandlesVia.</p> <h2>AUTHOR</h2>
<p>Toby Inkster &lt;tobyink@cpan.org&gt;.</p> <h2>COPYRIGHT AND LICENCE</h2>
<p>This software is copyright (c) 2020, 2022 by Toby Inkster.</p>
<p>This is free software; you can redistribute it and/or modify it under the same terms as the Perl 5 programming language system itself.</p> <h2>DISCLAIMER OF WARRANTIES</h2>
<p>THIS PACKAGE IS PROVIDED &quot;AS IS&quot; AND WITHOUT ANY EXPRESS OR IMPLIED WARRANTIES, INCLUDING, WITHOUT LIMITATION, THE IMPLIED WARRANTIES OF MERCHANTIBILITY AND FITNESS FOR A PARTICULAR PURPOSE.</p>
