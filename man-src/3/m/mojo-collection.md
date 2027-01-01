---
title: "Mojo::Collection(3)"
name: "mojo-collection"
section: "3"
letter: "m"
url: "/docs/linux/man/3-mojo-collection/"
description: "Mojo::Collection – Collection"
---

<p>Mojo::Collection – Collection</p> <h2>SYNOPSIS</h2>
<pre><code>  use Mojo::Collection;
  # Manipulate collection
  my $collection = Mojo::Collection-&gt;new(qw(just works));
  unshift @$collection, 'it';
  say $collection-&gt;join("\n");
  # Chain methods
  $collection-&gt;map(sub { ucfirst })-&gt;shuffle-&gt;each(sub ($word, $num) {
    say "$num: $word";
  });
  # Use the alternative constructor
  use Mojo::Collection qw(c);
  c(qw(a b c))-&gt;join('/')-&gt;url_escape-&gt;say;</code></pre><h2>DESCRIPTION</h2>
<p>Mojo::Collection is an array-based container for collections.</p>

<pre>  # Access array directly to manipulate collection
  my $collection = Mojo::Collection-&gt;new(1 .. 25);
  $collection-&gt;[23] += 100;
  say for @$collection;
</pre> <h2>FUNCTIONS</h2>
<p>Mojo::Collection implements the following functions, which can be imported individually.</p> <h3>c</h3>
<pre>  my $collection = c(1, 2, 3);
</pre>
<p>Construct a new array-based Mojo::Collection object.</p> <h2>METHODS</h2>
<p>Mojo::Collection implements the following methods.</p> <h3>TO_JSON</h3>
<pre>  my $array = $collection-&gt;TO_JSON;
</pre>
<p>Alias for &quot;to_array&quot;.</p> <h3>compact</h3>
<pre>  my $new = $collection-&gt;compact;
</pre>
<p>Create a new collection with all elements that are defined and not an empty string.</p>

<pre>  # &quot;0, 1, 2, 3&quot;
  c(0, 1, undef, 2, '', 3)-&gt;compact-&gt;join(', ');
</pre> <h3>each</h3>
<pre>  my @elements = $collection-&gt;each;
  $collection  = $collection-&gt;each(sub {...});
</pre>
<p>Evaluate callback for each element in collection, or return all elements as a list if none has been provided. The element will be the first argument passed to the callback, and is also available as $_.</p>

<pre>  # Make a numbered list
  $collection-&gt;each(sub ($e, $num) {
    say &quot;$num: $e&quot;;
  });
</pre> <h3>first</h3>
<pre>  my $first = $collection-&gt;first;
  my $first = $collection-&gt;first(qr/foo/);
  my $first = $collection-&gt;first(sub {...});
  my $first = $collection-&gt;first('some_method');
  my $first = $collection-&gt;first('some_method', @args);
</pre>
<p>Evaluate regular expression/callback for, or call method on, each element in collection and return the first one that matched the regular expression, or for which the callback/method returned true. The element will be the first argument passed to the callback, and is also available as $_.</p>

<pre>  # Longer version
  my $first = $collection-&gt;first(sub { $_-&gt;some_method(@args) });
  # Find first value that contains the word &quot;mojo&quot;
  my $interesting = $collection-&gt;first(qr/mojo/i);
  # Find first value that is greater than 5
  my $greater = $collection-&gt;first(sub { $_ &gt; 5 });
</pre> <h3>flatten</h3>
<pre>  my $new = $collection-&gt;flatten;
</pre>
<p>Flatten nested collections/arrays recursively and create a new collection with all elements.</p>

<pre>  # &quot;1, 2, 3, 4, 5, 6, 7&quot;
  c(1, [2, [3, 4], 5, [6]], 7)-&gt;flatten-&gt;join(', ');
</pre> <h3>grep</h3>
<pre>  my $new = $collection-&gt;grep(qr/foo/);
  my $new = $collection-&gt;grep(sub {...});
  my $new = $collection-&gt;grep('some_method');
  my $new = $collection-&gt;grep('some_method', @args);
</pre>
<p>Evaluate regular expression/callback for, or call method on, each element in collection and create a new collection with all elements that matched the regular expression, or for which the callback/method returned true. The element will be the first argument passed to the callback, and is also available as $_.</p>

<pre>  # Longer version
  my $new = $collection-&gt;grep(sub { $_-&gt;some_method(@args) });
  # Find all values that contain the word &quot;mojo&quot;
  my $interesting = $collection-&gt;grep(qr/mojo/i);
  # Find all values that are greater than 5
  my $greater = $collection-&gt;grep(sub { $_ &gt; 5 });
</pre> <h3>head</h3>
<pre>  my $new = $collection-&gt;head(4);
  my $new = $collection-&gt;head(-2);
</pre>
<p>Create a new collection with up to the specified number of elements from the beginning of the collection. A negative number will count from the end.</p>

<pre>  # &quot;A B C&quot;
  c('A', 'B', 'C', 'D', 'E')-&gt;head(3)-&gt;join(' ');
  # &quot;A B&quot;
  c('A', 'B', 'C', 'D', 'E')-&gt;head(-3)-&gt;join(' ');
</pre> <h3>join</h3>
<pre>  my $stream = $collection-&gt;join;
  my $stream = $collection-&gt;join(&quot;\n&quot;);
</pre>
<p>Turn collection into Mojo::ByteStream.</p>

<pre>  # Join all values with commas
  $collection-&gt;join(', ')-&gt;say;
</pre> <h3>last</h3>
<pre>  my $last = $collection-&gt;last;
</pre>
<p>Return the last element in collection.</p> <h3>map</h3>
<pre>  my $new = $collection-&gt;map(sub {...});
  my $new = $collection-&gt;map('some_method');
  my $new = $collection-&gt;map('some_method', @args);
</pre>
<p>Evaluate callback for, or call method on, each element in collection and create a new collection from the results. The element will be the first argument passed to the callback, and is also available as $_.</p>

<pre>  # Longer version
  my $new = $collection-&gt;map(sub { $_-&gt;some_method(@args) });
  # Append the word &quot;mojo&quot; to all values
  my $mojoified = $collection-&gt;map(sub { $_ . 'mojo' });
</pre> <h3>new</h3>
<pre>  my $collection = Mojo::Collection-&gt;new(1, 2, 3);
</pre>
<p>Construct a new array-based Mojo::Collection object.</p> <h3>reduce</h3>
<pre>  my $result = $collection-&gt;reduce(sub {...});
  my $result = $collection-&gt;reduce(sub {...}, $initial);
</pre>
<p>Reduce elements in collection with a callback and return its final result, setting $a and $b each time the callback is executed. The first time $a will be set to an optional initial value or the first element in the collection. And from then on $a will be set to the return value of the callback, while $b will always be set to the next element in the collection.</p>

<pre>  # Calculate the sum of all values
  my $sum = $collection-&gt;reduce(sub { $a + $b });
  # Count how often each value occurs in collection
  my $hash = $collection-&gt;reduce(sub { $a-&gt;{$b}++; $a }, {});
</pre> <h3>reverse</h3>
<pre>  my $new = $collection-&gt;reverse;
</pre>
<p>Create a new collection with all elements in reverse order.</p> <h3>shuffle</h3>
<pre>  my $new = $collection-&gt;shuffle;
</pre>
<p>Create a new collection with all elements in random order.</p> <h3>size</h3>
<pre>  my $size = $collection-&gt;size;
</pre>
<p>Number of elements in collection.</p> <h3>sort</h3>
<pre>  my $new = $collection-&gt;sort;
  my $new = $collection-&gt;sort(sub {...});
</pre>
<p>Sort elements based on return value of a callback and create a new collection from the results, setting $a and $b to the elements being compared, each time the callback is executed.</p>

<pre>  # Sort values case-insensitive
  my $case_insensitive = $collection-&gt;sort(sub { uc($a) cmp uc($b) });
</pre> <h3>tail</h3>
<pre>  my $new = $collection-&gt;tail(4);
  my $new = $collection-&gt;tail(-2);
</pre>
<p>Create a new collection with up to the specified number of elements from the end of the collection. A negative number will count from the beginning.</p>

<pre>  # &quot;C D E&quot;
  c('A', 'B', 'C', 'D', 'E')-&gt;tail(3)-&gt;join(' ');
  # &quot;D E&quot;
  c('A', 'B', 'C', 'D', 'E')-&gt;tail(-3)-&gt;join(' ');
</pre> <h3>tap</h3>
<pre>  $collection = $collection-&gt;tap(sub {...});
</pre>
<p>Alias for &quot;tap&quot; in Mojo::Base.</p> <h3>to_array</h3>
<pre>  my $array = $collection-&gt;to_array;
</pre>
<p>Turn collection into array reference.</p> <h3>uniq</h3>
<pre>  my $new = $collection-&gt;uniq;
  my $new = $collection-&gt;uniq(sub {...});
  my $new = $collection-&gt;uniq('some_method');
  my $new = $collection-&gt;uniq('some_method', @args);
</pre>
<p>Create a new collection without duplicate elements, using the string representation of either the elements or the return value of the callback/method to decide uniqueness. Note that &quot;undef&quot; and empty string are treated the same.</p>

<pre>  # Longer version
  my $new = $collection-&gt;uniq(sub { $_-&gt;some_method(@args) });
  # &quot;foo bar baz&quot;
  c('foo', 'bar', 'bar', 'baz')-&gt;uniq-&gt;join(' ');
  # &quot;[[1, 2], [2, 1]]&quot;
  c([1, 2], [2, 1], [3, 2])-&gt;uniq(sub{ $_-&gt;[1] })-&gt;to_array;
</pre> <h3>with_roles</h3>
<pre>  my $new_class = Mojo::Collection-&gt;with_roles('Mojo::Collection::Role::One');
  my $new_class = Mojo::Collection-&gt;with_roles('+One', '+Two');
  $collection   = $collection-&gt;with_roles('+One', '+Two');
</pre>
<p>Alias for &quot;with_roles&quot; in Mojo::Base.</p> <h2>SEE ALSO</h2>
<p>Mojolicious, Mojolicious::Guides, &lt;https://mojolicious.org&gt;.</p>
