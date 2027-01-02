---
title: "Net::CLI::Interact::Role::Iterator(3)"
name: "net-cli-interact-role-iterator"
section: "3"
letter: "n"
url: "/docs/linux/man/3-net-cli-interact-role-iterator/"
description: "Net::CLI::Interact::Role::Iterator – Array-based Iterator"
---

<p>Net::CLI::Interact::Role::Iterator – Array-based Iterator</p> <h2>SYNOPSIS</h2>
<pre><code> my $count = $iter-&gt;count;
 $iter-&gt;reset;
 while ( $iter-&gt;has_next ) {
    print $iter-&gt;next;
 }</code></pre><h2>DESCRIPTION</h2>
<p>This module implements an array-based iterator which may be mixed-in to add management of a sequence of elements and processing of that sequence.</p>
<p>The iterator is inspired by MooseX::Iterator but limited to arrays and adds many other facilities. The following section describes the methods provided by this class.</p> <h2>USAGE</h2>
<p>The slot used for storing iterator elements is named &quot;_sequence&quot; and you should write your consuming class to marshall data into this slot, perhaps via &quot;BUILD&quot; or &quot;init_arg&quot;. For example:</p>

<pre> has '+_sequence' =&gt; (
    isa =&gt; 'ArrayRef[Thingy]',
    init_arg =&gt; 'things',
 );
</pre> <h2>INTERFACE</h2> <h3>count</h3>
<p>The number of elements currently stored in the iterator. Note that this is of course not the same as the index of the last item in the iterator (which is 0-based)</p> <h3>first</h3>
<p>Returns the first item in the iterator.</p> <h3>last</h3>
<p>Returns the last item in the iterator.</p> <h3>item_at( $pos )</h3>
<p>Returns the item at the given position in the iterator, or throws an exception if $pos is past the end of the iterator. The position is 0-based.</p> <h3>insert_at( $pos, $iter )</h3>
<p>Inserts the contents of the passed iterator starting <i>at</i> (not <i>after</i>) the position given. The passed iterator must also be a consumer of this role. The position is 0-based.</p> <h3>append( $iter )</h3>
<p>Shorthand for &quot;insert_at&quot; when you want to add the contents of the passed iterator <i>after</i> the end of the sequence.</p> <h3>idx( $pos? )</h3>
<p>Returns the index (0-based) of the current iterator cursor, or sets the cursor if a position (again, 0-based) is passed.</p>
<p>An exception is thrown if you attempt to read the cursor position before having read any elements from the iterator, or if the iterator is empty.</p> <h3>next</h3>
<p>Returns the next item in the iterator sequence, and advances the cursor. Throws an exception if you have already reached the end of the sequence.</p> <h3>has_next</h3>
<p>Returns true if there are further elements to be read from the iterator.</p> <h3>peek</h3>
<p>Returns the next item in the sequence without advancing the position of the cursor. It returns &quot;undef&quot; if you are already at the end of the sequence.</p> <h3>reset</h3>
<p>Resets the cursor so you can iterate through the sequence of elements again.</p>
