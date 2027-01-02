---
title: "Hash::FieldHash(3)"
name: "hash-fieldhash"
section: "3"
letter: "h"
url: "/docs/linux/man/3-hash-fieldhash/"
description: "Hash::FieldHash – Lightweight field hash for inside-out objects"
---

<p><br/>
[![Build Status](https://travis-ci.org/gfx/p5-Hash-FieldHash.svg?branch=master)](https://travis-ci.org/gfx/p5-Hash-FieldHash)</p><h2>NAME</h2>
<p>Hash::FieldHash - Lightweight field hash for inside-out objects</p> <h2>VERSION</h2>
<p>This document describes Hash::FieldHash version 0.15.</p> <h2>SYNOPSIS</h2>
<pre><code>        use Hash::FieldHash qw(:all);
        fieldhash my %foo;
        fieldhashes \my(%bar, %baz);
        {
                my $o = Something-&gt;new();
                $foo{$o} = 42;
                print $foo{$o}; # =&gt; 42
        }
        # when $o is released, $foo{$o} is also deleted,
        # so %foo is empty in here.
        # in a class
        {
                package Foo;
                use Hash::FieldHash qw(:all);
                fieldhash my %bar, 'bar'; # make an accessor
        }
        my $obj = bless {}, 'Foo';
        $obj-&gt;bar(10); # does $bar{$obj} = 10</code></pre><h2>DESCRIPTION</h2>
<p>&quot;Hash::FieldHash&quot; provides the field hash mechanism which supports the inside-out technique.</p>
<p>You may know &quot;Hash::Util::FieldHash&quot;. It's a very useful module, but too complex to understand the functionality and only available in 5.10. &quot;H::U::F::Compat&quot; is available for pre-5.10, but it is too slow to use.</p>
<p>This is a better alternative to &quot;H::U::F&quot; with following features:</p>
<dl> 
<dt>Simpler interface</dt> 
<dd>&quot;Hash::FieldHash&quot; provides a few functions: fieldhash() and fieldhashes(). That's enough.</dd> 
<dt>Higher performance</dt> 
<dd>&quot;Hash::FieldHash&quot; is faster than &quot;Hash::Util::FieldHash&quot;, because its internals use simpler structures.</dd> 
<dt>Relic support</dt> 
<dd>Although &quot;Hash::FieldHash&quot; uses a new feature introduced in Perl 5.10, <i>the uvar magic for hashes</i> described in &quot;GUTS&quot; in Hash::Util::Fieldhash, it supports Perl 5.8 using the traditional tie-hash layer.</dd>
</dl> <h2>INTERFACE</h2> <h3>Exportable functions</h3>
<dl> 
<dt>&quot;fieldhash(%hash, ?$name, ?$package)&quot;</dt> 
<dd>Creates a field hash. The first argument must be a hash. <p>Optional <i>$name</i><i></i> and <i></i><i>$package</i><i></i> indicate the name of the field, which will create rw-accessors, using the same name as <i></i><i>$name</i><i></i>.</p> <p>Returns nothing.</p> </dd> 
<dt>fieldhashes(@hash_refs)</dt> 
<dd>Creates a number of field hashes. All the arguments must be hash references. <p>Returns nothing.</p> </dd> 
<dt>&quot;from_hash($object, \%fields)&quot;</dt> 
<dd>Fills the named fields associated with <i>$object</i><i></i> with <i></i><i>%fields</i><i></i>. The keys of <i></i><i>%fields</i><i></i> can be simple or fully qualified. <p>Returns <i>$object</i><i></i>.</p> </dd> 
<dt>&quot;to_hash($object, ?-fully_qualify)&quot;</dt> 
<dd>Serializes <i>$object</i><i></i> into a hash reference. <p>If the &quot;-fully_qualify&quot; option is supplied , field keys are fully qualified.</p> <p>For example:</p>  <pre>        package MyClass;
        use FieldHash qw(:all);
        fieldhash my %foo =&gt; 'foo';
        sub new{
                my $class = shift;
                my $self  = bless {}, $class;
                return from_hash($self, @_);
        }
        package MyDerivedClass;
        use parent -norequire =&gt; 'MyClass';
        use FieldHash qw(:all);
        fieldhash my %bar =&gt; 'bar';
        package main;
        my $o = MyDerivedClass-&gt;new(foo =&gt; 10, bar =&gt; 20);
        my $p = MyDerivedClass-&gt;new('MyClass::foo' =&gt; 10, 'MyDerivedClass::bar' =&gt; 20);
        use Data::Dumper;
        print Dumper($o-&gt;to_hash());
        # $VAR1 = { foo =&gt; 10, bar =&gt; 20 }
        print Dumper($o-&gt;to_hash(-fully_qualify));
        # $VAR1 = { 'MyClass::foo' =&gt; 10, 'MyDerived::bar' =&gt; 20 }
    </pre> </dd>
</dl> <h2>ROBUSTNESS</h2> <h3>Thread support</h3>
<p>As &quot;Hash::Util::FieldHash&quot; does, &quot;Hash::FieldHash&quot; fully supports threading using the &quot;CLONE&quot; method.</p> <h3>Memory leaks</h3>
<p>&quot;Hash::FieldHash&quot; itself does not leak memory, but it may leak memory when you uses hash references as field hash keys because of an issue of perl 5.10.0.</p> <h2>NOTES</h2> <h3>The type of field hash keys</h3>
<p>&quot;Hash::FieldHash&quot; accepts only references and registered addresses as its keys, whereas &quot;Hash::Util::FieldHash&quot; accepts any type of scalars.</p>
<p>According to &quot;The Generic Object&quot; in Hash::Util::FieldHash, Non-reference keys in &quot;H::U::F&quot; are used for class fields. That is, all the fields defined by &quot;H::U::F&quot; act as both object fields and class fields by default. It seems confusing; if you do not want them to be class fields, you must check the type of <i>$self</i><i></i> explicitly. In addition, these class fields are never inherited. This behavior seems problematic, so &quot;Hash::FieldHash&quot; restricts the type of keys.</p> <h3>The ID of field hash keys</h3>
<p>While &quot;Hash::Util::FieldHash&quot; uses &quot;refaddr&quot; as the IDs of field hash keys, &quot;Hash::FieldHash&quot; allocates arbitrary integers as the IDs.</p> <h3>What accessors return</h3>
<p>The accessors fieldhash() creates are <b>chainable</b> accessors. That is, it returns the <i>$object</i><i></i> (i.e. $self) with a parameter, where as it returns the <i></i><i>$value</i><i></i> without it.</p>
<p>For example:</p>

<pre>    my $o = YourClass-&gt;new();
    $o-&gt;foo(42);           # returns $o itself
    my $value = $o-&gt;foo(); # retuns 42
</pre> <h2>DEPENDENCIES</h2>
<p>Perl 5.8.5 or later, and a C compiler.</p> <h2>BUGS</h2>
<p>No bugs have been reported.</p>
<p>Please report any bugs or feature requests to the author.</p> <h2>SEE ALSO</h2>
<p>Hash::Util::FieldHash.</p>
<p>Hash::Util::FieldHash::Compat.</p>
<p>&quot;Magic Virtual Tables&quot; in perlguts.</p>
<p>Class::Std describes the inside-out technique.</p> <h2>AUTHOR</h2>
<p>Fuji, Goro (gfx) &lt;gfuji(at)cpan.org&gt;.</p> <h2>LICENSE AND COPYRIGHT</h2>
<p>Copyright (c) 2009-2010, Fuji, Goro. All rights reserved.</p>
<p>This library is free software; you can redistribute it and/or modify it under the same terms as Perl itself.</p>
