---
title: "Statistics::Basic::_OneVectorBase(3)"
name: "statistics-basic-_onevectorbase"
section: "3"
letter: "s"
url: "/docs/linux/man/3-statistics-basic-_onevectorbase/"
description: "Statistics::Basic::_OneVectorBase – base class objects like Mean"
---

<p>Statistics::Basic::_OneVectorBase – base class objects like Mean</p> <h2>METHODS</h2>
<dl> 
<dt><b></b><b>query()</b><b></b></dt> 
<dd>Query the value of the object. It will return the undefined value until there's something to calculate (or until the vector is full when nofill is in effect).</dd> 
<dt><b></b><b>insert()</b><b></b></dt> 
<dd>Insert new values into the vector.  <pre>    $object_instance-&gt;insert( 4, 3 ); # insert a 3 and a 4
    </pre> <p>This function returns the object itself, for chaining purposes.</p> </dd> 
<dt><b></b><b>append()</b><b></b> <b></b><b>ginsert()</b><b></b></dt> 
<dd>The growing insert inserts new elements, growing the max size of the vector to accommodate the new elements (if necessary).  <pre>    $object_instance-&gt;ginsert( 4, 3 ); # append a 3 and a 4
    </pre> <p>This function returns the object itself, for chaining purposes.</p> </dd> 
<dt><b></b><b>query_size()</b><b></b></dt> 
<dd>The current size of the vector -- regardless of its max size (as set by &quot;<b>set_size()</b>&quot;).</dd> 
<dt><b></b><b>query_vector()</b><b></b></dt> 
<dd>Returns the Statistics::Basic::Vector object used by the computational object.</dd> 
<dt><b></b><b>set_size()</b><b></b></dt> 
<dd>Set the maximum size for the underlying Statistics::Basic::Vector object. This function requires one arguments. <p>Unless nofill is set, the vector will be filled with 0s (assuming the vector wouldn't otherwise be full) on the oldest side of the vector (so an insert will push off one of the filled-zeros).</p> <p>This function returns the object itself, for chaining purposes.</p> </dd> 
<dt><b></b><b>set_vector()</b><b></b></dt> 
<dd>Given a vector or array ref, this will set the contents (and size) of the vector used for the object computations. <p>This function returns the object itself, for chaining purposes.</p> </dd>
</dl> <h2>OVERLOADS</h2>
<p>This class provides overloads. If evaluated as a string, it will attempt to print a pretty value for the object (or &quot;n/a&quot;, see &quot;<b>query()</b>&quot; above). the resulting string can be tuned, in terms of precision, see ipres for further information.</p>
<p>If evaluated as a number, it will try to return the raw result of &quot;<b>query()</b>&quot;, possibly turning the resulting &quot;undef&quot; (if applicable) into a 0 in the process -- note that Perl does this 0-izing, not the overload.</p>
<p>The &quot;eq&quot; and &quot;==&quot; operators are also overloaded, trying to do the right thing. Also see toler for further information.</p> <h2>AUTHOR</h2>
<p>Paul Miller &quot;&lt;jettero@cpan.org&gt;&quot;</p> <h2>COPYRIGHT</h2>
<p>Copyright 2012 Paul Miller -- Licensed under the LGPL</p> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/1-perl/">perl</a></b>(1), Statistics::Basic, Statistics::Basic::Vector</p>
