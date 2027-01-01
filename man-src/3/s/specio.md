---
title: "Specio(3)"
name: "specio"
section: "3"
letter: "s"
url: "/docs/linux/man/3-specio/"
description: "Specio – Type constraints and coercions for Perl"
---

<p>Specio – Type constraints and coercions for Perl</p> <h2>VERSION</h2>
<p>version 0.53</p> <h2>SYNOPSIS</h2>
<pre><code>    package MyApp::Type::Library;
    use Specio::Declare;
    use Specio::Library::Builtins;
    declare(
        'PositiveInt',
        parent =&gt; t('Int'),
        inline =&gt; sub {
            $_[0]-&gt;parent-&gt;inline_check( $_[1] )
                . ' &amp;&amp; ( '
                . $_[1]
                . ' &gt; 0 )';
        },
    );
    # or ...
    declare(
        'PositiveInt',
        parent =&gt; t('Int'),
        where  =&gt; sub { $_[0] &gt; 0 },
    );
    declare(
        'ArrayRefOfPositiveInt',
        parent =&gt; t(
            'ArrayRef',
            of =&gt; t('PositiveInt'),
        ),
    );
    coerce(
        'ArrayRefOfPositiveInt',
        from  =&gt; t('PositiveInt'),
        using =&gt; sub { [ $_[0] ] },
    );
    any_can_type(
        'Duck',
        methods =&gt; [ 'duck_walk', 'quack' ],
    );
    object_isa_type('MyApp::Person');</code></pre><h2>DESCRIPTION</h2>
<p>The &quot;Specio&quot; distribution provides classes for representing type constraints and coercion, along with syntax sugar for declaring them.</p>
<p>Note that this is not a proper type system for Perl. Nothing in this distribution will magically make the Perl interpreter start checking a value's type on assignment to a variable. In fact, there's no built-in way to apply a type to a variable at all.</p>
<p>Instead, you can explicitly check a value against a type, and optionally coerce values to that type.</p> <h2>WHAT IS A TYPE?</h2>
<p>At it's core, a type is simply a constraint. A constraint is code that checks a value and returns true or false. Most constraints are represented by Specio::Constraint::Simple objects. However, there are other type constraint classes for specialized kinds of constraints.</p>
<p>Types can be named or anonymous, and each type can have a parent type. A type's constraint is optional because sometimes you may want to create a named subtype of some existing type without adding additional constraints.</p>
<p>Constraints can be expressed either in terms of a simple subroutine reference or in terms of an inline generator subroutine reference. The former is easier to write but the latter is preferred because it allow for better optimization.</p>
<p>A type can also have an optional message generator subroutine reference. You can use this to provide a more intelligent error message when a value does not pass the constraint, though the default message should suffice for most cases.</p>
<p>Finally, you can associate a set of coercions with a type. A coercion is a subroutine reference (or inline generator, like constraints), that takes a value of one type and turns it into a value that matches the type the coercion belongs to.</p> <h2>BUILTIN TYPES</h2>
<p>This distribution ships with a set of builtin types representing the types provided by the Perl interpreter itself. They are arranged in a hierarchy as follows:</p>

<pre>  Item
      Bool
      Maybe (of `a)
      Undef
      Defined
          Value
              Str
                  Num
                      Int
                  ClassName
          Ref
              ScalarRef (of `a)
              ArrayRef (of `a)
              HashRef (of `a)
              CodeRef
              RegexpRef
              GlobRef
              FileHandle
              Object
</pre>
<p>The &quot;Item&quot; type accepts anything and everything.</p>
<p>The &quot;Bool&quot; type only accepts &quot;undef&quot;, 0, or 1.</p>
<p>The &quot;Undef&quot; type only accepts &quot;undef&quot;.</p>
<p>The &quot;Defined&quot; type accepts anything <i>except</i> &quot;undef&quot;.</p>
<p>The &quot;Num&quot; and &quot;Int&quot; types are stricter about numbers than Perl is. Specifically, they do not allow any sort of space in the number, nor do they accept &quot;Nan&quot;, &quot;Inf&quot;, or &quot;Infinity&quot;.</p>
<p>The &quot;ClassName&quot; type constraint checks that the name is valid <i>and</i> that the class is loaded.</p>
<p>The &quot;FileHandle&quot; type accepts either a glob, a scalar filehandle, or anything that isa IO::Handle.</p>
<p>All types accept overloaded objects that support the required operation. See below for details.</p> <h3>Overloading</h3>
<p>Perl's overloading is horribly broken and doesn't make much sense at all.</p>
<p>However, unlike Moose, all type constraints allow overloaded objects where they make sense.</p>
<p>For types where overloading makes sense, we explicitly check that the object provides the type overloading we expect. We <i>do not</i> simply try to use the object as the type in question and hope it works. This means that these checks effectively ignore the &quot;fallback&quot; setting for the overloaded object. In other words, an object that overloads stringification will not pass the &quot;Bool&quot; type check unless it <i>also</i> overloads boolification.</p>
<p>Most types do not check that the overloaded method actually returns something that matches the constraint. This may change in the future.</p>
<p>The &quot;Bool&quot; type accepts an object that implements &quot;bool&quot; overloading.</p>
<p>The &quot;Str&quot; type accepts an object that implements string (&quot;q{&quot;&quot;}&quot;) overloading.</p>
<p>The &quot;Num&quot; type accepts an object that implements numeric (&quot;'0+'}&quot;) overloading. The &quot;Int&quot; type does as well, but it will check that the overloading returns an actual integer.</p>
<p>The &quot;ClassName&quot; type will accept an object with string overloading that returns a class name.</p>
<p>To make this all more confusing, the &quot;Value&quot; type will <i>never</i> accept an object, even though some of its subtypes will.</p>
<p>The various reference types all accept objects which provide the appropriate overloading. The &quot;FileHandle&quot; type accepts an object which overloads globification as long as the returned glob is an open filehandle.</p> <h2>PARAMETERIZABLE TYPES</h2>
<p>Any type followed by a type parameter &quot;of `a&quot; in the hierarchy above can be parameterized. The parameter is itself a type, so you can say you want an &quot;ArrayRef of Int&quot;, or even an &quot;ArrayRef of HashRef of ScalarRef of ClassName&quot;.</p>
<p>When they are parameterized, the &quot;ScalarRef&quot; and &quot;ArrayRef&quot; types check that the value(s) they refer to match the type parameter. For the &quot;HashRef&quot; type, the parameter applies to the values (keys are never checked).</p> <h3>Maybe</h3>
<p>The &quot;Maybe&quot; type is a special parameterized type. It allows for either &quot;undef&quot; or a value. All by itself, it is meaningless, since it is equivalent to &quot;Maybe of Item&quot;, which is equivalent to Item. When parameterized, it accepts either an &quot;undef&quot; or the type of its parameter.</p>
<p>This is useful for optional attributes or parameters. However, you're probably better off making your code simply not pass the parameter at all This usually makes for a simpler API.</p> <h2>REGISTRIES AND IMPORTING</h2>
<p>Types are local to each package where they are used. When you &quot;import&quot; types from some other library, you are actually making a copy of that type.</p>
<p>This means that a type named &quot;Foo&quot; in one package may not be the same as &quot;Foo&quot; in another package. This has potential for confusion, but it also avoids the magic action at a distance pollution that comes with a global type naming system.</p>
<p>The registry is managed internally by the Specio distribution's modules, and is not exposed to your code. To access a type, you always call t('TypeName').</p>
<p>This returns the named type or dies if no such type exists.</p>
<p>Because types are always copied on import, it's safe to create coercions on any type. Your coercion from &quot;Str&quot; to &quot;Int&quot; will not be seen by any other package, unless that package explicitly imports your &quot;Int&quot; type.</p>
<p>When you import types, you import every type defined in the package you import from. However, you <i>can</i> overwrite an imported type with your own type definition. You <i>cannot</i> define the same type twice internally.</p> <h2>CREATING A TYPE LIBRARY</h2>
<p>By default, all types created inside a package are invisible to other packages. If you want to create a type library, you need to inherit from Specio::Exporter package:</p>

<pre>  package MyApp::Type::Library;
  use parent 'Specio::Exporter';
  use Specio::Declare;
  use Specio::Library::Builtins;
  declare(
      'Foo',
      parent =&gt; t('Str'),
      where  =&gt; sub { $_[0] =~ /foo/i },
  );
</pre>
<p>Now the MyApp::Type::Library package will export a single type named &quot;Foo&quot;. It <i>does not</i> re-export the types provided by Specio::Library::Builtins.</p>
<p>If you want to make your library re-export some other libraries types, you can ask for this explicitly:</p>

<pre>  package MyApp::Type::Library;
  use parent 'Specio::Exporter';
  use Specio::Declare;
  use Specio::Library::Builtins -reexport;
  declare( 'Foo, ... );
</pre>
<p>Now MyApp::Types::Library exports any types it defines, as well as all the types defined in Specio::Library::Builtins.</p> <h2>DECLARING TYPES</h2>
<p>Use the Specio::Declare module to declare types. It exports a set of helpers for declaring types. See that module's documentation for more details on these helpers.</p> <h2>USING SPECIO WITH Moose</h2>
<p>This should just work. Use a Specio type anywhere you'd specify a type.</p> <h2>USING SPECIO WITH Moo</h2>
<p>Using Specio with Moo is easy. You can pass Specio constraint objects as &quot;isa&quot; parameters for attributes. For coercions, simply call &quot;$type-&gt;coercion_sub&quot;.</p>

<pre>    package Foo;
    use Specio::Declare;
    use Specio::Library::Builtins;
    use Moo;
    my $str_type = t('Str');
    has string =&gt; (
       is  =&gt; 'ro',
       isa =&gt; $str_type,
    );
    my $ucstr = declare(
        'UCStr',
        parent =&gt; t('Str'),
        where  =&gt; sub { $_[0] =~ /^[A-Z]+$/ },
    );
    coerce(
        $ucstr,
        from  =&gt; t('Str'),
        using =&gt; sub { return uc $_[0] },
    );
    has ucstr =&gt; (
        is     =&gt; 'ro',
        isa    =&gt; $ucstr,
        coerce =&gt; $ucstr-&gt;coercion_sub,
    );
</pre>
<p>The subs returned by Specio use Sub::Quote internally and are suitable for inlining.</p> <h2>USING SPECIO WITH OTHER THINGS</h2>
<p>See Specio::Constraint::Simple for the API that all constraint objects share.</p> <h2>Moose, MooseX::Types, and Specio</h2>
<p>This module aims to supplant both Moose's built-in type system (see Moose::Util::TypeConstraints aka MUTC) and MooseX::Types, which attempts to patch some of the holes in the Moose built-in type design.</p>
<p>Here are some of the salient differences:</p>
<ul> <li>Types names are strings, but they're not global <p>Unlike Moose and MooseX::Types, type names are always local to the current package. There is no possibility of name collision between different modules, so you can safely use short type names.</p> <p>Unlike MooseX::Types, types are strings, so there is no possibility of colliding with existing class or subroutine names.</p> </li> <li>No type auto-creation <p>Types are always retrieved using the t() subroutine. If you pass an unknown name to this subroutine it dies. This is different from Moose and MooseX::Types, which assume that unknown names are class names.</p> </li> <li>Anon types are explicit <p>With Moose and MooseX::Types, you use the same subroutine, subtype(), to declare both named and anonymous types. With Specio, you use declare() for named types and anon() for anonymous types.</p> </li> <li>Class and object types are separate <p>Moose and MooseX::Types have &quot;class_type&quot; and &quot;duck_type&quot;. The former type requires an object, while the latter accepts a class name or object.</p> <p>With Specio, the distinction between accepting an object versus object or class is explicit. There are six declaration helpers, &quot;object_can_type&quot;, &quot;object_does_type&quot;, &quot;object_isa_type&quot;, &quot;any_can_type&quot;, &quot;any_does_type&quot;, and &quot;any_isa_type&quot;.</p> </li> <li>Overloading support is baked in <p>Perl's overloading is quite broken but ignoring it makes Moose's type system frustrating to use in many cases.</p> </li> <li>Types can either have a constraint or inline generator, not both <p>Moose and MooseX::Types types can be defined with a subroutine reference as the constraint, an inline generator subroutine, or both. This is purely for backwards compatibility, and it makes the internals more complicated than they need to be.</p> <p>With Specio, a constraint can have <i>either</i> a subroutine reference or an inline generator, not both.</p> </li> <li>Coercions can be inlined <p>I simply never got around to implementing this in Moose.</p> </li> <li>No crazy coercion features <p>Moose has some bizarre (and mostly) undocumented features relating to coercions and parameterizable types. This is a misfeature.</p> </li>
</ul> <h2>OPTIONAL PREREQS</h2>
<p>There are several optional prereqs that if installed will make this distribution better in some way.</p>
<ul> <li>Ref::Util <p>Installing this will speed up a number of type checks for built-in types.</p> </li> <li>XString <p>If this is installed it will be loaded instead of the B module if you have Perl 5.10 or greater. This module is much more memory efficient than loading all of B.</p> </li> <li>Sub::Util or Sub::Name <p>If one of these is installed then stack traces that end up in Specio code will have much better subroutine names for any frames.</p> </li>
</ul> <h2>FORCING PURE PERL MODE</h2>
<p>For some use cases (notably fatpacking a program), you may want to force Specio to use pure Perl code instead of XS code. This can be done by setting the environment variable &quot;SPECIO_IMPLEMENTATION&quot; to &quot;PP&quot;.</p> <h2>WHY THE NAME?</h2>
<p>This distro was originally called &quot;Type&quot;, but that's an awfully generic top level namespace. Specio is Latin for for &quot;look at&quot; and &quot;spec&quot; is the root for the word &quot;species&quot;. It's short, relatively easy to type, and not used by any other distro.</p> <h2>SUPPORT</h2>
<p>Bugs may be submitted at &lt;https://github.com/houseabsolute/Specio/issues&gt;.</p> <h2>SOURCE</h2>
<p>The source code repository for Specio can be found at &lt;https://github.com/houseabsolute/Specio&gt;.</p> <h2>DONATIONS</h2>
<p>If you'd like to thank me for the work I've done on this module, please consider making a &quot;donation&quot; to me via PayPal. I spend a lot of free time creating free software, and would appreciate any support you'd care to offer.</p>
<p>Please note that <b>I am not suggesting that you must do this</b> in order for me to continue working on this particular software. I will continue to do so, inasmuch as I have in the past, for as long as it interests me.</p>
<p>Similarly, a donation made in this way will probably not make me work on this software much more, unless I get so many donations that I can consider working on free software full time (let's all have a chuckle at that together).</p>
<p>To donate, log into PayPal and send money to autarch@urth.org, or use the button at &lt;https://houseabsolute.com/foss-donations/&gt;.</p> <h2>AUTHOR</h2>
<p>Dave Rolsky &lt;autarch@urth.org&gt;</p> <h2>CONTRIBUTORS</h2>
<ul> <li>Andrew Rodland &lt;andrewr@vimeo.com&gt;</li> <li>Chris White &lt;chrisw@leehayes.com&gt;</li> <li>cpansprout &lt;cpansprout@gmail.com&gt;</li> <li>Graham Knop &lt;haarg@haarg.org&gt;</li> <li>Karen Etheridge &lt;ether@cpan.org&gt;</li> <li>Vitaly Lipatov &lt;lav@altlinux.ru&gt;</li>
</ul> <h2>COPYRIGHT AND LICENSE</h2>
<p>This software is Copyright (c) 2012 - 2025 by Dave Rolsky.</p>
<p>This is free software, licensed under:</p>

<pre>  The Artistic License 2.0 (GPL Compatible)
</pre>
<p>The full text of the license can be found in the <i>LICENSE</i> file included with this distribution.</p>
