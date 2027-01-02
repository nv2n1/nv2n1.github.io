---
title: "Class::C3::Adopt::NEXT(3)"
name: "class-c3-adopt-next"
section: "3"
letter: "c"
url: "/docs/linux/man/3-class-c3-adopt-next/"
description: "Class::C3::Adopt::NEXT – make NEXT suck less"
---

<p>Class::C3::Adopt::NEXT – make NEXT suck less</p> <h2>VERSION</h2>
<p>version 0.14</p> <h2>SYNOPSIS</h2>
<pre><code>    package MyApp::Plugin::FooBar;
    #use NEXT;
    use Class::C3::Adopt::NEXT;
    # or 'use Class::C3::Adopt::NEXT -no_warn;' to suppress warnings
    # Or use warnings::register
    # no warnings 'Class::C3::Adopt::NEXT';
    # Or suppress warnings in a set of modules from one place
    # no Class::C3::Adopt::NEXT qw/ Module1 Module2 Module3 /;
    # Or suppress using a regex
    # no Class::C3::Adopt::NEXT qr/^Module\d$/;
    sub a_method {
        my ($self) = @_;
        # Do some stuff
        # Re-dispatch method
        # Note that this will generate a warning the _first_ time the package
        # uses NEXT unless you un comment the 'no warnings' line above.
        $self-&gt;NEXT::method();
    }</code></pre><h2>DESCRIPTION</h2>
<p>NEXT was a good solution a few years ago, but isn't any more. It's slow, and the order in which it re-dispatches methods appears random at times. It also encourages bad programming practices, as you end up with code to re-dispatch methods when all you really wanted to do was run some code before or after a method fired.</p>
<p>However, if you have a large application, then weaning yourself off &quot;NEXT&quot; isn't easy.</p>
<p>This module is intended as a drop-in replacement for NEXT, supporting the same interface, but using Class::C3 to do the hard work. You can then write new code without &quot;NEXT&quot;, and migrate individual source files to use &quot;Class::C3&quot; or method modifiers as appropriate, at whatever pace you're comfortable with.</p> <h2>WARNINGS</h2>
<p>This module will warn once for each package using NEXT. It uses warnings::register, and so can be disabled like by adding &quot;no warnings 'Class::C3::Adopt::NEXT';&quot; to each package which generates a warning, or adding &quot;use Class::C3::Adopt::NEXT -no_warn;&quot;, or disable multiple modules at once by saying:</p>

<pre>    no Class::C3::Adopt::NEXT qw/ Module1 Module2 Module3 /;
</pre>
<p>somewhere before the warnings are first triggered. You can also setup entire name spaces of modules which will not warn using a regex, e.g.</p>

<pre>    no Class::C3::Adopt::NEXT qr/^Module\d$/;
</pre> <h2>MIGRATING</h2> <h3>Current code using NEXT</h3>
<p>You add &quot;use MRO::Compat&quot; to the top of a package as you start converting it, and gradually replace your calls to &quot;NEXT::method()&quot; with &quot;maybe::next::method()&quot;, and calls to &quot;NEXT::ACTUAL::method()&quot; with &quot;next::method()&quot;.</p>
<p>Example:</p>

<pre>    sub yourmethod {
        my $self = shift;
        # $self-&gt;NEXT::yourmethod(@_); becomes
        $self-&gt;maybe::next::method();
    }
    sub othermethod {
        my $self = shift;
        # $self-&gt;NEXT::ACTUAL::yourmethodname(); becomes
        $self-&gt;next::method();
    }
</pre>
<p>On systems with Class::C3::XS present, this will automatically be used to speed up method re-dispatch. If you are running perl version 5.9.5 or greater then the C3 method resolution algorithm is included in perl. Correct use of MRO::Compat as shown above allows your code to be seamlessly forward and backwards compatible, taking advantage of native versions if available, but falling back to using pure perl &quot;Class::C3&quot;.</p> <h3>Writing new code</h3>
<p>Use Moose and make all of your plugins Moose::Roles, then use method modifiers to wrap methods.</p>
<p>Example:</p>

<pre>    package MyApp::Role::FooBar;
    use Moose::Role;
    before 'a_method' =&gt; sub {
        my ($self) = @_;
        # Do some stuff
    };
    around 'a_method' =&gt; sub {
        my $orig = shift;
        my $self = shift;
        # Do some stuff before
        my $ret = $self-&gt;$orig(@_); # Run wrapped method (or not!)
        # Do some stuff after
        return $ret;
    };
    package MyApp;
    use Moose;
    with 'MyApp::Role::FooBar';
</pre> <h2>CAVEATS</h2>
<p>There are some inheritance hierarchies that it is possible to create which cannot be resolved to a simple C3 hierarchy. In that case, this module will fall back to using &quot;NEXT&quot;. In this case a warning will be emitted.</p>
<p>Because calculating the method resolution order of every class every time &quot;-&gt;NEXT::foo&quot; is used from within it is too expensive, runtime manipulations of @ISA are prohibited.</p> <h2>FUNCTIONS</h2>
<p>This module replaces &quot;NEXT::AUTOLOAD&quot; with its own version. If warnings are enabled then a warning will be emitted on the first use of &quot;NEXT&quot; by each package.</p> <h2>SEE ALSO</h2>
<p>MRO::Compat and Class::C3 for method re-dispatch and Moose for method modifiers and roles.</p>
<p>NEXT for documentation on the functionality you'll be removing.</p> <h2>AUTHORS</h2>
<ul> <li>Florian Ragwitz &lt;rafl@debian.org&gt;</li> <li>Tomas Doran &lt;bobtfish@bobtfish.net&gt;</li>
</ul> <h2>CONTRIBUTOR</h2>
<p>Karen Etheridge &lt;ether@cpan.org&gt;</p> <h2>COPYRIGHT AND LICENSE</h2>
<p>This software is copyright (c) 2015 by Florian Ragwitz.</p>
<p>This is free software; you can redistribute it and/or modify it under the same terms as the Perl 5 programming language system itself.</p>
