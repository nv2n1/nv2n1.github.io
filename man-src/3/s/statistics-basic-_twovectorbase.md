---
title: "Statistics::Basic::_TwoVectorBase(3)"
name: "statistics-basic-_twovectorbase"
section: "3"
letter: "s"
url: "/docs/linux/man/3-statistics-basic-_twovectorbase/"
description: "Statistics::Basic::_TwoVectorBase – base class objects like Correlation"
---

<p>Statistics::Basic::_TwoVectorBase – base class objects like Correlation</p> <h2>METHODS</h2>
<dl> 
<dt><b></b><b>query()</b><b></b></dt> 
<dd>Query the value of the object. It will return the undefined value until there's something to calculate.</dd> 
<dt><b></b><b>insert()</b><b></b></dt> 
<dd>Insert two new new values into the vectors. This function must be given precisely two arguments and probably shouldn't be undefined values in most cases.  <pre>    # insert a 4 in one vector and a 3 in the other
    $object_instance-&gt;insert( 4, 3 );
    </pre> </dd> 
<dt><b></b><b>append()</b><b></b> <b></b><b>ginsert()</b><b></b></dt> 
<dd>The growing insert inserts new elements, growing the max size of the vector to accommodate the new elements (if necessary). This function must be given precisely two arguments and probably shouldn't be undefined values in most cases.  <pre>    # append a 4 in one vector and a 3 in the other
    $object_instance-&gt;ginsert( 4, 3 );
    </pre> </dd> 
<dt><b></b><b>query_size()</b><b></b></dt> 
<dd>The current size of the vectors -- regardless of their max size (as set by &quot;<b>set_size()</b>&quot;). This function returns a list, i.e.:  <pre>    my @s = $obj-&gt;query_size; # two values
    my $s = $obj-&gt;query_size; # the right hand value of the list
    </pre> </dd> 
<dt><b></b><b>set_size()</b><b></b></dt> 
<dd>Set the maximum size for the underlying Statistics::Basic::Vector objects. This function requires two arguments.</dd> 
<dt><b></b><b>set_vector()</b><b></b></dt> 
<dd>Set the vector objects used to calculate the object's value. This function takes two arguments -- which can either be arrayrefs or Statistics::Basic::Vector objects. They must have the same number of elements.  <pre>    my $v1 = vector
    my $v2 = $v1-&gt;copy;
    $example_correlation-&gt;set_vector($v1, $v2);
    </pre> </dd>
</dl> <h2>OVERLOADS</h2>
<p>This class provides overloads. If evaluated as a string, it will attempt to print a pretty value for the object (or &quot;n/a&quot;, see &quot;<b>query()</b>&quot; above). the resulting string can be tuned, in terms of precision, see ipres for further information.</p>
<p>If evaluated as a number, it will try to return the raw result of &quot;<b>query()</b>&quot;, possibly turning the resulting &quot;undef&quot; (if applicable) into a 0 in the process -- note that Perl does this 0-izing, not the overload.</p>
<p>The &quot;eq&quot; and &quot;==&quot; operators are also overloaded, trying to do the right thing. Also see toler for further information.</p> <h2>AUTHOR</h2>
<p>Paul Miller &quot;&lt;jettero@cpan.org&gt;&quot;</p> <h2>COPYRIGHT</h2>
<p>Copyright 2012 Paul Miller -- Licensed under the LGPL</p> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/1-perl/">perl</a></b>(1), Statistics::Basic, Statistics::Basic::Vector</p>
