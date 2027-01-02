---
title: "Class::Accessor::Class(3)"
name: "class-accessor-class"
section: "3"
letter: "c"
url: "/docs/linux/man/3-class-accessor-class/"
description: "Class::Accessor::Class – simple class variable accessors"
---

<p>Class::Accessor::Class – simple class variable accessors</p> <h2>VERSION</h2>
<p>version 0.504</p> <h2>SYNOPSIS</h2>
<p>Set up a module with class accessors:</p><pre><code> package Text::Fortune;
 use base qw(Class::Accessor::Class Exporter);
 Robot-&gt;mk_class_accessors(qw(language offensive collection));
 sub fortune { 
   if (__PACKAGE__-&gt;offensive) {
         ..</code></pre><p>Then, when using the module:</p><pre><code> use Text::Fortune;
 Text::Fortune-&gt;offensive(1);
 print fortune; # prints an offensive fortune
 Text::Fortune-&gt;language('EO');
 print fortune; # prints an offensive fortune in Esperanto</code></pre><h2>DESCRIPTION</h2>
<p>Class::Accessor::Class provides a simple way to create accessor and mutator methods for class variables, just as Class::Accessor provides for objects. It can use either an enclosed lexical variable, or a package variable.</p>
<p>This module was once implemented in terms of Class::Accessor, but changes to that module broke this relationship. Class::Accessor::Class is still a subclass of Class::Accessor, strictly for historical reasons. As a side benefit, a class that isa Class::Accessor::Class is also a Class::Accessor and can use its methods.</p> <h2>PERL VERSION SUPPORT</h2>
<p>This code is effectively abandonware. Although releases will sometimes be made to update contact info or to fix packaging flaws, bug reports will mostly be ignored. Feature requests are even more likely to be ignored. (If someone takes up maintenance of this code, they will presumably remove this notice.)</p> <h2>METHODS</h2> <h3>mk_class_accessors</h3>
<pre> package Foo;
 use base qw(Class::Accessor::Class);
 Foo-&gt;mk_class_accessors(qw(foo bar baz));
 Foo-&gt;foo(10);
 my $obj = new Foo;
 print $obj-&gt;foo;   # 10
</pre>
<p>This method adds accessors for the named class variables. The accessor will get or set a lexical variable to which the accessor is the only access.</p> <h3>mk_package_accessors</h3>
<pre> package Foo;
 use base qw(Class::Accessor::Class);
 Foo-&gt;mk_package_accessors(qw(foo bar baz));
 Foo-&gt;foo(10);
 my $obj = new Foo;
 print $obj-&gt;foo;   # 10
 print $Foo::foo;    # 10
</pre>
<p>This method adds accessors for the named class variables. The accessor will get or set the named variable in the package's symbol table.</p> <h2>DETAILS</h2> <h3>make_class_accessor</h3>
<pre> $accessor = Class-&gt;make_class_accessor($field);
</pre>
<p>This method generates a subroutine reference which acts as an accessor for the named field.</p> <h3>make_package_accessor</h3>
<pre> $accessor = Class-&gt;make_package_accessor($field);
</pre>
<p>This method generates a subroutine reference which acts as an accessor for the named field, which is stored in the scalar named &quot;field&quot; in &quot;Class&quot;'s symbol table.</p>
<p>This can be useful for dealing with legacy code, but using package variables is almost never a good idea for new code. Use this with care.</p> <h2>AUTHOR</h2>
<p>Ricardo SIGNES &lt;rjbs@semiotic.systems&gt;</p> <h2>COPYRIGHT AND LICENSE</h2>
<p>This software is copyright (c) 2004 by Ricardo SIGNES.</p>
<p>This is free software; you can redistribute it and/or modify it under the same terms as the Perl 5 programming language system itself.</p>
