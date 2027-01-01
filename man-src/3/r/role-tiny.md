---
title: "Role::Tiny(3)"
name: "role-tiny"
section: "3"
letter: "r"
url: "/docs/linux/man/3-role-tiny/"
description: "Role::Tiny – Roles: a nouvelle cuisine portion size slice of Moose"
---

<p>Role::Tiny – Roles: a nouvelle cuisine portion size slice of Moose</p> <h2>SYNOPSIS</h2>
<pre><code> package Some::Role;
 use Role::Tiny;
 sub foo { ... }
 sub bar { ... }
 around baz =&gt; sub { ... };
 1;</code></pre><p>elsewhere</p><pre><code> package Some::Class;
 use Role::Tiny::With;
 # bar gets imported, but not foo
 with 'Some::Role';
 sub foo { ... }
 # baz is wrapped in the around modifier by Class::Method::Modifiers
 sub baz { ... }
 1;</code></pre><p>If you wanted attributes as well, look at Moo::Role.</p><h2>DESCRIPTION</h2>
<p>&quot;Role::Tiny&quot; is a minimalist role composition tool.</p> <h2>ROLE COMPOSITION</h2>
<p>Role composition can be thought of as much more clever and meaningful multiple inheritance. The basics of this implementation of roles is:</p>
<ul> <li>If a method is already defined on a class, that method will not be composed in from the role. A method inherited by a class gets overridden by the role's method of the same name, though.</li> <li>If a method that the role &quot;requires&quot; to be implemented is not implemented, role application will fail loudly.</li>
</ul>
<p>Unlike Class::C3, where the <b>last</b> class inherited from &quot;wins,&quot; role composition is the other way around, where the class wins. If multiple roles are applied in a single call (single with statement), then if any of their provided methods clash, an exception is raised unless the class provides a method since this conflict indicates a potential problem.</p> <h3>ROLE METHODS</h3>
<p>All subs created after importing Role::Tiny will be considered methods to be composed. For example:</p>

<pre>    package MyRole;
    use List::Util qw(min);
    sub mysub { }
    use Role::Tiny;
    use List::Util qw(max);
    sub mymethod { }
</pre>
<p>In this role, &quot;max&quot; and &quot;mymethod&quot; will be included when composing MyRole, and &quot;min&quot; and &quot;mysub&quot; will not. For additional control, namespace::clean can be used to exclude undesired subs from roles.</p> <h2>IMPORTED SUBROUTINES</h2> <h3>requires</h3>
<pre> requires qw(foo bar);
</pre>
<p>Declares a list of methods that must be defined to compose role.</p> <h3>with</h3>
<pre> with 'Some::Role1';
 with 'Some::Role1', 'Some::Role2';
</pre>
<p>Composes another role into the current role (or class via Role::Tiny::With).</p>
<p>If you have conflicts and want to resolve them in favour of Some::Role1 you can instead write:</p>

<pre> with 'Some::Role1';
 with 'Some::Role2';
</pre>
<p>If you have conflicts and want to resolve different conflicts in favour of different roles, please refactor your codebase.</p> <h3>before</h3>
<pre> before foo =&gt; sub { ... };
</pre>
<p>See &quot;before method(s) =&gt; sub { ... };&quot; in Class::Method::Modifiers for full documentation.</p>
<p>Note that since you are not required to use method modifiers, Class::Method::Modifiers is lazily loaded and we do not declare it as a dependency. If your Role::Tiny role uses modifiers you must depend on both Class::Method::Modifiers and Role::Tiny.</p> <h3>around</h3>
<pre> around foo =&gt; sub { ... };
</pre>
<p>See &quot;around method(s) =&gt; sub { ... };&quot; in Class::Method::Modifiers for full documentation.</p>
<p>Note that since you are not required to use method modifiers, Class::Method::Modifiers is lazily loaded and we do not declare it as a dependency. If your Role::Tiny role uses modifiers you must depend on both Class::Method::Modifiers and Role::Tiny.</p> <h3>after</h3>
<pre> after foo =&gt; sub { ... };
</pre>
<p>See &quot;after method(s) =&gt; sub { ... };&quot; in Class::Method::Modifiers for full documentation.</p>
<p>Note that since you are not required to use method modifiers, Class::Method::Modifiers is lazily loaded and we do not declare it as a dependency. If your Role::Tiny role uses modifiers you must depend on both Class::Method::Modifiers and Role::Tiny.</p> <h3>Strict and Warnings</h3>
<p>In addition to importing subroutines, using &quot;Role::Tiny&quot; applies strict and warnings to the caller.</p> <h2>SUBROUTINES</h2> <h3>does_role</h3>
<pre> if (Role::Tiny::does_role($foo, 'Some::Role')) {
   ...
 }
</pre>
<p>Returns true if class has been composed with role.</p>
<p>This subroutine is also installed as -&gt;does on any class a Role::Tiny is composed into unless that class already has an -&gt;does method, so</p>

<pre>  if ($foo-&gt;does('Some::Role')) {
    ...
  }
</pre>
<p>will work for classes but to test a role, one must use ::does_role directly.</p>
<p>Additionally, Role::Tiny will override the standard Perl &quot;DOES&quot; method for your class. However, if &quot;any&quot; class in your class' inheritance hierarchy provides &quot;DOES&quot;, then Role::Tiny will not override it.</p> <h2>METHODS</h2> <h3>make_role</h3>
<pre> Role::Tiny-&gt;make_role('Some::Role');
</pre>
<p>Makes a package into a role, but does not export any subs into it.</p> <h3>apply_roles_to_package</h3>
<pre> Role::Tiny-&gt;apply_roles_to_package(
   'Some::Package', 'Some::Role', 'Some::Other::Role'
 );
</pre>
<p>Composes role with package. See also Role::Tiny::With.</p> <h3>apply_roles_to_object</h3>
<pre> Role::Tiny-&gt;apply_roles_to_object($foo, qw(Some::Role1 Some::Role2));
</pre>
<p>Composes roles in order into object directly. Object is reblessed into the resulting class. Note that the object's methods get overridden by the role's ones with the same names.</p> <h3>create_class_with_roles</h3>
<pre> Role::Tiny-&gt;create_class_with_roles('Some::Base', qw(Some::Role1 Some::Role2));
</pre>
<p>Creates a new class based on base, with the roles composed into it in order. New class is returned.</p> <h3>is_role</h3>
<pre> Role::Tiny-&gt;is_role('Some::Role1')
</pre>
<p>Returns true if the given package is a role.</p> <h2>CAVEATS</h2>
<ul> <li>On perl 5.8.8 and earlier, applying a role to an object won't apply any overloads from the role to other copies of the object.</li> <li>On perl 5.16 and earlier, applying a role to a class won't apply any overloads from the role to any existing instances of the class.</li>
</ul> <h2>SEE ALSO</h2>
<p>Role::Tiny is the attribute-less subset of Moo::Role; Moo::Role is a meta-protocol-less subset of the king of role systems, Moose::Role.</p>
<p>Ovid's Role::Basic provides roles with a similar scope, but without method modifiers, and having some extra usage restrictions.</p> <h2>AUTHOR</h2>
<p>mst - Matt S. Trout (cpan:MSTROUT) &lt;mst@shadowcat.co.uk&gt;</p> <h2>CONTRIBUTORS</h2>
<p>dg - David Leadbeater (cpan:DGL) &lt;dgl@dgl.cx&gt;</p>
<p>frew - Arthur Axel &quot;fREW&quot; Schmidt (cpan:FREW) &lt;frioux@gmail.com&gt;</p>
<p>hobbs - Andrew Rodland (cpan:ARODLAND) &lt;arodland@cpan.org&gt;</p>
<p>jnap - John Napiorkowski (cpan:JJNAPIORK) &lt;jjn1056@yahoo.com&gt;</p>
<p>ribasushi - Peter Rabbitson (cpan:RIBASUSHI) &lt;ribasushi@cpan.org&gt;</p>
<p>chip - Chip Salzenberg (cpan:CHIPS) &lt;chip@pobox.com&gt;</p>
<p>ajgb - Alex J. G. Burzyński (cpan:AJGB) &lt;ajgb@cpan.org&gt;</p>
<p>doy - Jesse Luehrs (cpan:DOY) &lt;doy at tozt dot net&gt;</p>
<p>perigrin - Chris Prather (cpan:PERIGRIN) &lt;chris@prather.org&gt;</p>
<p>Mithaldu - Christian Walde (cpan:MITHALDU) &lt;walde.christian@googlemail.com&gt;</p>
<p>ilmari - Dagfinn Ilmari Mannsåker (cpan:ILMARI) &lt;ilmari@ilmari.org&gt;</p>
<p>tobyink - Toby Inkster (cpan:TOBYINK) &lt;tobyink@cpan.org&gt;</p>
<p>haarg - Graham Knop (cpan:HAARG) &lt;haarg@haarg.org&gt;</p> <h2>COPYRIGHT</h2>
<p>Copyright (c) 2010-2012 the Role::Tiny &quot;AUTHOR&quot; and &quot;CONTRIBUTORS&quot; as listed above.</p> <h2>LICENSE</h2>
<p>This library is free software and may be distributed under the same terms as perl itself.</p>
