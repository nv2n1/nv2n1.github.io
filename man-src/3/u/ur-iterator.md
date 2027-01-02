---
title: "UR::Iterator(3)"
name: "ur-iterator"
section: "3"
letter: "u"
url: "/docs/linux/man/3-ur-iterator/"
description: "UR::Iterator – API for iterating through data"
---

<p>UR::Iterator – API for iterating through data</p> <h2>SYNOPSIS</h2>
<pre><code>  my $iter = UR::Iterator-&gt;create_for_list(1, 2, 3, 4);
  while (my $i = $iter-&gt;next) {
    print $i\n";
  }
  my $mapped_iter = $iter-&gt;map(sub { $_ + 1 });
  while (my $i = $mapped_iter-&gt;next) {
    print "$i\n";
  }</code></pre><h2>DESCRIPTION</h2>
<p>UR::Iterator instances implement the iterator pattern. These objects can be created with either a list of values, or by applying a mapping function to another iterator.</p>
<p>UR::Iterator instances are normal Perl object references, not UR-based objects. They do not live in the Context's object cache, and obey the normal Perl rules about scoping.</p> <h2>METHODS</h2>
<dl> 
<dt>create_for_list</dt> 
<dd> <pre>  $iter = UR::Object::Iterator-&gt;create_for_list(@values);
    </pre> <p>Creates an iterator based on values contained in the given list. This constructor will throw an exception if any of the supplied values is &quot;undef&quot;.</p> </dd> 
<dt>map</dt> 
<dd> <pre>  $new_iter = $iter-&gt;map(sub { $_ + 1 });
    </pre> <p>Creates a new iterator based on an existing iterator. Values returned by this new iterator are based on the values of the existing iterator after going through a mapping function. This new iterator will be exhausted when the original iterator is exhausted.</p> <p>When the mapping function is called, $_ is set to the value obtained from the original iterator.</p> </dd> 
<dt>next</dt> 
<dd> <pre>  $obj = $iter-&gt;next();
    </pre> <p>Return the next object matching the iterator's rule. When there are no more matching objects, it returns undef.</p> </dd> 
<dt>peek</dt> 
<dd> <pre>  $obj = $iter-&gt;peek();
    </pre> <p>Return the next object matching the iterator's rule without removing it. The next call to <b>peek()</b> or <b>next()</b> will return the same object. Returns undef if there are no more matching objects.</p> <p>This is useful to test whether a newly created iterator matched anything.</p> </dd> 
<dt>remaining</dt> 
<dd> <pre>  @objs = $iter-&gt;remaining();
    </pre> <p>Return a list of all the objects remaining in the iterator. The list will be empty if there is no more data.</p> </dd>
</dl> <h2>SEE ALSO</h2>
<p>UR::Object::Iterator</p>
