---
title: "Catmandu::ArrayIterator(3)"
name: "catmandu-arrayiterator"
section: "3"
letter: "c"
url: "/docs/linux/man/3-catmandu-arrayiterator/"
description: "Catmandu::ArrayIterator – Convert an arrayref to an Iterable object"
---

<p>Catmandu::ArrayIterator – Convert an arrayref to an Iterable object</p> <h2>SYNOPSIS</h2>
<pre><code>    use Catmandu::ArrayIterator;
    my $it = Catmandu::ArrayIterator-&gt;new([{n =&gt; 1}, {n =&gt; 2}, {n =&gt; 3}]);
    $it-&gt;each( sub {
        my $item = $_[0];
        # Very complicated routine
      ...
    });
    $it-&gt;[0];
    # =&gt; {n =&gt; 1}
    $it-&gt;first;
    # =&gt; {n =&gt; 1}
    $it-&gt;map(sub { $_[0]-&gt;{n} + 1 })-&gt;to_array;
    # =&gt; [2, 3, 4]
    $it-&gt;count
    # =&gt; 3</code></pre><h2>METHODS</h2> <h3>new($arrayRef)</h3>
<p>Create a new iterator object from $arrayRef.</p> <h3>to_array</h3>
<p>Return all the items in the Iterator as an ARRAY ref.</p> <h3>each(\&amp;callback)</h3>
<p>For each item in the Iterator execute the callback function with the item as first argument. Returns the number of items in the Iterator.</p> <h3>count</h3>
<p>Return the count of all the items in the Iterator.</p> <h3>first</h3>
<p>Return the first item from the Iterator.</p> <h2>SEE ALSO</h2>
<p>Catmandu::Iterable, Catmandu::Iterator</p>
