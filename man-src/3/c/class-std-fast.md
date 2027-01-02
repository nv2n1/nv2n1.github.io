---
title: "Class::Std::Fast(3)"
name: "class-std-fast"
section: "3"
letter: "c"
url: "/docs/linux/man/3-class-std-fast/"
description: "Class::Std::Fast – faster but less secure than Class::Std"
---

<p>Class::Std::Fast – faster but less secure than Class::Std</p> <h2>VERSION</h2>
<p>This document describes Class::Std::Fast 0.0.8</p> <h2>SYNOPSIS</h2>
<pre><code>    package MyClass;
    use Class::Std::Fast;
    1;
    package main;
    MyClass-&gt;new();</code></pre><h2>DESCRIPTION</h2>
<p>Class::Std::Fast allows you to use the beautiful API of Class::Std in a faster way than Class::Std does.</p>
<p>You can get the object's ident via scalarifiyng your object.</p>
<p>Getting the objects ident is still possible via the ident method, but it's faster to scalarify your object.</p> <h2>SUBROUTINES/METHODS</h2> <h3>new</h3>
<p>The constructor acts like Class::Std's constructor. For extended constructors see Constructors below.</p>

<pre>    package FastObject;
    use Class::Std::Fast;
    1;
    my $fast_obj = FastObject-&gt;new();
</pre> <h3>ident</h3>
<p>If you use Class::Std::Fast you shouldn't use this method. It's only existant for downward compatibility.</p>

<pre>    # insted of
    my $ident = ident $self;
    # use
    my $ident = ${$self};
</pre> <h3>initialize</h3>
<pre>    Class::Std::Fast::initialize();
</pre>
<p>Imported from Class::Std. Please look at the documentation from Class::Std for more details.</p> <h3>Methods for accessing Class::Std::Fast's internals</h3>
<p>Class::Std::Fast exposes some of it's internals to allow the construction of Class::Std::Fast based objects from outside the auto-generated constructors.</p>
<p>You should never use these methods for doing anything else. In fact you should not use these methods at all, unless you know what you're doing.</p> <h3>ID</h3>
<p>Returns an ID for the next object to construct.</p>
<p>If you ever need to override the constructor created by Class::Std::Fast, be sure to use Class::Std::Fast::ID as the source for the ID to assign to your blessed scalar.</p>
<p>More precisely, you should construct your object like this:</p>

<pre>    my $self = bless \do { my $foo = Class::Std::Fast::ID } , $class;
</pre>
<p>Every other method of constructing Class::Std::Fast - based objects will lead to data corruption (duplicate object IDs).</p> <h3>ID_GENERATOR_REF</h3>
<p>Returns a reference to the ID counter scalar.</p>
<p>The current value is the <b>next</b> object ID !</p>
<p>You should never use this method unless you're trying to create Class::Std::Fast objects from outside Class::Std::Fast (and possibly outside perl).</p>
<p>In case you do (like when creating perl objects in XS code), be sure to post-increment the ID counter <b>after</b> creating an object, which you may do from C with</p>

<pre>    sv_inc( SvRV(id_counter_ref) )
</pre> <h3>OBJECT_CACHE_REF</h3>
<p>Returns a reference to the object cache.</p>
<p>You should never use this method unless your're trying to (re-)create Class::Std::Fast objects from outside Class::Std::Fast (and possibly outside perl).</p>
<p>See &lt;L/EXTENSIONS TO Class::Std&gt; for a description of the object cache facility.</p> <h2>EXTENSIONS TO Class::Std</h2> <h3>Methods</h3>
<p><i>real_can</i></p>
<p>Class::Std::Fast saves away UNIVERSAL::can as Class::Std::Fast::real_can before overwriting it. You should not use real_can, because it does not check for subroutines implemented via AUTOMETHOD.</p>
<p>It is there if you need the old <b>can()</b> for speed reasons, and know what you're doing.</p> <h3>Constructors</h3>
<p>Class::Std::Fast allows the user to chose between several constructor options.</p>
<ul> <li>Standard constructor <p>No special synopsis. Acts like Class::Std's constructor</p> </li> <li>Basic constructor  <pre> use Class::Std::Fast qw(2);
 use Class::Std::Fast constructor =&gt; 'basic';
    </pre> <p>Does not call BUILD and START (and does not walk down the inheritance hierarchy calling BUILD and START).</p> <p>Does not perform any attribute initializations.</p> <p>Really fast, but very basic.</p> </li> <li>No constructor  <pre> use Class::Std::Fast qw(3);
 use Class::Std::Fast constructor =&gt; 'none';
    </pre> <p>No constructor is exported into the calling class.</p> <p>The recommended usage is:</p>  <pre> use Class::Std::Fast constructor =&gt; none;
 sub new {
     my $self = bless \do { my $foo = Class::Std::Fast::ID } , $_[0];
     # do what you need to do after that
 }
    </pre> <p>If you use the Object Cache (see below) the recommended usage is:</p>  <pre> use Class::Std::Fast constructor =&gt; 'none', cache =&gt; 1;
 sub new {
     my $self = pop @{ Class::Std::Fast::OBJECT_CACHE_REF()-&gt;{ $_[0] } }
        || bless \do { my $foo = Class::Std::Fast::ID() } , $_[0];
 }
    </pre> </li>
</ul> <h3>Destructors</h3>
<p>Class::Std sorts the @ISA hierarchy before traversing it to avoid cleaning up the wrong class first. However, this is unneccessary if the class in question has a linear inheritance tree.</p>
<p>Class authors may disable sorting by calling</p>

<pre> use Class::Std::Fast unsorted =&gt; 1;
</pre>
<p>Use only if you know your class' complete inheritance tree...</p> <h3>Object Cache</h3>
<p><i>Synopsis</i></p>

<pre> use Class::Std::Fast cache =&gt; 1;
</pre>
<p><i>Description</i></p>
<p>While inside out objects are basically an implementation of the Flyweight Pattern (object data is stored outside the object), there's still one aspect missing: object reuse. While Class::Std::Fast does not provide flyweights in the classical sense (one object re-used again and again), it provides something close to it: An object cache for re-using destroyed objects.</p>
<p>The object cache is implemented as a simple hash with the class names of the cached objects as keys, and a list ref of cached objects as values.</p>
<p>The object cache is filled by the DESTROY method exported into all Class::Std::Fast based objects: Instead of actually destroying the blessed scalar reference (Class::Std::Fast based objects are nothing more), the object to be destroyed is pushed into it's class' object cache.</p>
<p><b>new()</b> in turn does not need to create a new blessed scalar, but can just pop one off the object cache (which is a magnitude faster).</p>
<p>Using the object cache is recommended for persistent applications (like running under mod_perl), or applications creating and destroying lots of Class::Std::Fast based objects again and again.</p>
<p>The exported constructor automatically uses the Object Cache when caching is enabled by setting the cache import flag to a true value.</p>
<p>For an example of a user-defined constructor see &quot;Constructors&quot; above.</p>
<p><i>Memory overhead</i></p>
<p>The object cache trades speed for memory. This is a very perlish way for adressing performance issues, but may cause your application to blow up if you're short of memory.</p>
<p>On a 32bit Linux, Devel::Size reports 44 bytes for a Class::Std::Fast based object - so a cache containing 1 000 000 (one million) of objects needs around 50MB of memory (Devel Size only reports the memory use it can see - the actual usage is system dependent and something between 4 and 32 bytes more).</p>
<p>If you are anxious about falling short of memory, only enable caching for those classes whose objects you know to be frequently created and destroyed, and leave it turned off for the less frequently used classes - this gives you both speed benefits, and avoids holding a cache of object that will never be needed again.</p> <h2>DIAGNOSTICS</h2>
<p>see Class::Std.</p>
<p>Additional diagnostics are:</p>
<dl> 
<dt>•</dt> 
<dd>Class::Std::Fast loaded too late - put &gt;use Class::Std::Fast&lt; somewhere at the top of your application (warning) <p>Class::Std has been &quot;use&quot;d before Class::Std::Fast. While both classes happily coexist in one application, Class::Std::Fast must be loaded first for maximum speedup.</p> <p>This is due to both classes overwriting UNIVERSAL::can. Class::Std::Fast uses the original (fast) can where appropritate, but cannot access it if Class::Std has overwritten it before with it's (slow) replacement.</p> </dd>
</dl>  <h2>DEPENDENCIES</h2>
<ul> <li>version</li> <li>Class::Std</li> <li>Carp</li>
</ul> <h2>INCOMPATIBILITIES</h2>
<p>see Class::Std</p> <h2>BUGS AND LIMITATIONS</h2>
<ul> <li>You can't use the :SCALARIFY attribute for your Objects. <p>We use an increment for building identifiers and not Scalar::Util::refaddr like Class::Std.</p> </li> <li>Inheriting from non-Class::Std::Fast modules does not work <p>You cannot inherit from non-Class::Std::Fast classes, not even if you overwrite the default constructor. To be more precise, you cannot inherit from classes which use something different from numeric blessed scalar references as their objects. Even so inheriting from similarly contructed classes like Object::InsideOut could work, you would have to make sure that object IDs cannot be duplicated. It is therefore strongly discouraged to build classes with Class::Std::Fast derived from non-Class::Std::Fast classes.</p> <p>If you really need to inherit from non-Class::Std::Fast modules, make sure you use Class::Std::Fast::ID as described above for creating objects.</p> </li> <li>No runtime initialization with constructor =&gt; 'basic' / 'none' <p>When eval'ing Class::Std::Fast based classes using the basic constructor, make sure the last line is</p>  <pre> Class::Std::Fast::initialize();
    </pre> <p>In contrast to Class::Std, Class::Std::Fast performs no run-time initialization when the basic constructor is enabled, so your code has to do it itself.</p> <p>The same holds true for constructor =&gt; 'none', of course.</p> <p>CUMULATIVE, PRIVATE, RESTRICTED and anticumulative methods won't work if you leave out this line.</p> </li>
</ul> <h2>RCS INFORMATIONS</h2>
<dl> 
<dt>Last changed by</dt> 
<dd>$Author: ac0v $</dd> 
<dt>Id</dt> 
<dd>$Id: Fast.pm 469 2008-05-26 11:26:35Z ac0v $</dd> 
<dt>Revision</dt> 
<dd>$Revision: 469 $</dd> 
<dt>Date</dt> 
<dd>$Date: 2008-05-26 13:26:35 +0200 (Mon, 26 May 2008) $</dd> 
<dt>HeadURL</dt> 
<dd>$HeadURL: file:///var/svn/repos/Hyper/Class-Std-Fast/branches/0.0.8/lib/Class/Std/Fast.pm $</dd>
</dl> <h2>AUTHORS</h2>
<p>Andreas 'ac0v' Specht &quot;&lt;ACID@cpan.org&gt;&quot;</p>
<p>Martin Kutter &quot;&lt;martin.kutter@fen-net.de&gt;&quot;</p> <h2>LICENSE AND COPYRIGHT</h2>
<p>Copyright (c) 2007, Andreas Specht &quot;&lt;ACID@cpan.org&gt;&quot;. All rights reserved.</p>
<p>This module is free software; you can redistribute it and/or modify it under the same terms as Perl itself.</p>
