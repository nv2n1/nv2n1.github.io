---
title: "MRO::Compat(3)"
name: "mro-compat"
section: "3"
letter: "m"
url: "/docs/linux/man/3-mro-compat/"
description: "MRO::Compat – mro::* interface compatibility for Perls < 5.9.5"
---

<p>MRO::Compat – mro::* interface compatibility for Perls &lt; 5.9.5</p> <h2>SYNOPSIS</h2>
<pre><code>   package PPP;      use base qw/Exporter/;
   package X;        use base qw/PPP/;
   package Y;        use base qw/PPP/;
   package Z;        use base qw/PPP/;
   package FooClass; use base qw/X Y Z/;
   package main;
   use MRO::Compat;
   my $linear = mro::get_linear_isa('FooClass');
   print join(q{, }, @$linear);
   # Prints: FooClass, X, PPP, Exporter, Y, Z</code></pre><h2>DESCRIPTION</h2>
<p>The &quot;mro&quot; namespace provides several utilities for dealing with method resolution order and method caching in general in Perl 5.9.5 and higher.</p>
<p>This module provides those interfaces for earlier versions of Perl (back to 5.6.0 anyways).</p>
<p>It is a harmless no-op to use this module on 5.9.5+. That is to say, code which properly uses MRO::Compat will work unmodified on both older Perls and 5.9.5+.</p>
<p>If you're writing a piece of software that would like to use the parts of 5.9.5+'s mro:: interfaces that are supported here, and you want compatibility with older Perls, this is the module for you.</p>
<p>Some parts of this code will work better and/or faster with Class::C3::XS installed (which is an optional prereq of Class::C3, which is in turn a prereq of this package), but it's not a requirement.</p>
<p>This module never exports any functions. All calls must be fully qualified with the &quot;mro::&quot; prefix.</p>
<p>The interface documentation here serves only as a quick reference of what the function basically does, and what differences between MRO::Compat and 5.9.5+ one should look out for. The main docs in 5.9.5's mro are the real interface docs, and contain a lot of other useful information.</p> <h2>Functions</h2> <h3>mro::get_linear_isa($classname[, $type])</h3>
<p>Returns an arrayref which is the linearized &quot;ISA&quot; of the given class. Uses whichever MRO is currently in effect for that class by default, or the given MRO (either &quot;c3&quot; or &quot;dfs&quot; if specified as $type).</p>
<p>The linearized ISA of a class is a single ordered list of all of the classes that would be visited in the process of resolving a method on the given class, starting with itself. It does not include any duplicate entries.</p>
<p>Note that &quot;UNIVERSAL&quot; (and any members of &quot;UNIVERSAL&quot;'s MRO) are not part of the MRO of a class, even though all classes implicitly inherit methods from &quot;UNIVERSAL&quot; and its parents.</p> <h3>mro::import</h3>
<p>This allows the &quot;use mro 'dfs'&quot; and &quot;use mro 'c3'&quot; syntaxes, providing you &quot;use MRO::Compat&quot; first. Please see the &quot;USING C3&quot; section for additional details.</p> <h3>mro::set_mro($classname, $type)</h3>
<p>Sets the mro of $classname to one of the types &quot;dfs&quot; or &quot;c3&quot;. Please see the &quot;USING C3&quot; section for additional details.</p> <h3>mro::get_mro($classname)</h3>
<p>Returns the MRO of the given class (either &quot;c3&quot; or &quot;dfs&quot;).</p>
<p>It considers any Class::C3-using class to have C3 MRO even before <b>Class::C3::initialize()</b> is called.</p> <h3>mro::get_isarev($classname)</h3>
<p>Returns an arrayref of classes who are subclasses of the given classname. In other words, classes in whose @ISA hierarchy we appear, no matter how indirectly.</p>
<p>This is much slower on pre-5.9.5 Perls with MRO::Compat than it is on 5.9.5+, as it has to search the entire package namespace.</p> <h3>mro::is_universal($classname)</h3>
<p>Returns a boolean status indicating whether or not the given classname is either &quot;UNIVERSAL&quot; itself, or one of &quot;UNIVERSAL&quot;'s parents by @ISA inheritance.</p>
<p>Any class for which this function returns true is &quot;universal&quot; in the sense that all classes potentially inherit methods from it.</p> <h3>mro::invalidate_all_method_caches</h3>
<p>Increments &quot;PL_sub_generation&quot;, which invalidates method caching in all packages.</p>
<p>Please note that this is rarely necessary, unless you are dealing with a situation which is known to confuse Perl's method caching.</p> <h3>mro::method_changed_in($classname)</h3>
<p>Invalidates the method cache of any classes dependent on the given class. In MRO::Compat on pre-5.9.5 Perls, this is an alias for &quot;mro::invalidate_all_method_caches&quot; above, as pre-5.9.5 Perls have no other way to do this. It will still enforce the requirement that you pass it a classname, for compatibility.</p>
<p>Please note that this is rarely necessary, unless you are dealing with a situation which is known to confuse Perl's method caching.</p> <h3>mro::get_pkg_gen($classname)</h3>
<p>Returns an integer which is incremented every time a local method of or the @ISA of the given package changes on Perl 5.9.5+. On earlier Perls with this MRO::Compat module, it will probably increment a lot more often than necessary.</p> <h2>USING C3</h2>
<p>While this module makes the 5.9.5+ syntaxes &quot;use mro 'c3'&quot; and &quot;mro::set_mro(&quot;Foo&quot;, 'c3')&quot; available on older Perls, it does so merely by passing off the work to Class::C3.</p>
<p>It does not remove the need for you to call &quot;Class::C3::initialize()&quot;, &quot;Class::C3::reinitialize()&quot;, and/or &quot;Class::C3::uninitialize()&quot; at the appropriate times as documented in the Class::C3 docs. These three functions are always provided by MRO::Compat, either via Class::C3 itself on older Perls, or directly as no-ops on 5.9.5+.</p> <h2>SEE ALSO</h2>
<p>Class::C3</p>
<p>mro</p> <h2>AUTHOR</h2>
<p>Brandon L. Black, &lt;blblack@gmail.com&gt;</p> <h2>COPYRIGHT AND LICENSE</h2>
<p>Copyright 2007-2008 Brandon L. Black &lt;blblack@gmail.com&gt;</p>
<p>This library is free software; you can redistribute it and/or modify it under the same terms as Perl itself.</p>
