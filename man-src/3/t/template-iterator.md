---
title: "Template::Iterator(3)"
name: "template-iterator"
section: "3"
letter: "t"
url: "/docs/linux/man/3-template-iterator/"
description: "Template::Iterator – Data iterator used by the FOREACH directive"
---

<p>Template::Iterator – Data iterator used by the FOREACH directive</p> <h2>SYNOPSIS</h2>
<pre><code>    my $iter = Template::Iterator-&gt;new(\@data, \%options);</code></pre><h2>DESCRIPTION</h2>
<p>The &quot;Template::Iterator&quot; module defines a generic data iterator for use by the &quot;FOREACH&quot; directive.</p>
<p>It may be used as the base class for custom iterators.</p> <h2>PUBLIC METHODS</h2> <h3>new($data)</h3>
<p>Constructor method. A reference to a list of values is passed as the first parameter. Subsequent calls to <b>get_first()</b> and <b>get_next()</b> calls will return each element from the list.</p>

<pre>    my $iter = Template::Iterator-&gt;new([ 'foo', 'bar', 'baz' ]);
</pre>
<p>The constructor will also accept a reference to a hash array and will expand it into a list in which each entry is a hash array containing a '&quot;key&quot;' and '&quot;value&quot;' item, sorted according to the hash keys.</p>

<pre>    my $iter = Template::Iterator-&gt;new({
        foo =&gt; 'Foo Item',
        bar =&gt; 'Bar Item',
    });
</pre>
<p>This is equivalent to:</p>

<pre>    my $iter = Template::Iterator-&gt;new([
        { key =&gt; 'bar', value =&gt; 'Bar Item' },
        { key =&gt; 'foo', value =&gt; 'Foo Item' },
    ]);
</pre>
<p>When passed a single item which is not an array reference, the constructor will automatically create a list containing that single item.</p>

<pre>    my $iter = Template::Iterator-&gt;new('foo');
</pre>
<p>This is equivalent to:</p>

<pre>    my $iter = Template::Iterator-&gt;new([ 'foo' ]);
</pre>
<p>Note that a single item which is an object based on a blessed ARRAY references will NOT be treated as an array and will be folded into a list containing that one object reference.</p>

<pre>    my $list = bless [ 'foo', 'bar' ], 'MyListClass';
    my $iter = Template::Iterator-&gt;new($list);
</pre>
<p>equivalent to:</p>

<pre>    my $iter = Template::Iterator-&gt;new([ $list ]);
</pre>
<p>If the object provides an as_list() method then the Template::Iterator constructor will call that method to return the list of data. For example:</p>

<pre>    package MyListObject;
    sub new {
        my $class = shift;
        bless [ @_ ], $class;
    }
    package main;
    my $list = MyListObject-&gt;new('foo', 'bar');
    my $iter = Template::Iterator-&gt;new($list);
</pre>
<p>This is then functionally equivalent to:</p>

<pre>    my $iter = Template::Iterator-&gt;new([ $list ]);
</pre>
<p>The iterator will return only one item, a reference to the &quot;MyListObject&quot; object, $list.</p>
<p>By adding an as_list() method to the &quot;MyListObject&quot; class, we can force the &quot;Template::Iterator&quot; constructor to treat the object as a list and use the data contained within.</p>

<pre>    package MyListObject;
    ...
    sub as_list {
        my $self = shift;
        return $self;
    }
    package main;
    my $list = MyListObject-&gt;new('foo', 'bar');
    my $iter = Template::Iterator-&gt;new($list);
</pre>
<p>The iterator will now return the two items, '&quot;foo&quot;' and '&quot;bar&quot;', which the &quot;MyObjectList&quot; encapsulates.</p> <h3><b>get_first()</b></h3>
<p>Returns a &quot;($value, $error)&quot; pair for the first item in the iterator set. The $error returned may be zero or undefined to indicate a valid datum was successfully returned. Returns an error of &quot;STATUS_DONE&quot; if the list is empty.</p> <h3><b>get_next()</b></h3>
<p>Returns a &quot;($value, $error)&quot; pair for the next item in the iterator set. Returns an error of &quot;STATUS_DONE&quot; if all items in the list have been visited.</p> <h3><b>get_all()</b></h3>
<p>Returns a &quot;(\@values, $error)&quot; pair for all remaining items in the iterator set. Returns an error of &quot;STATUS_DONE&quot; if all items in the list have been visited.</p> <h3><b>size()</b></h3>
<p>Returns the size of the data set or undef if unknown.</p> <h3><b>max()</b></h3>
<p>Returns the maximum index number (i.e. the index of the last element) which is equivalent to <b>size()</b> - 1.</p> <h3><b>index()</b></h3>
<p>Returns the current index number which is in the range 0 to <b>max()</b>.</p> <h3><b>count()</b></h3>
<p>Returns the current iteration count in the range 1 to <b>size()</b>. This is equivalent to <b>index()</b> + 1.</p> <h3><b>first()</b></h3>
<p>Returns a boolean value to indicate if the iterator is currently on the first iteration of the set.</p> <h3><b>last()</b></h3>
<p>Returns a boolean value to indicate if the iterator is currently on the last iteration of the set.</p> <h3><b>prev()</b></h3>
<p>Returns the previous item in the data set, or &quot;undef&quot; if the iterator is on the first item.</p> <h3><b>next()</b></h3>
<p>Returns the next item in the data set or &quot;undef&quot; if the iterator is on the last item.</p> <h3><b>number()</b></h3>
<p>This is an alias to 'count' to provide backward compatibility. View count.</p> <h3><b>parity()</b></h3>
<p>Returns the text string &quot;even&quot; or &quot;odd&quot; to indicate the parity of the current iteration count (starting at 1). This is typically used to create striped <i>zebra tables</i>.</p>

<pre>    &lt;table&gt;
    [% FOREACH name IN ['Arthur', 'Ford', 'Trillian'] -%]
      &lt;tr class=&quot;[% loop.parity %]&quot;&gt;
        &lt;td&gt;[% name %]&lt;/td&gt;
      &lt;/tr&gt;
    [% END %]
    &lt;/table&gt;
</pre>
<p>This will produce the following output:</p>

<pre>    &lt;table&gt;
      &lt;tr class=&quot;odd&quot;&gt;
        &lt;td&gt;Arthur&lt;/td&gt;
      &lt;/tr&gt;
      &lt;tr class=&quot;even&quot;&gt;
        &lt;td&gt;Ford&lt;/td&gt;
      &lt;/tr&gt;
      &lt;tr class=&quot;odd&quot;&gt;
        &lt;td&gt;Trillian&lt;/td&gt;
      &lt;/tr&gt;
    &lt;/table&gt;
</pre>
<p>You can then style the &quot;tr.odd&quot; and &quot;tr.even&quot; elements using CSS:</p>

<pre>    tr.odd td {
        background-color: black;
        color: white;
    }
    tr.even td {
        background-color: white;
        color: black;
    }
</pre> <h3><b>odd()</b></h3>
<p>Returns a boolean (0/1) value to indicate if the current iterator count (starting at 1) is an odd number. In other words, this will return a true value for the first iterator, the third, fifth, and so on.</p> <h3><b>even()</b></h3>
<p>Returns a boolean (0/1) value to indicate if the current iterator count (starting at 1) is an even number. In other words, this will return a true value for the second iteration, the fourth, sixth, and so on.</p> <h2>AUTHOR</h2>
<p>Andy Wardley &lt;abw@wardley.org&gt; &lt;http://wardley.org/&gt;</p> <h2>COPYRIGHT</h2>
<p>Copyright (C) 1996-2022 Andy Wardley. All Rights Reserved.</p>
<p>This module is free software; you can redistribute it and/or modify it under the same terms as Perl itself.</p> <h2>SEE ALSO</h2>
<p>Template</p>
