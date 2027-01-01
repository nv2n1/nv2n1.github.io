---
title: "Class::MOP::Method::Accessor(3)"
name: "class-mop-method-accessor"
section: "3"
letter: "c"
url: "/docs/linux/man/3-class-mop-method-accessor/"
description: "Class::MOP::Method::Accessor – Method Meta Object for accessors"
---

<p>Class::MOP::Method::Accessor – Method Meta Object for accessors</p> <h2>VERSION</h2>
<p>version 2.4000</p> <h2>SYNOPSIS</h2>
<pre><code>    use Class::MOP::Method::Accessor;
    my $reader = Class::MOP::Method::Accessor-&gt;new(
        attribute     =&gt; $attribute,
        is_inline     =&gt; 1,
        accessor_type =&gt; 'reader',
    );
    $reader-&gt;body-&gt;execute($instance); # call the reader method</code></pre><h2>DESCRIPTION</h2>
<p>This is a subclass of &quot;Class::MOP::Method&quot; which is used by &quot;Class::MOP::Attribute&quot; to generate accessor code. It handles generation of readers, writers, predicates and clearers. For each type of method, it can either create a subroutine reference, or actually inline code by generating a string and &quot;eval&quot;'ing it.</p> <h2>METHODS</h2>
<dl> 
<dt><b>Class::MOP::Method::Accessor-&gt;new(%options)</b></dt> 
<dd>This returns a new &quot;Class::MOP::Method::Accessor&quot; based on the %options provided.</dd>
</dl> <ul> <li>attribute <p>This is the &quot;Class::MOP::Attribute&quot; for which accessors are being generated. This option is required.</p> </li> <li>accessor_type <p>This is a string which should be one of &quot;reader&quot;, &quot;writer&quot;, &quot;accessor&quot;, &quot;predicate&quot;, or &quot;clearer&quot;. This is the type of method being generated. This option is required.</p> </li> <li>is_inline <p>This indicates whether or not the accessor should be inlined. This defaults to false.</p> </li> <li>name <p>The method name (without a package name). This is required.</p> </li> <li>package_name <p>The package name for the method. This is required.</p> </li>
</ul> 
<dl> 
<dt><b>$metamethod</b><b>-&gt;accessor_type</b></dt> 
<dd>Returns the accessor type which was passed to &quot;new&quot;.</dd> 
<dt><b>$metamethod</b><b>-&gt;is_inline</b></dt> 
<dd>Returns a boolean indicating whether or not the accessor is inlined.</dd> 
<dt><b>$metamethod</b><b>-&gt;associated_attribute</b></dt> 
<dd>This returns the Class::MOP::Attribute object which was passed to &quot;new&quot;.</dd> 
<dt><b>$metamethod</b><b>-&gt;body</b></dt> 
<dd>The method itself is <i>generated</i> when the accessor object is constructed.</dd>
</dl> <h2>AUTHORS</h2>
<ul> <li>Stevan Little &lt;stevan@cpan.org&gt;</li> <li>Dave Rolsky &lt;autarch@urth.org&gt;</li> <li>Jesse Luehrs &lt;doy@cpan.org&gt;</li> <li>Shawn M Moore &lt;sartak@cpan.org&gt;</li> <li>יובל קוג'מן (Yuval Kogman) &lt;nothingmuch@woobling.org&gt;</li> <li>Karen Etheridge &lt;ether@cpan.org&gt;</li> <li>Florian Ragwitz &lt;rafl@debian.org&gt;</li> <li>Hans Dieter Pearcey &lt;hdp@cpan.org&gt;</li> <li>Chris Prather &lt;chris@prather.org&gt;</li> <li>Matt S Trout &lt;mstrout@cpan.org&gt;</li>
</ul> <h2>COPYRIGHT AND LICENSE</h2>
<p>This software is copyright (c) 2006 by Infinity Interactive, Inc.</p>
<p>This is free software; you can redistribute it and/or modify it under the same terms as the Perl 5 programming language system itself.</p>
