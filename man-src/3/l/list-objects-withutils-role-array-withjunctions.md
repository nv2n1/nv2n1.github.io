---
title: "List::Objects::WithUtils::Role::Array::WithJunctions(3)"
name: "list-objects-withutils-role-array-withjunctions"
section: "3"
letter: "l"
url: "/docs/linux/man/3-list-objects-withutils-role-array-withjunctions/"
description: "List::Objects::WithUtils::Role::Array::WithJunctions – Add junctions"
---

<p>List::Objects::WithUtils::Role::Array::WithJunctions – Add junctions</p> <h2>SYNOPSIS</h2>
<pre><code>  ## Via List::Objects::WithUtils::Array -&gt;
  use List::Objects::WithUtils 'array';
  my $array = array(qw/ a b c /);
  if ( $array-&gt;any_items eq 'b' ) {
    ...
  }
  if ( $array-&gt;all_items eq 'a' ) {
    ...
  }
  if ( $array-&gt;any_items == qr/^b/ ) {
    ...
  }
  ## As a Role -&gt;
  use Role::Tiny::With;
  with 'List::Objects::WithUtils::Role::Array',
       'List::Objects::WithUtils::Role::Array::WithJunctions';</code></pre><h2>DESCRIPTION</h2>
<p>These methods supply overloaded List::Objects::WithUtils::Array::Junction objects that can be compared with values using normal Perl comparison operators.</p>
<p>Regular expressions can be matched by providing a &quot;qr//&quot; regular expression object to the &quot;==&quot; or &quot;!=&quot; operators.</p>
<p>There is no support for the &quot;~~&quot; experimental smart-match operator.</p>
<p>The junction objects returned are subclasses of List::Objects::WithUtils::Array, allowing manipulation of junctions (of varying degrees of sanity) -- a simple case might be generating a new junction out of an old junction:</p>

<pre>  my $list = array(3, 4, 5);
  if ( (my $anyof = $list-&gt;any_items) &gt; 2 ) {
    my $incr = $anyof-&gt;map(sub { $_[0] + 1 })-&gt;all_items;
    if ( $incr &gt; 6 ) {
      # ...
    }
    # Drop junction magic again:
    my $plain = array( $incr-&gt;all );
  }
</pre> <h3>any_items</h3>
<p>Returns the overloaded <b>any</b> object for the current array; a comparison is true if any items in the array satisfy the condition.</p> <h3>all_items</h3>
<p>Returns the overloaded <b>all</b> object for the current array; a comparison is true only if all items in the array satisfy the condition.</p> <h2>AUTHOR</h2>
<p>Jon Portnoy &lt;avenj@cobaltirc.org&gt;</p>
