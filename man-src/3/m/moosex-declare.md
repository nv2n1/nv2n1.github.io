---
title: "MooseX::Declare(3)"
name: "moosex-declare"
section: "3"
letter: "m"
url: "/docs/linux/man/3-moosex-declare/"
description: "MooseX::Declare – (DEPRECATED) Declarative syntax for Moose"
---

<p>MooseX::Declare – (DEPRECATED) Declarative syntax for Moose</p> <h2>VERSION</h2>
<p>version 0.43</p> <h2>SYNOPSIS</h2>
<pre><code>    use MooseX::Declare;
    class BankAccount {
        has 'balance' =&gt; ( isa =&gt; 'Num', is =&gt; 'rw', default =&gt; 0 );
        method deposit (Num $amount) {
            $self-&gt;balance( $self-&gt;balance + $amount );
        }
        method withdraw (Num $amount) {
            my $current_balance = $self-&gt;balance();
            ( $current_balance &gt;= $amount )
                || confess "Account overdrawn";
            $self-&gt;balance( $current_balance - $amount );
        }
    }
    class CheckingAccount extends BankAccount {
        has 'overdraft_account' =&gt; ( isa =&gt; 'BankAccount', is =&gt; 'rw' );
        before withdraw (Num $amount) {
            my $overdraft_amount = $amount - $self-&gt;balance();
            if ( $self-&gt;overdraft_account &amp;&amp; $overdraft_amount &gt; 0 ) {
                $self-&gt;overdraft_account-&gt;withdraw($overdraft_amount);
                $self-&gt;deposit($overdraft_amount);
            }
        }
    }</code></pre><h2>DESCRIPTION</h2>
<p>This module provides syntactic sugar for Moose, the postmodern object system for Perl 5. When used, it sets up the &quot;class&quot; and &quot;role&quot; keywords.</p>
<p><b>Note:</b> Please see the &quot;WARNING&quot; section below!</p> <h2>KEYWORDS</h2> <h3>class</h3>
<pre>    class Foo { ... }
    my $anon_class = class { ... };
</pre>
<p>Declares a new class. The class can be either named or anonymous, depending on whether or not a classname is given. Within the class definition Moose and MooseX::Method::Signatures are set up automatically in addition to the other keywords described in this document. At the end of the definition the class will be made immutable. namespace::autoclean is injected to clean up Moose and other imports for you.</p>
<p>Because of the way the options are parsed, you cannot have a class named &quot;is&quot;, &quot;with&quot; or &quot;extends&quot;.</p>
<p>It's possible to specify options for classes:</p>
<dl> 
<dt>extends</dt> 
<dd> <pre>    class Foo extends Bar { ... }
    </pre> <p>Sets a superclass for the class being declared.</p> </dd> 
<dt>with</dt> 
<dd> <pre>    class Foo with Role             { ... }
    class Foo with Role1 with Role2 { ... }
    class Foo with (Role1, Role2)   { ... }
    </pre> <p>Applies a role or roles to the class being declared.</p> </dd> 
<dt>is mutable</dt> 
<dd> <pre>    class Foo is mutable { ... }
    </pre> <p>Causes the class not to be made immutable after its definition.</p> <p>Options can also be provided for anonymous classes using the same syntax:</p>  <pre>    my $meta_class = class with Role;
    </pre> </dd>
</dl> <h3>role</h3>
<pre>    role Foo { ... }
    my $anon_role = role { ... };
</pre>
<p>Declares a new role. The role can be either named or anonymous, depending on whether or not a name is given. Within the role definition Moose::Role and MooseX::Method::Signatures are set up automatically in addition to the other keywords described in this document. Again, namespace::autoclean is injected to clean up Moose::Role and other imports for you.</p>
<p>It's possible to specify options for roles:</p>
<dl> 
<dt>with</dt> 
<dd> <pre>    role Foo with Bar { ... }
    </pre> <p>Applies a role to the role being declared.</p> </dd>
</dl> <h3>before / after / around / override / augment</h3>
<pre>    before   foo ($x, $y, $z) { ... }
    after    bar ($x, $y, $z) { ... }
    around   baz ($x, $y, $z) { ... }
    override moo ($x, $y, $z) { ... }
    augment  kuh ($x, $y, $z) { ... }
</pre>
<p>Add a method modifier. Those work like documented in Moose, except for the slightly nicer syntax and the method signatures, which work like documented in MooseX::Method::Signatures.</p>
<p>For the &quot;around&quot; modifier an additional argument called $orig is automatically set up as the invocant for the method.</p> <h3>clean</h3>
<p>Sometimes you don't want the automatic cleaning the &quot;class&quot; and &quot;role&quot; keywords provide using namespace::autoclean. In those cases you can specify the &quot;dirty&quot; trait for your class or role:</p>

<pre>    use MooseX::Declare;
    class Foo is dirty { ... }
</pre>
<p>This will prevent cleaning of your namespace, except for the keywords imported from &quot;Moose&quot; or &quot;Moose::Role&quot;. Additionally, a &quot;clean&quot; keyword is provided, which allows you to explicitly clean all functions that were defined prior to calling &quot;clean&quot;. Here's an example:</p>

<pre>    use MooseX::Declare;
    class Foo is dirty {
        sub helper_function { ... }
        clean;
        method foo ($stuff) { ...; return helper_function($stuff); }
    }
</pre>
<p>With that, the helper function won't be available as a method to a user of your class, but you're still able to use it inside your class.</p> <h2>NOTE ON IMPORTS</h2>
<p>When creating a class with MooseX::Declare like:</p>

<pre>    use MooseX::Declare;
    class Foo { ... }
</pre>
<p>What actually happens is something like this:</p>

<pre>    {
        package Foo;
        use Moose;
        use namespace::autoclean;
        ...
        __PACKAGE__-&gt;meta-&gt;make_immutable;
    }
</pre>
<p>So if you declare imports outside the class, the symbols get imported into the &quot;main::&quot; namespace, not the class' namespace. The symbols then cannot be called from within the class:</p>

<pre>    use MooseX::Declare;
    use Data::Dump qw/dump/;
    class Foo {
        method dump($value) { return dump($value) } # Data::Dump::dump IS NOT in Foo::
        method pp($value)   { $self-&gt;dump($value) } # an alias for our dump method
    }
</pre>
<p>To solve this, only import MooseX::Declare outside the class definition (because you have to). Make all other imports inside the class definition.</p>

<pre>    use MooseX::Declare;
    class Foo {
        use Data::Dump qw/dump/;
        method dump($value) { return dump($value) } # Data::Dump::dump IS in Foo::
        method pp($value)   { $self-&gt;dump($value) } # an alias for our dump method
    }
    Foo-&gt;new-&gt;dump($some_value);
    Foo-&gt;new-&gt;pp($some_value);
</pre>
<p><b>NOTE</b> that the import &quot;Data::Dump::dump()&quot; and the method &quot;Foo::dump()&quot;, although having the same name, do not conflict with each other, because the imported &quot;dump&quot; function will be cleaned during compile time, so only the method remains there at run time. If you want to do more esoteric things with imports, have a look at the &quot;clean&quot; keyword and the &quot;dirty&quot; trait.</p> <h2>WARNING</h2>
<p><b>Warning:</b> MooseX::Declare is based on Devel::Declare, a giant bag of crack originally implemented by mst with the goal of upsetting the perl core developers so much by its very existence that they implemented proper keyword handling in the core.</p>
<p>As of perl5 version 14, this goal has been achieved, and modules such as Devel::CallParser, Function::Parameters, and Keyword::Simple provide mechanisms to mangle perl syntax that don't require hallucinogenic drugs to interpret the error messages they produce.</p>
<p>If you want to use declarative syntax in new code, please for the love of kittens get yourself a recent perl and look at Moops instead.</p> <h2>SEE ALSO</h2>
<ul> <li>Moose</li> <li>Moose::Role</li> <li>MooseX::Method::Signatures</li> <li>namespace::autoclean</li> <li>vim syntax: &lt;http://www.vim.org/scripts/script.php?script_id=2526&gt;</li> <li>emacs syntax: &lt;http://github.com/jrockway/cperl-mode&gt;</li> <li>Geany syntax + notes: &lt;http://www.cattlegrid.info/blog/2009/09/moosex-declare-geany-syntax.html&gt;</li> <li>Devel::CallParser</li> <li>Function::Parameters</li> <li>Keyword::Simple</li> <li>Moops</li>
</ul> <h2>AUTHOR</h2>
<p>Florian Ragwitz &lt;rafl@debian.org&gt;</p> <h2>CONTRIBUTORS</h2>
<ul> <li>Karen Etheridge &lt;ether@cpan.org&gt;</li> <li>Piers Cawley &lt;pdcawley@bofh.org.uk&gt;</li> <li>Robert 'phaylon' Sedlacek &lt;rs@474.at&gt;</li> <li>Ash Berlin &lt;ash_github@firemirror.com&gt;</li> <li>Nick Perez &lt;nperez@cpan.org&gt;</li> <li>Nelo Onyiah &lt;nelo.onyiah@gmail.com&gt;</li> <li>Chas. J. Owens IV &lt;chas.owens@gmail.com&gt;</li> <li>leedo &lt;lee@laylward.com&gt;</li> <li>Michele Beltrame &lt;arthas@cpan.org&gt;</li> <li>Frank Wiegand &lt;fwie@cpan.org&gt;</li> <li>David Steinbrunner &lt;dsteinbrunner@pobox.com&gt;</li> <li>Oleg Kostyuk &lt;cub.uanic@gmail.com&gt;</li> <li>Dave Rolsky &lt;autarch@urth.org&gt;</li> <li>Rafael Kitover &lt;rkitover@io.com&gt;</li> <li>Chris Prather &lt;chris@prather.org&gt;</li> <li>Stevan Little &lt;stevan.little@iinteractive.com&gt;</li> <li>Tomas Doran &lt;bobtfish@bobtfish.net&gt;</li> <li>Yanick Champoux &lt;yanick@babyl.dyndns.org&gt;</li> <li>Justin Hunter &lt;justin.d.hunter@gmail.com&gt;</li>
</ul> <h2>COPYRIGHT AND LICENSE</h2>
<p>This software is copyright (c) 2008 by Florian Ragwitz.</p>
<p>This is free software; you can redistribute it and/or modify it under the same terms as the Perl 5 programming language system itself.</p>
