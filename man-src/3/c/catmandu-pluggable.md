---
title: "Catmandu::Pluggable(3)"
name: "catmandu-pluggable"
section: "3"
letter: "c"
url: "/docs/linux/man/3-catmandu-pluggable/"
description: "Catmandu::Pluggable – A role for classes that need plugin capabilities"
---

<p>Catmandu::Pluggable – A role for classes that need plugin capabilities</p> <h2>SYNOPSIS</h2>
<pre><code>    package My::Foo::Bar;
    use Role::Tiny;
    before foo =&gt; sub {
        print "Before foo!\n";
    };
    after foo =&gt; sub {
        print "After foo!\n";
    };
    sub extra {
        print "I can do extra too\n";
    }
    package My::Foo;
    use Moo;
    with 'Catmandu::Pluggable';
    sub plugin_namespace {
        'My::Foo';
    }
    sub foo {
        print "Foo!\n";
    }
    package main;
    my $x = My::Foo-&gt;with_plugins('Bar')-&gt;new;
    # prints:
    #  Before foo!
    #  Foo!
    #  After foo!
    $x-&gt;foo;
    # prints:
    #  I can do extra too
    $x-&gt;extra;</code></pre><h2>METHODS</h2> <h3>plugin_namespace</h3>
<p>Returns the namespace where all plugins for your class can be found.</p> <h3>with_plugins(NAME)</h3> <h3>with_plugins(NAME,NAME,...)</h3>
<p>This class method returns a subclass of your class with all provided plugins NAME-s implemented.</p> <h2>SEE ALSO</h2>
<p>Catmandu::Bag, Catmandu::Plugin::Datestamps, Catmandu::Plugin::Versioning</p>
