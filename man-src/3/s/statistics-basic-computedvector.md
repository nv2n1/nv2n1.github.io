---
title: "Statistics::Basic::ComputedVector(3)"
name: "statistics-basic-computedvector"
section: "3"
letter: "s"
url: "/docs/linux/man/3-statistics-basic-computedvector/"
description: "Statistics::Basic::ComputedVector – a class for computing filtered vectors"
---

<p>Statistics::Basic::ComputedVector – a class for computing filtered vectors</p> <h2>SYNOPSIS</h2>
<p>Invoke it this way:</p><pre><code>    my $vector   = vector(1,2,3);
    my $computed = computed($vector)-&gt;set_filter(sub{
        # NOTE: only interested in even numbers:
        grep { !($_ % 2) } @_
    });
    # nearly the same, opposite order:
    my $computed = computed(1,2,3)-&gt;set_filter(sub {map{$_+1}@_});
    my $vector   = $computed-&gt;query_vector;</code></pre><h2>METHODS</h2>
<dl> 
<dt><b></b><b>new()</b><b></b></dt> 
<dd>The constructor takes a single array ref or a single Statistics::Basic::ComputedVector as its argument. It returns a Statistics::Basic::ComputedVector object. <p>If passed arguments other than Statistics::Basic::Vector objects, the constructor will built an appropriate vector object -- which can be queried with &quot;<b>query_vector()</b>&quot;</p> <p>Note: normally you'd use the <b>computed()</b> constructor, rather than building these by hand using &quot;new()&quot;.</p> </dd> 
<dt><b></b><b>copy()</b><b></b></dt> 
<dd>Creates a new computed vector object referring to the same source vector and using the same filter as this one.  <pre>    my $v1 = vector(1,2,3);
    my $c1 = computed($v1); $c1-&gt;set_filter(my $s = sub {});
    my $copy1 = computed($v1); $copy1-&gt;set_filter($s);
    my $copy2 = $c1-&gt;copy; # just like $c2, but in one step
    </pre> <p>To instead create a filtered version of a filtered vector, choose this form:</p>  <pre>    my $v1 = vector(1,2,3);
    my $c1 = computed($v1); $c1-&gt;set_filter(sub {});
    my $c2 = computed($c1); $c2-&gt;set_filter(sub {});
    </pre> </dd> 
<dt><b></b><b>insert()</b><b></b></dt> 
<dd>Insert new values into the input vector. If the vector was already full (see &quot;<b>set_size()</b>&quot;), this will also shift oldest elements from the input vector to compensate.  <pre>    $computed-&gt;insert( 4, 3 ); # insert a 3 and a 4
    </pre> <p>Note that continuing from the &quot;SYNOPSIS&quot; example, this would certainly insert a 4 and a 3 into the input vector, but the 3 wouldn't be returned from a &quot;<b>query()</b>&quot; because it is odd.</p> <p>This function returns the object itself, for chaining purposes.</p> </dd> 
<dt><b></b><b>append()</b><b></b> <b></b><b>ginsert()</b><b></b></dt> 
<dd>Insert new values into the input vector. If the vector was already full (see &quot;<b>set_size()</b>&quot;), these functions will grow the size of the input vector to accommodate the new values, rather than shifting things.  <pre>    $computed-&gt;append( 4, 3 ); # append a 3 and a 4
    </pre> <p>Note that continuing from the &quot;SYNOPSIS&quot; example, this would certainly insert a 4 and a 3 into the input vector, but the 3 wouldn't be returned from a &quot;<b>query()</b>&quot; because it is odd.</p> <p>This function returns the object itself, for chaining purposes.</p> </dd> 
<dt><b></b><b>query()</b><b></b></dt> 
<dd>&quot;query()&quot; returns the contents of the computed vector (after filtering) either as a list or as an arrayref.  <pre>    my @copy_of_contents      = $computed-&gt;query;
    my $reference_to_contents = $computed-&gt;query;
    </pre> <p>Note that changing the $reference_to_contents will not usefully affect the contents of the vector itself, but it will adversely affect any computations based on the vector. If you need to change the contents of a vector in a special way, use another Statistics::Basic::ComputedVector object instead.</p> <p>Keeping $reference_to_contents available long term should work acceptably (since it refers to the vector contents itself).</p> </dd> 
<dt><b></b><b>query_vector()</b><b></b></dt> 
<dd>Return the input Statistics::Basic::Vector object.</dd> 
<dt><b></b><b>query_filled()</b><b></b></dt> 
<dd>This returns true when the input vector is full (see &quot;<b>query_filled()</b>&quot; in Statistics::Basic::Vector). This is of questionable usefulness on computed vectors, but is provided for completeness (and internal package consistency).</dd> 
<dt><b></b><b>query_size()</b><b></b></dt> 
<dd>Return the current size of the computed vector.</dd> 
<dt><b></b><b>set_filter()</b><b></b></dt> 
<dd>Set the filtering for the computed vector. This function takes a single coderef argument -- all other arguments will be ignored. The elements of the input vector are passed to your filter coderef in @_ and your ref should return the calculated elements of the computed vector as a list.  <pre>    my $vec = vector(1,2,3);
    my $pow = computed($vec);
       $pow-&gt;set_filter(sub { return map { $_ ** 2 } @_ })
    </pre> <p>If you need to call more than one filter function, concatenate them together using map or an anonymous sub.</p>  <pre>    $pow-&gt;set_filter(sub { return f1(f2(f3(f4(@_)))) });
    </pre> <p>This function returns the object itself, for chaining purposes.</p> </dd> 
<dt><b></b><b>set_size()</b><b></b></dt> 
<dd>Set the size of the input vector (not the computed vector, that would make little sense). <p>This function returns the object itself, for chaining purposes.</p> </dd> 
<dt><b></b><b>set_vector()</b><b></b></dt> 
<dd>Set the contents of the input vector (not the computed one). <p>This function returns the object itself, for chaining purposes.</p> </dd>
</dl> <h2>OVERLOADS</h2>
<p>This object is overloaded. It tries to return an appropriate string for the vector and raises errors in numeric context.</p>
<p>In boolean context, this object is always true (even when empty).</p> <h2>AUTHOR</h2>
<p>Paul Miller &quot;&lt;jettero@cpan.org&gt;&quot;</p> <h2>COPYRIGHT</h2>
<p>Copyright 2012 Paul Miller -- Licensed under the LGPL</p> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/1-perl/">perl</a></b>(1), Statistics::Basic, Statistics::Basic::Vector</p>
