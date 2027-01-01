---
title: "Class::Method::Modifiers(3)"
name: "class-method-modifiers"
section: "3"
letter: "c"
url: "/docs/linux/man/3-class-method-modifiers/"
description: "Class::Method::Modifiers – Provides Moose-like method modifiers"
---

<p>Class::Method::Modifiers – Provides Moose-like method modifiers</p> <h2>VERSION</h2>
<p>version 2.15</p> <h2>SYNOPSIS</h2>
<pre><code>    package Child;
    use parent 'MyParent';
    use Class::Method::Modifiers;
    sub new_method { }
    before 'old_method' =&gt; sub {
        carp "old_method is deprecated, use new_method";
    };
    around 'other_method' =&gt; sub {
        my $orig = shift;
        my $ret = $orig-&gt;(@_);
        return $ret =~ /\d/ ? $ret : lc $ret;
    };
    after 'private', 'protected' =&gt; sub {
        debug "finished calling a dangerous method";
    };
    use Class::Method::Modifiers qw(fresh);
    fresh 'not_in_hierarchy' =&gt; sub {
        warn "freshly added method\n";
    };</code></pre><h2>DESCRIPTION</h2>
<p>Method modifiers are a convenient feature from the CLOS (Common Lisp Object System) world.</p>
<p>In its most basic form, a method modifier is just a method that calls &quot;$self-&gt;SUPER::foo(@_)&quot;. I for one have trouble remembering that exact invocation, so my classes seldom re-dispatch to their base classes. Very bad!</p>
<p>&quot;Class::Method::Modifiers&quot; provides three modifiers: &quot;before&quot;, &quot;around&quot;, and &quot;after&quot;. &quot;before&quot; and &quot;after&quot; are run just before and after the method they modify, but can not really affect that original method. &quot;around&quot; is run in place of the original method, with a hook to easily call that original method. See the &quot;MODIFIERS&quot; section for more details on how the particular modifiers work.</p>
<p>One clear benefit of using &quot;Class::Method::Modifiers&quot; is that you can define multiple modifiers in a single namespace. These separate modifiers don't need to know about each other. This makes top-down design easy. Have a base class that provides the skeleton methods of each operation, and have plugins modify those methods to flesh out the specifics.</p>
<p>Parent classes need not know about &quot;Class::Method::Modifiers&quot;. This means you should be able to modify methods in <i>any</i> subclass. See Term::VT102::ZeroBased for an example of subclassing with &quot;Class::Method::Modifiers&quot;.</p>
<p>In short, &quot;Class::Method::Modifiers&quot; solves the problem of making sure you call &quot;$self-&gt;SUPER::foo(@_)&quot;, and provides a cleaner interface for it.</p>
<p>As of version 1.00, &quot;Class::Method::Modifiers&quot; is faster in some cases than Moose. See <i>benchmark/method_modifiers.pl</i> in the Moose distribution.</p>
<p>&quot;Class::Method::Modifiers&quot; also provides an additional &quot;modifier&quot; type, &quot;fresh&quot;; see below.</p> <h2>MODIFIERS</h2>
<p>All modifiers let you modify one or multiple methods at a time. The names of multiple methods can be provided as a list or as an array-reference. Examples:</p>

<pre> before 'method' =&gt; sub { ... };
 before 'method1', 'method2' =&gt; sub { ... };
 before [ 'method1', 'method2' ] =&gt; sub { ... };
</pre> <h3>before method(s) =&gt; sub { ... };</h3>
<p>&quot;before&quot; is called before the method it is modifying. Its return value is totally ignored. It receives the same @_ as the method it is modifying would have received. You can modify the @_ the original method will receive by changing $_[0] and friends (or by changing anything inside a reference). This is a feature!</p> <h3>after method(s) =&gt; sub { ... };</h3>
<p>&quot;after&quot; is called after the method it is modifying. Its return value is totally ignored. It receives the same @_ as the method it is modifying received, mostly. The original method can modify @_ (such as by changing $_[0] or references) and &quot;after&quot; will see the modified version. If you don't like this behavior, specify both a &quot;before&quot; and &quot;after&quot;, and copy the @_ during &quot;before&quot; for &quot;after&quot; to use.</p> <h3>around method(s) =&gt; sub { ... };</h3>
<p>&quot;around&quot; is called instead of the method it is modifying. The method you're overriding is passed in as the first argument (called $orig by convention). Watch out for contextual return values of $orig.</p>
<p>You can use &quot;around&quot; to:</p>
<dl> 
<dt>Pass $orig a different @_</dt> 
<dd> <pre>    around 'method' =&gt; sub {
        my $orig = shift;
        my $self = shift;
        $orig-&gt;($self, reverse @_);
    };
    </pre> </dd> 
<dt>Munge the return value of $orig</dt> 
<dd> <pre>    around 'method' =&gt; sub {
        my $orig = shift;
        ucfirst $orig-&gt;(@_);
    };
    </pre> </dd> 
<dt>Avoid calling $orig -- conditionally</dt> 
<dd> <pre>    around 'method' =&gt; sub {
        my $orig = shift;
        return $orig-&gt;(@_) if time() % 2;
        return &quot;no dice, captain&quot;;
    };
    </pre> </dd>
</dl> <h3>fresh method(s) =&gt; sub { ... };</h3>
<p>(Available since version 2.00)</p>
<p>Unlike the other modifiers, this does not modify an existing method. Ordinarily, &quot;fresh&quot; merely installs the coderef as a method in the appropriate class; but if the class hierarchy already contains a method of the same name, an exception is thrown. The idea of this &quot;modifier&quot; is to increase safety when subclassing. Suppose you're writing a subclass of a class Some::Base, and adding a new method:</p>

<pre>    package My::Subclass;
    use base 'Some::Base';
    sub foo { ... }
</pre>
<p>If a later version of Some::Base also adds a new method named &quot;foo&quot;, your method will shadow that method. Alternatively, you can use &quot;fresh&quot; to install the additional method into your subclass:</p>

<pre>    package My::Subclass;
    use base 'Some::Base';
    use Class::Method::Modifiers 'fresh';
    fresh 'foo' =&gt; sub { ... };
</pre>
<p>Now upgrading Some::Base to a version with a conflicting &quot;foo&quot; method will cause an exception to be thrown; seeing that error will give you the opportunity to fix the problem (perhaps by picking a different method name in your subclass, or similar).</p>
<p>Creating fresh methods with &quot;install_modifier&quot; (see below) provides a way to get similar safety benefits when adding local monkeypatches to existing classes; see &lt;http://aaroncrane.co.uk/talks/monkey_patching_subclassing/&gt;.</p>
<p>For API compatibility reasons, this function is exported only when you ask for it specifically, or for &quot;:all&quot;.</p> <h3>install_modifier $package, $type, @names, sub { ... }</h3>
<p>&quot;install_modifier&quot; is like &quot;before&quot;, &quot;after&quot;, &quot;around&quot;, and &quot;fresh&quot; but it also lets you dynamically select the modifier type ('before', 'after', 'around', 'fresh') and package that the method modifiers are installed into. This expert-level function is exported only when you ask for it specifically, or for &quot;:all&quot;.</p> <h2>NOTES</h2>
<p>All three normal modifiers; &quot;before&quot;, &quot;after&quot;, and &quot;around&quot;; are exported into your namespace by default. You may &quot;use Class::Method::Modifiers ()&quot; to avoid modifying your namespace. I may steal more features from Moose, namely &quot;super&quot;, &quot;override&quot;, &quot;inner&quot;, &quot;augment&quot;, and whatever the Moose folks come up with next.</p>
<p>Note that the syntax and semantics for these modifiers is directly borrowed from Moose (the implementations, however, are not).</p>
<p>Class::Trigger shares a few similarities with &quot;Class::Method::Modifiers&quot;, and they even have some overlap in purpose -- both can be used to implement highly pluggable applications. The difference is that Class::Trigger provides a mechanism for easily letting parent classes to invoke hooks defined by other code. &quot;Class::Method::Modifiers&quot; provides a way of overriding/augmenting methods safely, and the parent class need not know about it.</p> <h3>:lvalue METHODS</h3>
<p>When adding &quot;before&quot; or &quot;after&quot; modifiers, the wrapper method will be an lvalue method if the wrapped sub is, and assigning to the method will propagate to the wrapped method as expected. For &quot;around&quot; modifiers, it is the modifier sub that determines if the wrapper method is an lvalue method.</p> <h2>CAVEATS</h2>
<p>It is erroneous to modify a method that doesn't exist in your class's inheritance hierarchy. If this occurs, an exception will be thrown when the modifier is defined.</p>
<p>It doesn't yet play well with &quot;caller&quot;. There are some &quot;TODO&quot; tests for this. Don't get your hopes up though!</p>
<p>Applying modifiers to array lvalue methods is not fully supported. Attempting to assign to an array lvalue method that has an &quot;after&quot; modifier applied will result in an error. Array lvalue methods are not well supported by perl in general, and should be avoided.</p> <h2>MAJOR VERSION CHANGES</h2>
<p>This module was bumped to 1.00 following a complete reimplementation, to indicate breaking backwards compatibility. The &quot;guard&quot; modifier was removed, and the internals are completely different.</p>
<p>The new version is a few times faster with half the code. It's now even faster than Moose.</p>
<p>Any code that just used modifiers should not change in behavior, except to become more correct. And, of course, faster. :)</p> <h2>SEE ALSO</h2>
<ul> <li>Class::Method::Modifiers::Fast</li> <li>Moose</li> <li>Class::Trigger</li> <li>Class::MOP::Method::Wrapped</li> <li>MRO::Compat</li> <li>CLOS &lt;https://en.wikipedia.org/wiki/Common_Lisp_Object_System&gt;</li>
</ul> <h2>ACKNOWLEDGMENTS</h2>
<p>Thanks to Stevan Little for Moose, I would never have known about method modifiers otherwise.</p>
<p>Thanks to Matt Trout and Stevan Little for their advice.</p> <h2>SUPPORT</h2>
<p>Bugs may be submitted through the RT bug tracker &lt;https://rt.cpan.org/Public/Dist/Display.html?Name=Class-Method-Modifiers&gt; (or bug-Class-Method-Modifiers@rt.cpan.org &lt;mailto:bug-Class-Method-Modifiers@rt.cpan.org&gt;).</p> <h2>AUTHOR</h2>
<p>Shawn M Moore &lt;sartak@gmail.com&gt;</p> <h2>CONTRIBUTORS</h2>
<ul> <li>Karen Etheridge &lt;ether@cpan.org&gt;</li> <li>Shawn M Moore &lt;code@sartak.org&gt;</li> <li>Graham Knop &lt;haarg@haarg.org&gt;</li> <li>Aaron Crane &lt;arc@cpan.org&gt;</li> <li>Peter Rabbitson &lt;ribasushi@cpan.org&gt;</li> <li>David Steinbrunner &lt;dsteinbrunner@pobox.com&gt;</li> <li>gfx &lt;gfuji@cpan.org&gt;</li> <li>Justin Hunter &lt;justin.d.hunter@gmail.com&gt;</li> <li>mannih &lt;github@lxxi.org&gt;</li> <li>Yves Orton &lt;demerphq@gmail.com&gt;</li>
</ul> <h2>COPYRIGHT AND LICENSE</h2>
<p>This software is copyright (c) 2007 by Shawn M Moore.</p>
<p>This is free software; you can redistribute it and/or modify it under the same terms as the Perl 5 programming language system itself.</p>
