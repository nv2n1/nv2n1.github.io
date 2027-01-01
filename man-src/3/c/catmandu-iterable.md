---
title: "Catmandu::Iterable(3)"
name: "catmandu-iterable"
section: "3"
letter: "c"
url: "/docs/linux/man/3-catmandu-iterable/"
description: "Catmandu::Iterable – Base role for all iterable Catmandu classes"
---

<p>Catmandu::Iterable – Base role for all iterable Catmandu classes</p> <h2>SYNOPSIS</h2>
<pre><code>    # Create an example Iterable using the Catmandu::Importer::Mock class
    my $it = Catmandu::Importer::Mock-&gt;new(size =&gt; 10);
    my $array_ref = $it-&gt;to_array;
    my $num       = $it-&gt;count;
    # Loop functions
    $it-&gt;each(sub { print shift-&gt;{n} });
    my $item = $it-&gt;first;
    $it-&gt;rest
       -&gt;each(sub { print shift-&gt;{n} });
    $it-&gt;slice(3,2)
       -&gt;each(sub { print shift-&gt;{n} });
    $it-&gt;take(5)
       -&gt;each(sub { print shift-&gt;{n} });
    $it-&gt;group(5)
       -&gt;each(sub { printf "group of %d items\n" , shift-&gt;count});
    $it-&gt;tap(\&amp;logme)-&gt;tap(\&amp;printme)-&gt;tap(\&amp;mailme)
       -&gt;each(sub { print shift-&gt;{n} });
    my $titles = $it-&gt;pluck('title')-&gt;to_array;
    # Select and loop
    my $item = $it-&gt;detect(sub { shift-&gt;{n} &gt; 5 });
    $it-&gt;select(sub { shift-&gt;{n} &gt; 5})
       -&gt;each(sub { print shift-&gt;{n} });
    $it-&gt;reject(sub { shift-&gt;{n} &gt; 5})
       -&gt;each(sub { print shift-&gt;{n} });
    # Boolean
    if ($it-&gt;any(sub { shift-&gt;{n} &gt; 5}) {
     .. at least one n &gt; 5 ..
    }
    if ($it-&gt;many(sub { shift-&gt;{n} &gt; 5}) {
     .. at least two n &gt; 5 ..
    }
    if ($it-&gt;all(sub { shift-&gt;{n} &gt; 5}) {
     .. all n &gt; 5 ..
    }
    # Modify and summary
    my $it2 = $it-&gt;map(sub { shift-&gt;{n} * 2 });
    my $sum = $it2-&gt;reduce(0,sub {
        my ($prev,$this) = @_;
        $prev + $this;
        });
    my $it3 = $it-&gt;group(2)-&gt;invoke('to_array');
    # Calculate maximum of 'n' field
    my $max = $it-&gt;max(sub {
            shift-&gt;{n};
    });
    # Calculate minimum of 'n' field
    my $in = $it-&gt;min(sub {
            shift-&gt;{n};
    });</code></pre><h2>DESCRIPTION</h2>
<p>The Catmandu::Iterable class provides many list methods to Iterators such as Importers and Exporters. Most of the methods are lazy if the underlying datastream supports it. Beware of idempotence: many iterators contain state information and calls will give different results on a second invocation.</p> <h2>METHODS</h2> <h3>to_array</h3>
<p>Return all the items in the iterator as an array ref.</p> <h3>count</h3>
<p>Return the count of all the items in the iterator.</p> <h3>add_to</h3>
<p>Add all items in the iterator to a Catmandu::Exporter. Returns a true value when the exportwas successful or undef on error.</p>
<p><i>LOOPING</i></p> <h3>each(\&amp;callback)</h3>
<p>For each item in the iterator execute the callback function with the item as first argument. Returns the number of items in the iterator.</p> <h3>first</h3>
<p>Return the first item from the iterator.</p> <h3>rest</h3>
<p>Returns an iterator containing everything except the first item.</p> <h3>slice($index,$length)</h3>
<p>Returns an new iterator starting at the item at $index returning at most &lt;$length&gt; items.</p> <h3>take($num)</h3>
<p>Returns an iterator with the first $num items.</p> <h3>group($num)</h3>
<p>Splits the iterator into new iterators each containing $num items.</p>

<pre>    $it-&gt;group(500)-&gt;each(sub {
        my $group_it = $_[0];
        $group_it-&gt;each(sub {
            my $item = $_[0];
            # ...
        });
    });
</pre>
<p>Note that the group iterators load their items in memory. The last group iterator will contain less than $num item unless the item count is divisible by $num.</p> <h3>interleave(@iterators)</h3>
<p>Returns an iterator which returns the first item of each iterator then the second of each and so on.</p> <h3>contains($data)</h3>
<p>Alias for &quot;includes&quot;.</p> <h3>includes($data)</h3>
<p>return true if any item in the collection is deeply equal to $data.</p> <h3>tap(\&amp;callback)</h3>
<p>Returns a copy of the iterator and executing callback on each item. This method works like the Unix &quot;tee&quot; command. Use this command to peek into an iterable while it is processing results. E.g. you are writing code to process an iterable and wrote something like:</p>

<pre>   $it-&gt;each(sub {
      # Very complicated routine
      ...
   });
</pre>
<p>Now you would like to benchmark this piece of code (how fast are we processing). This can be done by tapping into the iterator and calling a 'benchmark' subroutine in your program that for instance counts the number of items divided by the execution time.</p>

<pre>   $it-&gt;tap(\&amp;benchmark)-&gt;each(sub {
      # Very complicated routine
      ...
   });
   sub benchmark {
       my $item = shift;
       $start ||= time;
       $count++;
       printf &quot;%d recs/sec\n&quot; , $count/(time - $start + 1) if $count % 100 == 0;
   }
</pre>
<p>Note that the &quot;benchmark&quot; method already implements this common case.</p> <h3>every($num, \&amp;callback)</h3>
<p>Similar to &quot;tap&quot;, but only calls the callback every $num times. Useful for benchmarking and sampling.</p> <h3>detect(\&amp;callback)</h3>
<p>Returns the first item for which callback returns a true value.</p> <h3>detect(qr/..../)</h3>
<p>If the iterator contains STRING values, then return the first item which matches the regex.</p> <h3>detect($key =&gt; $val)</h3>
<p>If the iterator contains HASH values, then return the first item where the value of $key is equal to $val.</p> <h3>detect($key =&gt; qr/..../)</h3>
<p>If the iterator contains HASH values, then return the first item where the value of $key matches the regex.</p> <h3>detect($key =&gt; [$val, ...])</h3>
<p>If the iterator contains HASH values, then return the first item where the value of $key is equal to any of the values given.</p> <h3>pluck($key)</h3>
<p>Return an iterator that only contains the values of the given $key.</p> <h3>select(\&amp;callback)</h3>
<p>Returns an iterator containing only items item for which the callback returns a true value.</p> <h3>select(qr/..../)</h3>
<p>If the iterator contains STRING values, then return each item which matches the regex.</p> <h3>select($key =&gt; $val)</h3>
<p>If the iterator contains HASH values, then return each item where the value of $key is equal to $val.</p> <h3>select($key =&gt; qr/..../)</h3>
<p>If the iterator contains HASH values, then return each item where the value of $key matches the regex.</p> <h3>select($key =&gt; [$val, ...])</h3>
<p>If the iterator contains HASH values, then return each item where the value of $key is equal to any of the vals given.</p> <h3>grep( ... )</h3>
<p>Alias for select( ... ).</p> <h3>reject(\&amp;callback)</h3>
<p>Returns an iterator containing each item for which callback returns a false value.</p> <h3>reject(qr/..../)</h3>
<p>If the iterator contains STRING values, then reject every item except those matching the regex.</p> <h3>reject($key =&gt; qr/..../)</h3>
<p>If the iterator contains HASH values, then reject every item for where the value of $key DOESN'T match the regex.</p> <h3>reject($key =&gt; $val)</h3>
<p>If the iterator contains HASH values, then return each item where the value of $key is NOT equal to $val.</p> <h3>reject($key =&gt; [$val, ...])</h3>
<p>If the iterator contains HASH values, then return each item where the value of $key is NOT equal to any of the values given.</p> <h3>sorted</h3>
<p>Returns an iterator with items sorted lexically. Note that sorting requires memory because all items are buffered in a Catmandu::ArrayIterator.</p> <h3>sorted(\&amp;callback)</h3>
<p>Returns an iterator with items sorted by a callback. The callback is expected to returns an integer less than, equal to, or greater than 0. The following code snippets result in equal arrays:</p>

<pre>    $iterator-&gt;sorted(\&amp;callback)-&gt;to_array
    [ sort \&amp;callback @{ $iterator-&gt;to_array } ]
</pre> <h3>sorted($key)</h3>
<p>Returns an iterator with items lexically sorted by a key. This is equivalent to sorting with the following callback:</p>

<pre>    $iterator-&gt;sorted(sub { $_[0]-&gt;{$key} cmp $_[1]-&gt;{$key} })
</pre>
<p><i>EXTERNAL ITERATOR</i></p>
<p>Catmandu::Iterable behaves like an internal iterator. &quot;next&quot; and &quot;rewind&quot; allow you to use it like an external iterator.</p> <h3>next</h3>
<p>Each call to &quot;next&quot; will return the next item until the iterator is exhausted, then it will keep returning &quot;undef&quot;.</p>

<pre>    while (my $data = $it-&gt;next) {
      # do stuff
    }
    $it-&gt;next; # returns undef
</pre> <h3>rewind</h3>
<p>Rewind the external iterator to the first item.</p>

<pre>    $it-&gt;next; # =&gt; {n =&gt; 1}
    $it-&gt;next; # =&gt; {n =&gt; 2}
    $it-&gt;next; # =&gt; {n =&gt; 3}
    $it-&gt;rewind
    $it-&gt;next; # =&gt; {n =&gt; 1}
</pre>
<p>Note the the iterator must support this behavior. Many importers are not rewindable.</p>
<p><i>BOOLEAN FUNCTIONS</i></p> <h3>any(\&amp;callback)</h3>
<p>Returns true if at least one item generates a true value when executing callback.</p> <h3>many(\&amp;callback)</h3>
<p>Alias for &quot;many&quot;.</p> <h3>many(\&amp;callback)</h3>
<p>Returns true if at least two items generate a true value when executing callback.</p> <h3>all(\&amp;callback)</h3>
<p>Returns true if all the items generate a true value when executing callback.</p>
<p><i>MAP &amp; REDUCE</i></p> <h3>map(\&amp;callback)</h3>
<p>Returns a new iterator containing for each item the result of the callback. If the callback returns multiple or no items, the resulting iterator will grow or shrink.</p> <h3>fix(...)</h3>
<p>Apply a Catmandu::Fix to each item and return the result as new iterator.</p> <h3>reduce([$start],\&amp;callback)</h3>
<p>For each item in the iterator execute &quot;&amp;callback($prev,$item)&quot; where $prev is the optional $start value or the result of the previous call to callback. Returns the final result of the callback function.</p> <h3>invoke($name)</h3>
<p>Returns an interator were the method $name is called on every object in the iterable. This is a shortcut for &quot;$it-&quot;map(sub { $_[0]-&gt;$name })&gt;.</p> <h3><b>max()</b></h3>
<p>Returns the maximum of an iterator containing only numbers.</p> <h3>max(\&amp;callback)</h3>
<p>Returns the maximum of the numbers returned by executing callback.</p> <h3><b>min()</b></h3>
<p>Returns the minimum of an iterator containing only numbers.</p> <h3>min(\&amp;callback)</h3>
<p>Returns the minimum of the numbers returned by executing callback.</p> <h3><b>benchmark()</b></h3>
<p>Prints the number of records processed per second to STDERR.</p> <h3>format(cols =&gt; ['key', ...], col_sep =&gt; ' | ', header =&gt; 1|0)</h3>
<p>Print the iterator data formatted as a spreadsheet like table. Note that this method will load the whole dataset in memory to calculate column widths. See also Catmandu::Exporter::Table for a more elaborated method of printing iterators in tabular form.</p> <h3>stop_if(\&amp;callback)</h3>
<p>Returns a new iterator thats stops processing if the callback returns false.</p>

<pre>    # stop after encountering 3 frobnitzes
    my $frobnitzes = 0;
    $iterator-&gt;stop_if(sub {
        my $rec = shift;
        $frobnitzes++ if $rec-&gt;{title} =~ /frobnitz/;
        $frobnitzes &gt; 3;
    })-&gt;each(sub {
        my $rec = shift;
        ...
    });
</pre> <h3>run</h3>
<p>Simply invokes the iterator and returns 1 if any records were processed, 0 otherwise.</p>

<pre>    $it = $it-&gt;tap(sub {
        # do something
    });
    $it = $it-&gt;tap(sub {
        # do another thing
    });
    $it-&gt;run
    print 'not empty' if $it-&gt;run;
</pre> <h2>SEE ALSO</h2>
<p>Catmandu::Iterator.</p>
