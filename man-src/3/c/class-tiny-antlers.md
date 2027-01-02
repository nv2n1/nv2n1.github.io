---
title: "Class::Tiny::Antlers(3)"
name: "class-tiny-antlers"
section: "3"
letter: "c"
url: "/docs/linux/man/3-class-tiny-antlers/"
description: "Class::Tiny::Antlers – Moose-like sugar for Class::Tiny"
---

<p>Class::Tiny::Antlers – Moose-like sugar for Class::Tiny</p> <h2>SYNOPSIS</h2>
<pre><code>   {
      package Point;
      use Class::Tiny::Antlers;
      has x =&gt; (is =&gt; 'ro');
      has y =&gt; (is =&gt; 'ro');
   }
   
   {
      package Point3D;
      use Class::Tiny::Antlers;
      extends 'Point';
      has z =&gt; (is =&gt; 'ro');
   }</code></pre><h2>DESCRIPTION</h2>
<p>Class::Tiny::Antlers provides Moose-like &quot;has&quot;, &quot;extends&quot;, &quot;with&quot;, &quot;before&quot;, &quot;after&quot; and &quot;around&quot; keywords for Class::Tiny. (The &quot;with&quot; keyword requires Role::Tiny; method modifiers require Class::Method::Modifiers.)</p>
<p>Class::Tiny doesn't support all Moose's attribute options; &quot;has&quot; should throw you an error if you try to do something it doesn't support (like triggers).</p>
<p>Class::Tiny::Antlers does however hack in support for &quot;is =&gt; 'ro'&quot; and Moo-style &quot;is =&gt; 'rwp'&quot;, clearers and predicates.</p>
<p>From version 0.24, Class::Tiny::Antlers also adds support for `isa` and `coerce` using Type::Tiny. (I mean, this is a TOBYINK module, so what do you expect?!) Technically MooseX::Types, MouseX::Types, Specio, and Type::Nano should work, but these are less tested.</p> <h3>Export</h3>
<p>By default, Class::Tiny::Antlers exports &quot;has&quot;, &quot;with&quot; and &quot;extends&quot;, and also imports strict into its caller. You can optionally also import &quot;confess&quot; and warnings:</p>

<pre>   use Class::Tiny::Antlers qw( -default confess warnings );
</pre>
<p>And Class::Method::Modifiers keywords:</p>

<pre>   use Class::Tiny::Antlers qw( -default before after around );
   use Class::Tiny::Antlers qw( -default -cmm );  # same thing
</pre>
<p>If you just want everything:</p>

<pre>   use Class::Tiny::Antlers qw( -all );
</pre>
<p>Class::Tiny::Antlers also ensures that Class::Tiny's import method is called for your class.</p>
<p>You can put a &quot;no Class::Tiny::Antlers&quot; statement at the end of your class definition to wipe the imported functions out of your namespace. (This does not unimport strict/warnings though.) To clean up your namespace more thoroughly, use something like namespace::sweep.</p> <h3>Functions</h3>
<dl> 
<dt>&quot;has $attr, %spec&quot;</dt> 
<dd>Create an attribute. The specification hash roughly supports &quot;is&quot;, &quot;default&quot;, &quot;clearer&quot; and &quot;predicate&quot; as per Moose and Moo.</dd> 
<dt>&quot;extends @classes&quot;</dt> 
<dd>Set the base class(es) for your class.</dd> 
<dt>&quot;with @roles&quot;</dt> 
<dd>Compose Role::Tiny roles with your class.</dd> 
<dt>&quot;before $name, \&amp;code&quot;</dt> 
<dd>Install a &quot;before&quot; modifier using Class::Method::Modifiers.</dd> 
<dt>&quot;after $name, \&amp;code&quot;</dt> 
<dd>Install a &quot;after&quot; modifier using Class::Method::Modifiers.</dd> 
<dt>&quot;around $name, \&amp;code&quot;</dt> 
<dd>Install a &quot;around&quot; modifier using Class::Method::Modifiers.</dd> 
<dt>&quot;confess $format, @list&quot;</dt> 
<dd>&quot;sprintf&quot;-fueled version of Carp's &quot;confess&quot;.</dd>
</dl> <h3>Methods</h3>
<p>Class::Tiny::Antlers inherits the &quot;get_all_attributes_for&quot; and &quot;get_all_attribute_defaults_for&quot; methods from Class::Tiny, and also provides:</p>
<dl> 
<dt>&quot;Class::Tiny::Antlers-&gt;get_all_attribute_specs_for($class)&quot;</dt> 
<dd>Gets Moose-style attribute specification hashes for all the class' attributes as a big hashref. (Includes inherited attributes.)</dd>
</dl> <h2>BUGS</h2>
<p>Please report any bugs to &lt;http://rt.cpan.org/Dist/Display.html?Queue=Class-Tiny-Antlers&gt;.</p> <h2>SEE ALSO</h2>
<p>Class::Tiny, Role::Tiny, Class::Method::Modifiers, Type::Tiny::Manual.</p>
<p>Moose, Mouse, Moo.</p> <h2>AUTHOR</h2>
<p>Toby Inkster &lt;tobyink@cpan.org&gt;.</p> <h2>COPYRIGHT AND LICENCE</h2>
<p>This software is copyright (c) 2013, 2019 by Toby Inkster.</p>
<p>This is free software; you can redistribute it and/or modify it under the same terms as the Perl 5 programming language system itself.</p> <h2>DISCLAIMER OF WARRANTIES</h2>
<p>THIS PACKAGE IS PROVIDED &quot;AS IS&quot; AND WITHOUT ANY EXPRESS OR IMPLIED WARRANTIES, INCLUDING, WITHOUT LIMITATION, THE IMPLIED WARRANTIES OF MERCHANTIBILITY AND FITNESS FOR A PARTICULAR PURPOSE.</p>
