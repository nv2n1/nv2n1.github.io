---
title: "KiokuDB::TypeMap::Composite(3)"
name: "kiokudb-typemap-composite"
section: "3"
letter: "k"
url: "/docs/linux/man/3-kiokudb-typemap-composite/"
description: "KiokuDB::TypeMap::Composite – A role for KiokuDB::TypeMaps created out of many smaller typemaps"
---

<p>KiokuDB::TypeMap::Composite – A role for KiokuDB::TypeMaps created out of many smaller typemaps</p> <h2>VERSION</h2>
<p>version 0.57</p> <h2>SYNOPSIS</h2>
<pre><code>    package MyTypeMap;
    use Moose;
    extends qw(KiokuDB::TypeMap);
    with qw(KiokuDB::TypeMap::Composite);
    # declare typemaps to inherit from using the KiokuDB::TypeMap trait
    # the 'includes' attribute will be built by collecting these attrs:
    has foo_typemap =&gt; (
        traits =&gt; [qw(KiokuDB::TypeMap)], # register for inclusion
        does   =&gt; "KiokUDB::Role::TypeMap",
        is     =&gt; "ro",
        lazy_build =&gt; 1,
    );
    # this role also provides convenience methods for creating typemap objects
    # easily:
    sub _build_foo_typemap {
        my $self = shift;
        $self-&gt;_create_typemap(
            isa_entries =&gt; {
                $class =&gt; {
                    type      =&gt; 'KiokuDB::TypeMap::Entry::Callback',
                    intrinsic =&gt; 1,
                    collapse  =&gt; "collapse",
                    expand    =&gt; "new",
                },
            },
        );
    }
    sub _build_bar_typemap {
        my $self = shift;
        # create a typemap with one naive isa entry
        $self-&gt;_naive_isa_typemap("Class::Foo", @entry_args);
    }
    # you also get some construction time customization:
    MyTypeMap-&gt;new(
        exclude =&gt; [qw(Class::Blort foo)],
        override =&gt; {
            "Class::Blah", =&gt; $alternate_entry,
        },
    );</code></pre><h2>DESCRIPTION</h2>
<p>This role provides a declarative, customizable way to set values for KiokuDB::TypeMap's &quot;includes&quot; attribute.</p>
<p>Any class consuming this role can declare attributes with the trait &quot;KiokuDB::TypeMap&quot;.</p>
<p>The result is a typemap instance that inherits from the specified typemap in a way that is composable for the author and flexible for the user.</p>
<p>KiokuDB::TypeMap::Default is created using this role.</p> <h2>ATTRIBUTES</h2>
<dl> 
<dt>exclude</dt> 
<dd>An array reference containing typemap attribute names (e.g. &quot;path_class&quot; in the default typemap) or class name to exclude. <p>Class exclusions are handled by &quot;_create_typemap&quot; and do not apply to already constructed typemaps.</p> </dd> 
<dt>override</dt> 
<dd>A hash reference of classes to KiokuDB::TypeMap::Entry objects. <p>Class overrides are handled by &quot;_create_typemap&quot; and do not apply to already constructed typemaps.</p> <p>Classes which don't have a definition will not be merged into the resulting typemap, simply create a typemap of your own and inherit if that's what you want.</p> </dd>
</dl> <h2>METHODS</h2>
<dl> 
<dt>_create_typemap %args</dt> 
<dd>Creates a new typemap. <p>The entry arguments are converted before passing to &quot;new&quot; in KiokuDB::TypeMap:</p>  <pre>    $self-&gt;_create_typemap(
        entries =&gt; {
            Foo =&gt; {
                type =&gt; &quot;KiokuDB::TypeMap::Entry::Naive&quot;,
                intrinsic =&gt; 1,
            },
        },
    );
    </pre> <p>The nested hashref will be used as arguments to &quot;new&quot; in KiokuDB::TypeMap::Entry::Naive in this example.</p> <p>&quot;exclude&quot; and &quot;override&quot; are taken into account by the hashref conversion code.</p> </dd> 
<dt>_naive_isa_typemap $class, %entry_args</dt> 
<dd>A convenience method to create a one entry typemap with a single inherited entry for $class of the type KiokuDB::TypeMap::Entry::Naive. <p>This is useful for when you have a base class that you'd like KiokuDB to persist automatically:</p>  <pre>    sub _build_my_class_typemap {
        shift-&gt;_naive_isa_typemap( &quot;My::Class::Base&quot; );
    }
    </pre> </dd>
</dl> <h2>AUTHOR</h2>
<p>Yuval Kogman &lt;nothingmuch@woobling.org&gt;</p> <h2>COPYRIGHT AND LICENSE</h2>
<p>This software is copyright (c) 2014 by Yuval Kogman, Infinity Interactive.</p>
<p>This is free software; you can redistribute it and/or modify it under the same terms as the Perl 5 programming language system itself.</p>
