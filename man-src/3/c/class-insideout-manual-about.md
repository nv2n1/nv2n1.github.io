---
title: "Class::InsideOut::Manual::About(3)"
name: "class-insideout-manual-about"
section: "3"
letter: "c"
url: "/docs/linux/man/3-class-insideout-manual-about/"
description: "Class::InsideOut::Manual::About – guide to this and other implementations of the inside-out technique"
---

<p>Class::InsideOut::Manual::About – guide to this and other implementations of the inside-out technique</p> <h2>VERSION</h2>
<p>version 1.14</p> <h2>DESCRIPTION</h2>
<p>This manual provides an overview of the inside-out technique and its application within &quot;Class::InsideOut&quot; and other modules. It also provides a list of references for further study.</p> <h3>Inside-out object basics</h3>
<p>Inside-out objects use the blessed reference as an index into lexical data structures holding object properties, rather than using the blessed reference itself as a data structure.</p>

<pre>  $self-&gt;{ name }        = &quot;Larry&quot;; # classic, hash-based object
  $name{ refaddr $self } = &quot;Larry&quot;; # inside-out
</pre>
<p>The inside-out approach offers three major benefits:</p>
<ul> <li>Enforced encapsulation: object properties cannot be accessed directly from outside the lexical scope that declared them</li> <li>Making the property name part of a lexical variable rather than a hash-key means that typos in the name will be caught as compile-time errors (if using strict)</li> <li>If the memory address of the blessed reference is used as the index, the reference can be of any type</li>
</ul>
<p>In exchange for these benefits, robust implementation of inside-out objects can be quite complex. &quot;Class::InsideOut&quot; manages that complexity.</p> <h3>Philosophy of &quot;Class::InsideOut&quot;</h3>
<p>&quot;Class::InsideOut&quot; provides a set of tools for building safe inside-out classes with maximum flexibility.</p>
<p>It aims to offer minimal restrictions beyond those necessary for robustness of the inside-out technique. All capabilities necessary for robustness should be automatic. Anything that can be optional should be. The design should not introduce new restrictions unrelated to inside-out objects, such as attributes and &quot;CHECK&quot; blocks that cause problems for &quot;mod_perl&quot; or the use of source filters for syntactic sugar.</p>
<p>As a result, only a few things are mandatory:</p>
<ul> <li>Properties must be based on hashes and declared via &quot;property&quot;</li> <li>Property hashes must be keyed on the &quot;Scalar::Util::refaddr&quot;</li> <li>&quot;register&quot; must be called on all new objects</li>
</ul>
<p>All other implementation details, including constructors, initializers and class inheritance management are left to the user (though a very simple constructor is available as a convenience). This does requires some additional work, but maximizes freedom. &quot;Class::InsideOut&quot; is intended to be a base class providing only fundamental features. Subclasses of &quot;Class::InsideOut&quot; could be written that build upon it to provide particular styles of constructor, destructor and inheritance support.</p> <h3>Other modules on CPAN</h3>
<ul> <li>Object::InsideOut -- This is perhaps the most full-featured, robust implementation of inside-out objects currently on CPAN. It is highly recommended if a more full-featured inside-out object builder is needed. Its array-based mode is faster than hash-based implementations, but black-box inheritance is handled via delegation, which imposes certain limitations.</li> <li>Class::Std -- Despite the name, this does not reflect currently known best practices for inside-out objects. Does not provide thread-safety with CLONE and doesn't support black-box inheritance. Has a robust inheritance/initialization system.</li> <li>Class::BuildMethods -- Generates accessors with encapsulated storage using a flyweight inside-out variant. Lexicals properties are hidden; accessors must be used everywhere. Not thread-safe.</li> <li>Lexical::Attributes -- The original inside-out implementation, but missing some key features like thread-safety. Also, uses source filters to provide Perl-6-like object syntax. Not thread-safe.</li> <li>Class::MakeMethods::Templates::InsideOut -- Not a very robust implementation. Not thread-safe. Not overloading-safe. Has a steep learning curve for the Class::MakeMethods system.</li> <li>Object::LocalVars -- My own original thought experiment with 'outside-in' objects and local variable aliasing. Not safe for any production use and offers very weak encapsulation.</li>
</ul> <h3>References for further study</h3>
<p>Much of the Perl community discussion of inside-out objects has taken place on Perlmonks (&lt;http://perlmonks.org&gt;). My scratchpad there has a fairly comprehensive list of articles (&lt;http://perlmonks.org/index.pl?node_id=360998&gt;). Some of the more informative articles include:</p>
<ul> <li>Abigail-II. &quot;Re: Where/When is OO useful?&quot;. July 1, 2002. &lt;http://perlmonks.org/index.pl?node_id=178518&gt;</li> <li>Abigail-II. &quot;Re: Tutorial: Introduction to Object-Oriented Programming&quot;. December 11, 2002. &lt;http://perlmonks.org/index.pl?node_id=219131&gt;</li> <li>demerphq. &quot;Yet Another Perl Object Model (Inside Out Objects)&quot;. December 14, 2002. &lt;http://perlmonks.org/index.pl?node_id=219924&gt;</li> <li>xdg. &quot;Threads and fork and CLONE, oh my!&quot;. August 11, 2005. &lt;http://perlmonks.org/index.pl?node_id=483162&gt;</li> <li>jdhedden. &quot;Anti-inside-out-object-ism&quot;. December 9, 2005. &lt;http://perlmonks.org/index.pl?node_id=515650&gt;</li>
</ul> <h2>SEE ALSO</h2>
<ul> <li>Class::InsideOut</li> <li>Class::InsideOut::Manual::Advanced</li>
</ul> <h2>AUTHOR</h2>
<p>David Golden &lt;dagolden@cpan.org&gt;</p> <h2>COPYRIGHT AND LICENSE</h2>
<p>This software is Copyright (c) 2006 by David A. Golden.</p>
<p>This is free software, licensed under:</p>

<pre>  The Apache License, Version 2.0, January 2004
</pre>
