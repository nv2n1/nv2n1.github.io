---
title: "Badger::Comparable(3)"
name: "badger-comparable"
section: "3"
letter: "b"
url: "/docs/linux/man/3-badger-comparable/"
description: "Badger::Comparable – base class for comparable objects"
---

<p>Badger::Comparable – base class for comparable objects</p> <h2>SYNOPSIS</h2>
<pre><code>    package Your::Comparable::Object;
    use base 'Badger::Comparable';
    # You must define a compare method that returns -1, 0 or +1 
    # if the object is less than, equal to, or greater than the 
    # object passed as an argument.
    sub compare {
        my ($this, $that) = @_;
        
        # for example: comparing by a surname field
        return  $this-&gt;surname 
            cmp $that-&gt;surname;
    }
    package main;
    # assume $obj1 and $obj2 are instance of above object class
    if ($obj1 &lt; $obj2) {
        # do something
    }</code></pre><h2>DESCRIPTION</h2>
<p>This module implements a base class for comparable objects. Subclasses need only define a <b>compare()</b> method and can inherit all the other methods provided. Overloaded comparison operators are also defined.</p> <h2>METHODS</h2> <h3>compare($that)</h3>
<p>This method must be defined by subclasses. It received the implicit $self object reference as the first argument and the object it is being compared to as the second.</p>
<p>The method can do whatever is necessary to compare the two objects. It should return -1 if the $self object should be ordered <i>before</i> the $that object, +1 if it should be ordered <i>after</i>, or 0 if the two objects are considered the same.</p> <h3>equal($that)</h3>
<p>Wrapper around <b>compare()</b> that returns true if the two objects are equal (<b>compare()</b> returns 0).</p> <h3>not_equal($that)</h3>
<p>Wrapper around <b>compare()</b> that returns true if the two objects are not equal (<b>compare()</b> returns any non-zero value).</p> <h3>before($that)</h3>
<p>Wrapper around <b>compare()</b> that returns true if the $self object is ordered before the $that object passed as an argument (<b>compare()</b> returns -1).</p> <h3>not_before($that)</h3>
<p>Wrapper around <b>compare()</b> that returns the logical opposite of the <b>before()</b> method, returning a true value if the $self object is greater than or equal to the $that object passed as an argument (<b>compare()</b> returns 0 or +1).</p> <h3>after($that)</h3>
<p>Wrapper around <b>compare()</b> that returns true if the $self object is ordered after the $that object passed as an argument (<b>compare()</b> returns +1).</p> <h3>not_after($that)</h3>
<p>Wrapper around <b>compare()</b> that returns the logical opposite of the <b>after()</b> method, returning a true value if the $self object is less than or equal to the $that object passed as an argument (<b>compare()</b> returns -1 or 0).</p> <h2>OVERLOADED OPERATORS</h2> <h3>==</h3>
<p>This is mapped to the <b>equal()</b> method.</p>

<pre>    if ($obja == $objb) {
        # do something
    }
</pre> <h3>!=</h3>
<p>This is mapped to the <b>not_equal()</b> method.</p>

<pre>    if ($obja != $objb) {
        # do something
    }
</pre> <h3>&lt;</h3>
<p>This is mapped to the <b>before()</b> method.</p>

<pre>    if ($obja &lt; $objb) {
        # do something
    }
</pre> <h3>&gt;</h3>
<p>This is mapped to the <b>after()</b> method.</p>

<pre>    if ($obja &gt; $objb) {
        # do something
    }
</pre> <h3>&lt;=</h3>
<p>This is mapped to the <b>not_after()</b> method.</p>

<pre>    if ($obja &lt;= $objb) {
        # do something
    }
</pre> <h3>&gt;=</h3>
<p>This is mapped to the <b>not_before()</b> method.</p>

<pre>    if ($obja &gt;= $objb) {
        # do something
    }
</pre> <h2>AUTHOR</h2>
<p>Andy Wardley &lt;http://wardley.org&gt;</p> <h2>COPYRIGHT</h2>
<p>Copyright (C) 2013 Andy Wardley. All Rights Reserved.</p>
<p>This module is free software; you can redistribute it and/or modify it under the same terms as Perl itself.</p>
