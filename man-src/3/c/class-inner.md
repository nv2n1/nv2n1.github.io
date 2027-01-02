---
title: "Class::Inner(3)"
name: "class-inner"
section: "3"
letter: "c"
url: "/docs/linux/man/3-class-inner/"
description: "Class::Inner – A perlish implementation of Java like inner classes"
---

<p>Class::Inner – A perlish implementation of Java like inner classes</p> <h2>SYNOPSIS</h2>
<pre><code>    use Class::Inner;
    my $object = Class::Inner-&gt;new(
        parent =&gt; 'ParentClass',
        methods =&gt; { method =&gt; sub { ... } }, },
        constructor =&gt; 'new',
        args =&gt; [@constructor_args],
    );</code></pre><h2>DESCRIPTION</h2>
<p>Yet another implementation of an anonymous class with per object overrideable methods, but with the added attraction of sort of working dispatch to the parent class's method.</p> <h3>METHODS</h3>
<dl> 
<dt><b>new HASH</b></dt> 
<dd>Takes a hash like argument list with the following keys.</dd>
</dl> <dl> 
<dt><b>parent</b></dt> 
<dd>The name of the parent class. Note that you can only get single inheritance with this or <b>SUPER</b> won't work.</dd> 
<dt><b>methods</b></dt> 
<dd>A hash, keys are method names, values are CODEREFs.</dd> 
<dt><b>constructor</b></dt> 
<dd>The name of the constructor method. Defaults to 'new'.</dd> 
<dt><b>args</b></dt> 
<dd>An anonymous array of arguments to pass to the constructor. Defaults to an empty list.</dd>
</dl> <p>Returns an object in an 'anonymous' class which inherits from the parent class. This anonymous class has a couple of 'extra' methods:</p>
<dl> 
<dt><b>SUPER</b></dt> 
<dd>If you were to pass something like  <pre>    $obj = Class::Inner-&gt;new(
        parent  =&gt; 'Parent',
        methods =&gt; { method =&gt;  sub { ...; $self-&gt;SUPER::method(@_) } },
    );
    </pre> <p>then &quot;$self-&quot;gt&quot;SUPER::method&quot; almost certainly wouldn't do what you expect, so we provide the &quot;SUPER&quot; method which dispatches to the parent implementation of the current method. There seems to be no good way of getting the full &quot;SUPER::&quot; functionality, but I'm working on it.</p> </dd> 
<dt><b>DESTROY</b></dt> 
<dd>Because <b>Class::Inner</b> works by creating a whole new class name for your object, it could potentially leak memory if you create a lot of them. So we add a &quot;DESTROY&quot; method that removes the class from the symbol table once it's finished with. <p>If you need to override a parent's DESTROY method, adding a call to &quot;Class::Inner::clean_symbol_table(ref $self)&quot; to it. Do it at the end of the method or your other method calls won't work.</p> </dd>
</dl> 
<dl> 
<dt><b>clean_symbol_table</b></dt> 
<dd>The helper subroutine that DESTROY uses to remove the class from the symbol table.</dd> 
<dt><b>new_classname</b></dt> 
<dd>Returns a name for the next anonymous class.</dd>
</dl> <h2>AUTHOR</h2>
<p>Maintained by Arun Prasaad &quot;&lt;arunbear@cpan.org&gt;&quot;</p>
<p>Copyright (c) 2001 by Piers Cawley &lt;pdcawley@iterative-software.com&gt;.</p>
<p>All rights reserved. This program is free software; you can redistribute it and/or modify it under the same terms as perl itself.</p>
<p>Thanks to the Iterative Software people: Leon Brocard, Natalie Ford and Dave Cross. Also, this module was written initially for use in the PerlUnit project, AKA Test::Unit. Kudos to Christian Lemburg and the rest of that team.</p> <h2>SEE ALSO</h2>
<p>There are a million and one differen Class constructors available on CPAN, none of them does quite what I want, so I wrote this one to add to that population where hopefully it will live and thrive.</p> <h2>BUGS</h2>
<p>Bound to be some. Actually the &quot;SUPER&quot; method is a workaround for what I consider to be a bug in perl.</p>
