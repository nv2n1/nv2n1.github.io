---
title: "Statistics::Basic::Vector(3)"
name: "statistics-basic-vector"
section: "3"
letter: "s"
url: "/docs/linux/man/3-statistics-basic-vector/"
description: "Statistics::Basic::Vector – a class for handling lists of numbers"
---

<p>Statistics::Basic::Vector – a class for handling lists of numbers</p> <h2>SYNOPSIS</h2>
<p>Invoke it this way:</p><pre><code>    my $vector      = vector(1,2,3);
    my $same_vector = vector($vector);
    my $different   = $vector-&gt;copy;</code></pre><p>This module tracks which of the other Statistics::Basic modules use it. That's it's primary purpose. Although, it does also have overloads to print the vectors in a pretty fashion.</p><pre><code>    print "$vector\n"; # pretty printed</code></pre><h2>METHODS</h2>
<dl> 
<dt><b></b><b>new()</b><b></b></dt> 
<dd>The constructor can take a single array ref or a single Statistics::Basic::Vector as its argument. It can also take a list of values. <p>It returns a Statistics::Basic::Vector object.</p> <p>If given a vector object argument, this function will return the argument rather than creating a new vector. This mainly used by the other Statistics::Basic modules to try to prevent duplicate calculations.</p> <p>A vector's max size is set to the size of the argument or list on initialization.</p> <p>Note: normally you'd use the <b>vector()</b> constructor, rather than building these by hand using &quot;new()&quot;.</p> </dd> 
<dt><b></b><b>copy()</b><b></b></dt> 
<dd>Creates a new vector object with the same contents and size as this one and returns it.  <pre>    my $v1 = vector(3,7,9);
    my $v2 = $v1-&gt;copy(); # $v2 is a new object, separate vector
    my $v3 = vector($v1); # $v3 is the same object as $v1
    </pre> </dd> 
<dt><b></b><b>insert()</b><b></b></dt> 
<dd>Insert new values into the vector. If the vector was already full (see &quot;<b>set_size()</b>&quot;), this will also shift oldest elements from the vector to compensate.  <pre>    $vector-&gt;insert( 4, 3 ); # insert a 3 and a 4
    </pre> <p>This function returns the object itself, for chaining purposes.</p> </dd> 
<dt><b></b><b>append()</b><b></b> <b></b><b>ginsert()</b><b></b></dt> 
<dd>Insert new values into the vector. If the vector was already full (see &quot;<b>set_size()</b>&quot;), these functions will grow the size of the vector to accommodate the new values, rather than shifting things. &quot;ginsert()&quot; does the same thing.  <pre>    $vector-&gt;append( 4, 3 ); # append a 3 and a 4
    </pre> <p>This function returns the object itself, for chaining purposes.</p> </dd> 
<dt><b></b><b>query()</b><b></b></dt> 
<dd>&quot;query()&quot; returns the contents of the vector either as a list or as an arrayref.  <pre>    my @copy_of_contents      = $vector-&gt;query;
    my $reference_to_contents = $vector-&gt;query;
    </pre> <p>Note that changing the $reference_to_contents will not usefully affect the contents of the vector itself, but it will adversely affect any computations based on the vector. If you need to change the contents of a vector in a special way, use a Statistics::Basic::ComputedVector object instead.</p> <p>Keeping $reference_to_contents available long term should work acceptably (since it refers to the vector contents itself).</p> </dd> 
<dt><b></b><b>query_filled()</b><b></b></dt> 
<dd>Returns true when the vector is the same size as the max size set by &quot;<b>set_size()</b>&quot;. This function isn't useful unless operating under the effects of the nofill setting.</dd> 
<dt><b></b><b>query_size()</b><b></b></dt> 
<dd>Returns the current number of elements in the vector object (not the size set with &quot;<b>set_size()</b>&quot;). This is almost never false unless you're using the nofill setting.</dd> 
<dt><b></b><b>set_size()</b><b></b></dt> 
<dd>Sets the max size of the vector.  <pre>    my $v1 = vector(1,2,3);
       $v1-&gt;set_size(7); # [0, 0, 0, 0, 1, 2, 3]
    </pre> <p>Unless nofill is set, the vector will be filled with 0s (assuming the vector wouldn't otherwise be full) on the oldest side of the vector (so an insert will push off one of the filled-zeros).</p> <p>This function returns the object itself, for chaining purposes.</p>  <pre>    my $v1 = vector(2 .. 5)-&gt;set_size(5);
    # [0, 2, 3, 4, 5]
    </pre> </dd> 
<dt><b></b><b>set_vector()</b><b></b></dt> 
<dd>Given a vector or array ref, this will set the contents (and size) of the input vector to match the argument. If given a vector object argument, this will make the two vectors match, while still remaining separate objects.  <pre>    my $v1 = vector(3,7,9);
    my $v2 = vector()-&gt;set_vector($v1);
    my $v3 = vector($v1); # $v3 is the same object as $v1
    </pre> <p>This function returns the object itself, for chaining purposes.</p> </dd>
</dl> <h2>OVERLOADS</h2>
<p>This object is overloaded. It tries to return an appropriate string for the vector and raises errors in numeric context.</p>
<p>In boolean context, this object is always true (even when empty).</p> <h2>AUTHOR</h2>
<p>Paul Miller &quot;&lt;jettero@cpan.org&gt;&quot;</p> <h2>COPYRIGHT</h2>
<p>Copyright 2012 Paul Miller -- Licensed under the LGPL</p> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/1-perl/">perl</a></b>(1), Statistics::Basic</p>
