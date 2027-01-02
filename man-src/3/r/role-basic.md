---
title: "Role::Basic(3)"
name: "role-basic"
section: "3"
letter: "r"
url: "/docs/linux/man/3-role-basic/"
description: "Role::Basic – Just roles. Nothing else."
---

<p>Role::Basic – Just roles. Nothing else.</p> <h2>VERSION</h2>
<p>Version 0.13</p> <h2>SYNOPSIS</h2>
<p>In a role:</p><pre><code>    package Does::Serialize::AsYAML;
    use Role::Basic;
    use YAML::Syck;
    requires 'as_hash';
    sub serialize {
        my $self = shift;
        return Dump( $self-&gt;as_hash );
    }
    1;</code></pre><p>In your class:</p><pre><code>    package My::Class;
    use Role::Basic 'with';
    with qw(
        Does::Serialize::AsYAML
    );
    sub as_hash { ... } # because the role requires it</code></pre><h2>BETA CODE</h2>
<p>This code appears to be stable and currently passes over 300 tests. We've not (yet) heard of any bugs. There are no functional changes with this release. It's merely here to let early-adopters know it's safe to give it a spin.</p> <h2>DESCRIPTION</h2>
<p>For an extended discussion, see &lt;http://blogs.perl.org/users/ovid/2010/12/rolebasic---when-you-only-want-roles.html&gt;.</p>
<p>Sometimes you want roles. You're not sure about Moose, Mouse, Moo and what <i>was</i> that damned Squirrel thing anyway? Then there's Class::Trait, but it has a funky syntax and the maintainer's deprecated it in favor of Moose::Role and you really don't care that it handles overloading, instance application or has a workaround for the SUPER:: bug. You think a meta-object protocol sounds nifty, but you don't understand it. Maybe you're not sure you want the syntactic sugar for object declaration. Maybe you've convinced your colleagues that roles are a good idea but they're leery of dragging in Moose (your author has had this happen more than once and heard of others making the same complaint). Sometimes you just want good old-fashioned roles which let you separate class responsibility from code reuse.</p>
<p>Whatever your reasons, this is the module you're looking for. It only provides roles and its major design goals are safety and simplicity. It also aims to be a <i>subset</i> of Moose::Role behavior so that when/if you're ready to upgrade, there will be minimal pain.</p> <h2>DECLARING A ROLE</h2>
<p>To declare the current package as a role, simply add the following line to the package:</p>

<pre>    use Role::Basic;
</pre>
<p>You can then use &quot;with&quot; to consume other roles and &quot;requires&quot; to list the methods this role requires. Note that the <i>only</i> methods the role will provide are methods declared directly in the role or consumed from other roles. Thus:</p>

<pre>    package My::Role;
    use Role::Basic;
    use List::Util 'sum'; # this will not be provided by the role
    with 'Some::Other::Role'; # any methods from this role will be provided
    sub some_method {...} # this will be provided by the role
</pre> <h3>Allowed methods in roles</h3>
<p><b>Warning</b>: this functionality is experimental and is subject to change with no warning.</p>
<p>As mentioned, methods imported into a role are not provided by that role. However, this can make it very hard when you want to provide simple getters/setters. To get around this limitation, a role (and only roles, not classes) may specify one class which they 'allow' to provide additional methods:</p>

<pre>    package My::Role;
    use Role::Basic allow =&gt; 'Class::BuildMethods';
    use Class::BuildMethods qw/foo bar/;
    # your role will now provide foo and bar methods
    # rest of role definition here
</pre>
<p>Please note that if you do this, the code which provides these 'extra' methods should not provide them in a way which is incompatible with your objects. For example, many getter/setters generation classes assume you're using a blessed hashref. Most objects are, but the role should not make such an assumption about the class which consumes it. In the above example, we use Class::BuildMethods. It's agnostic about your object implementation, but it's slow.</p>
<p>See &lt;http://blogs.perl.org/users/ovid/2011/01/happy-new-yearroles.html&gt; and search for 'glue' to understand why this is important.</p> <h2>CONSUMING ROLES</h2>
<p>To declare the current package as a class that will use roles, simply add the following line to the package:</p>

<pre>    use Role::Basic 'with';
</pre>
<p>Just as with Moose, you can have &quot;-alias&quot;, &quot;-excludes&quot;, and &quot;-version&quot;.</p>
<p>Unlike Moose, we also provide a &quot;-rename&quot; target. It combines &quot;-alias&quot; and &quot;-excludes&quot;. This code:</p>

<pre>    package My::Class;
    use Role::Basic 'with';
    with 'My::Role' =&gt; {
        -rename =&gt; { foo =&gt; 'baz', bar =&gt; 'gorch' },
    };
</pre>
<p>Is identical to this code:</p>

<pre>    package My::Class;
    use Role::Basic 'with';
    with 'My::Role' =&gt; {
        -alias    =&gt; { foo =&gt; 'baz', bar =&gt; 'gorch' },
        -excludes =&gt; [qw/foo bar/],
    };
</pre> <h2>EXPORT</h2>
<p>Both roles and classes will receive the following methods:</p>
<ul> <li>&quot;with&quot; <p>&quot;with&quot; accepts a list and may only be called <b>once</b> per role or class. This is because calling it multiple times removes composition safety. Just as with Moose::Role, any class may also have &quot;-alias&quot; or &quot;-excludes&quot;.</p>  <pre>    package My::Class;
    use Role::Basic 'with';
    with 'Does::Serialize::AsYAML' =&gt; { -alias =&gt; { serialize =&gt; 'as_yaml' } };
    </pre> <p>And later:</p>  <pre>    print $object-&gt;as_yaml;
    </pre> </li> <li>&quot;DOES&quot; <p>Returns true if the class or role consumes a role of the given name:</p>  <pre> if ( $class-&gt;DOES('Does::Serialize::AsYAML') ) {
    ...
 }
    </pre> <p>Every role &quot;DOES&quot; itself.</p> </li>
</ul>
<p>Further, if you're a role, you can also specify methods you require:</p>
<dl> 
<dt>•</dt> 
<dd>&quot;requires&quot;  <pre>    package Some::Role;
    use Role::Basic;
    # roles can consume other roles
    with 'Another::Role';
    requires qw(
        first_method
        second_method
        another_method
    );
    </pre> <p>In the example above, if &quot;Another::Role&quot; has methods it requires, they will be added to the requirements of &quot;Some::Role&quot;.</p> </dd>
</dl> <h2>DESIGN GOALS AND LIMITATIONS</h2>
<p>There are two overriding design goals for &quot;Role::Basic&quot;: <b>simplicity</b> and <b>safety</b>. We make it a bit harder to shoot yourself in the foot and we aim to keep the code as simple as possible. Feature requests are welcomed, but will not be acted upon if they violate either of these two design goals.</p>
<p>Thus, if you need something which &quot;Role::Basic&quot; does not support, you're strongly encouraged to consider Moose or Mouse.</p>
<p>The following list details the outcomes of this module's goals.</p>
<ul> <li>Basic role support <p>This includes composing into your class, composing roles from other roles, roles declaring requirements and conflict resolution.</p> </li> <li>Moose-like syntax <p>To ease migration difficulties, we use a Moose-like syntax. If you wish to upgrade to Moose later, or you find that others on your project are already familiar with Moose, this should make &quot;Role::Basic&quot; easier to learn.</p> </li> <li>No handling of SUPER:: bug <p>A well-known bug in OO Perl is that a SUPER:: method is invoked against the class its declared in, not against the class of the invocant. Handling this properly generally involves eval'ing a method directly into the correct package:</p>  <pre>    eval &lt;&lt;&quot;END_METHOD&quot;;
    package $some_package;
    sub some_method { ... }
    END_METHOD
    </pre> <p>Or using a different method resolution order (MRO) such as with Class::C3 or friends. We alert you to this limitation but make no attempt to address it. We consider this a feature because roles should not know or care how they are composed and probably should not know if a superclass exists. This helps to keep this module simple, a primary design goal.</p> </li> <li>Composition Safety <p>In addition to the normal conflict resolution, only one &quot;with&quot; statement is allowed:</p>  <pre>    package Foo;
    use Role::Basic;
    with 'Some::Role';
    with 'Another::Role'; # boom!
    </pre> <p>This is because when you have more than one &quot;with&quot; statement, the latter will ignore conflicts with the first. We could work around this, but this would be significantly different from the behavior of Moose.</p> </li> <li>Override Safety <p>By default, we aim to behave like Moose::Role. This means that if a class consuming a role has a method with the same name the role provides, the class <i>silently</i> wins. This has been a somewhat contentious issue in the &quot;Moose&quot; community and the &quot;silent&quot; behaviour has won. However, there are those who prefer that they don't have their methods silently ignored. We provide two optional environment variables to handle this:</p>  <pre>    $ENV{PERL_ROLE_OVERRIDE_WARN}
    $ENV{PERL_ROLE_OVERRIDE_DIE}
    </pre> <p>If you prefer, you can set one of those to true and a class overridding a role's method will &quot;warn&quot; or &quot;die&quot;, as appropriate. As you might expect, you can handle this with normal role behaviour or exclusion or aliasing.</p>  <pre>    package My::Class;
    use Role::Basic 'with';
    with 'My::Role' =&gt; { -excludes =&gt; 'conflicting_method' };
    </pre> <p>From your author's email exchanges with the authors of the original traits paper (referenced here with permission), the &quot;class silently wins&quot; behaviour was not intended. About this, Dr. Andrew P. Black wrote the following:</p>  <pre>    Yes, it is really important that a programmer can see clearly when a trait
    method is being overridden -- just as it is important that it is clear
    when an inherited method is being overridden.
    In Smalltalk, where a program is viewed as a graph of objects, the obvious
    solution to this problem is to provide an adequate tool to show the
    programmer interesting properties of the program.  The original traits
    browser did this for Smalltalk; the reason that we implemented it is that
    traits were really NOT a good idea (that is,they were not very usable or
    maintainable) without it.  Since then, the same sort of &quot;virtual
    protocols&quot; have been built into the browser for other properties, like
    &quot;overridden methods&quot;.
    </pre> <p>Note that those are provided as environment variables and not as syntax in the code itself to help keep the code closer to the Moose syntax.</p> </li> <li>No instance application <p>&quot;Role::Basic&quot; does not support applying roles to object instances. This may change in the future.</p> </li> <li>No method modifiers <p>These have been especially problematic. Consider a &quot;before&quot; modifier which multiplies a value by 2 and another before modifier which divides a value by 3. The order in which those modifiers are applied becomes extremely important. and role-consumption is no longer entirely declarative, but becomes partially procedural. This causes enough problems that on Sep 14, 2010 on the Moose mailing list, Stevan Little wrote:</p>  <pre>    I totally agree [with the described application order problems], and if I
    had to do it over again, I would not have allowed method modifiers in
    roles. They ruin the unordered-ness of roles and bring about edge cases
    like this that are not so easily solved.
    </pre> <p>Thus, &quot;Role::Basic&quot; does not and <i>will not</i> support method modifiers. If you need them, consider Moose.</p> </li>
</ul> <h2>AUTHOR</h2>
<p>Curtis 'Ovid' Poe, &quot;&lt;ovid at cpan.org&gt;&quot;</p> <h2>BUGS</h2>
<p>Please report any bugs or feature requests to &quot;bug-role-basic at rt.cpan.org&quot;, or through the web interface at &lt;http://rt.cpan.org/NoAuth/ReportBug.html?Queue=Role-Basic&gt;. I will be notified, and then you'll automatically be notified of progress on your bug as I make changes.</p> <h2>SUPPORT</h2>
<p>You can find documentation for this module with the perldoc command.</p>

<pre>    perldoc Role::Basic
</pre>
<p>You can also look for information at:</p>
<ul> <li>RT: CPAN's request tracker <p>&lt;http://rt.cpan.org/NoAuth/Bugs.html?Dist=Role-Basic&gt;</p> </li> <li>AnnoCPAN: Annotated CPAN documentation <p>&lt;http://annocpan.org/dist/Role-Basic&gt;</p> </li> <li>CPAN Ratings <p>&lt;http://cpanratings.perl.org/d/Role-Basic&gt;</p> </li> <li>Search CPAN <p>&lt;http://search.cpan.org/dist/Role-Basic/&gt;</p> </li>
</ul> <h2>SEE ALSO</h2>
<ul> <li>Role::Tiny</li> <li>Moose::Role</li> <li>Mouse::Role</li>
</ul> <h2>LICENSE AND COPYRIGHT</h2>
<p>Copyright 2010 Curtis 'Ovid' Poe.</p>
<p>This program is free software; you can redistribute it and/or modify it under the terms of either: the GNU General Public License as published by the Free Software Foundation; or the Artistic License.</p>
<p>See http://dev.perl.org/licenses/ for more information.</p>
