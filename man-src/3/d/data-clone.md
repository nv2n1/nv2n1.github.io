---
title: "Data::Clone(3)"
name: "data-clone"
section: "3"
letter: "d"
url: "/docs/linux/man/3-data-clone/"
description: "Data::Clone – Polymorphic data cloning"
---

<p>Data::Clone – Polymorphic data cloning</p> <h2>VERSION</h2>
<p>This document describes Data::Clone version 0.006.</p> <h2>SYNOPSIS</h2>
<pre><code>    # as a function
    use Data::Clone;
    my $data   = YAML::Load("foo.yml"); # complex data structure
    my $cloned = clone($data);
    # makes Foo clonable
    package Foo;
    use Data::Clone;
    # ...
    # Foo is clonable
    my $o = Foo-&gt;new();
    my $c = clone($o); # $o is deeply copied
    # used for custom clone methods
    package Bar;
    use Data::Clone qw(data_clone);
    sub clone {
        my($proto) = @_;
        my $object = data_clone($proto);
        $object-&gt;do_something();
        return $object;
    }
    # ...
    # Bar is also clonable
    $o = Bar-&gt;new();
    $c = clone($o); # Bar::clone() is called</code></pre><h2>DESCRIPTION</h2>
<p>&quot;Data::Clone&quot; does data cloning, i.e. copies things recursively. This is smart so that it works with not only non-blessed references, but also with blessed references (i.e. objects). When clone() finds an object, it calls a &quot;clone&quot; method of the object if the object has a &quot;clone&quot;, otherwise it makes a surface copy of the object. That is, this module does polymorphic data cloning.</p>
<p>Although there are several modules on CPAN which can clone data, this module has a different cloning policy from almost all of them. See &quot;Cloning policy&quot; and &quot;Comparison to other cloning modules&quot; for details.</p> <h3>Cloning policy</h3>
<p>A cloning policy is a rule that how a cloning routine copies data. Here is the cloning policy of &quot;Data::Clone&quot;.</p>
<p><i>Non-reference values</i></p>
<p>Non-reference values are copied normally, which will drop their magics.</p>
<p><i>Scalar references</i></p>
<p>Scalar references including references to other types of references are <b>not</b> copied deeply. They are copied on surface because it is typically used to refer to something unique, namely global variables or magical variables.</p>
<p><i>Array references</i></p>
<p>Array references are copied deeply. The cloning policy is applied to each value recursively.</p>
<p><i>Hash references</i></p>
<p>Hash references are copied deeply. The cloning policy is applied to each value recursively.</p>
<p><i>Glob, IO and Code references</i></p>
<p>These references are <b>not</b> copied deeply. They are copied on surface.</p>
<p><i>Blessed references (objects)</i></p>
<p>Blessed references are <b>not</b> copied deeply by default, because objects might have external resources which &quot;Data::Clone&quot; could not deal with. They will be copied deeply only if &quot;Data::Clone&quot; knows they are clonable, i.e. they have a &quot;clone&quot; method.</p>
<p>If you want to make an object clonable, you can use the clone() function as a method:</p>

<pre>    package Your::Class;
    use Data::Clone;
    # ...
    my $your_class = Your::Class-&gt;new();
    my $c = clone($your_object); # $your_object-&gt;clone() will be called
</pre>
<p>Or you can import data_clone() function to define your custom clone method:</p>

<pre>    package Your::Class;
    use Data::Clone qw(data_clone);
    sub clone {
        my($proto) = @_;
        my $object = data_clone($proto);
        # anything what you want
        return $object;
    }
</pre>
<p>Of course, you can use Clone::clone(), Storable::dclone(), and/or anything you want as an implementation of &quot;clone&quot; methods.</p> <h3>Comparison to other cloning modules</h3>
<p>There are modules which does data cloning.</p>
<p>&quot;Storable&quot; is a standard module which can clone data with dclone(). It has a different cloning policy from &quot;Data::Clone&quot;. By default it tries to make a deep copy of all the data including blessed references, but you can change its behaviour with specific hook methods.</p>
<p>&quot;Clone&quot; is a well-known cloning module, but it does not polymorphic cloning. This makes a deep copy of data regardless of its types. Moreover, there is no way to change its behaviour, so this is useful only for data which link to no external resources.</p>
<p>&quot;Data::Clone&quot; makes a deep copy of data only if it knows that the data are clonable. You can change its behaviour simply by defining &quot;clone&quot; methods. It also exceeds &quot;Storable&quot; and &quot;Clone&quot; in performance.</p> <h2>INTERFACE</h2> <h3>Exported functions</h3>
<p><b><i>clone(Scalar)</i></b><i></i></p>
<p>Returns a copy of <i>Scalar</i>.</p> <h3>Exportable functions</h3>
<p><b><i>data_clone(Scalar)</i></b><i></i></p>
<p>Returns a copy of <i>Scalar</i>.</p>
<p>The same as clone(). Provided for custom clone methods.</p>
<p><b><i>is_cloning()</i></b><i></i></p>
<p>Returns true inside the clone() function, false otherwise.</p> <h2>DEPENDENCIES</h2>
<p>Perl 5.8.1 or later, and a C compiler.</p> <h2>BUGS</h2>
<p>No bugs have been reported.</p>
<p>Please report any bugs or feature requests to the author.</p> <h2>SEE ALSO</h2>
<p>Storable</p>
<p>Clone</p> <h2>AUTHOR</h2>
<p>Goro Fuji (gfx) &lt;gfuji(at)cpan.org&gt;</p> <h2>LICENSE AND COPYRIGHT</h2>
<p>Copyright (c) 2010, Goro Fuji (gfx). All rights reserved.</p>
<p>This library is free software; you can redistribute it and/or modify it under the same terms as Perl itself.</p>
