---
title: "MooX::StrictConstructor(3)"
name: "moox-strictconstructor"
section: "3"
letter: "m"
url: "/docs/linux/man/3-moox-strictconstructor/"
description: "MooX::StrictConstructor – Make your Moo-based object constructors blow up on unknown attributes"
---

<p>MooX::StrictConstructor – Make your Moo-based object constructors blow up on unknown attributes</p> <h2>SYNOPSIS</h2>
<pre><code>    package My::Class;
    use Moo;
    use MooX::StrictConstructor;
    has 'size' =&gt; ( is =&gt; 'rw' );
    # then somewhere else, when constructing a new instance
    # of My::Class ...
    # this blows up because color is not a known attribute
    My::Class-&gt;new( size =&gt; 5, color =&gt; 'blue' );</code></pre><h2>DESCRIPTION</h2>
<p>Simply loading this module makes your constructors &quot;strict&quot;. If your constructor is called with an attribute init argument that your class does not declare, then it dies. This is a great way to catch small typos.</p> <h3>STANDING ON THE SHOULDERS OF ...</h3>
<p>This module was inspired by MooseX::StrictConstructor, and includes some implementation details taken from it.</p> <h3>SUBVERTING STRICTNESS</h3>
<p>There are two options for subverting the strictness to handle problematic arguments. They can be handled in &quot;BUILDARGS&quot; or in &quot;BUILD&quot;.</p>
<p>You can use a &quot;BUILDARGS&quot; function to handle them, e.g. this will allow you to pass in a parameter called &quot;spy&quot; without raising an exception. Useful? Only you can tell.</p>

<pre>   sub BUILDARGS {
       my ($self, %params) = @_;
       my $spy = delete $params{spy};
       # do something useful with the spy param
       return \%params;
   }
</pre>
<p>It is also possible to handle extra parameters in &quot;BUILD&quot;. This requires the strictness check to be performed at the end of object construction rather than at the beginning.</p>

<pre>    use MooX::StrictConstuctor -late;
    sub BUILD {
        my ($self, $params) = @_;
        if ( my $spy = delete $params-&gt;{spy} ) {
            # do something useful
        }
    }
</pre>
<p>When using this option, the object will be fully constructed before checking the parameters, and a failure will cause the destructor to be run.</p> <h2>BUGS/ODDITIES</h2> <h3>Inheritance</h3>
<p>A class that uses MooX::StrictConstructor but extends a non-Moo class will not be handled properly. This code hooks into the constructor as it is being strung up (literally) and that happens in the parent class, not the one using strict.</p>
<p>A class that inherits from a Moose based class will discover that the Moose class's attributes are disallowed. Given sufficient Moose meta knowledge it might be possible to work around this. I'd appreciate pull requests and or an outline of a solution.</p> <h3>Interactions with namespace::clean</h3>
<p>MooX::StrictConstructor creates a &quot;new&quot; method that namespace::clean will over-zealously clean. Workarounds include using namespace::autoclean, using MooX::StrictConstructor <b>after</b> namespace::clean or telling namespace::clean to ignore &quot;new&quot; with something like:</p>

<pre>  use namespace::clean -except =&gt; ['new'];
</pre> <h2>SEE ALSO</h2>
<dl> 
<dt>•</dt> 
<dd>MooseX::StrictConstructor</dd>
</dl> <h2>BUGS</h2>
<p>Please report any bugs or feature requests on the bugtracker website &lt;https://rt.cpan.org/Public/Dist/Display.html?Name=MooX-StrictConstructor&gt; or by email to bug-MooX-StrictConstructor@rt.cpan.org &lt;mailto:bug-MooX-StrictConstructor@rt.cpan.org&gt;.</p>
<p>When submitting a bug or request, please include a test-file or a patch to an existing test-file that illustrates the bug or desired feature.</p> <h2>AUTHOR</h2>
<p>George Hartzell &lt;hartzell@cpan.org&gt;</p> <h2>CONTRIBUTORS</h2>
<ul> <li>George Hartzell &lt;hartzell@alerce.com&gt;</li> <li>Graham Knop &lt;haarg@haarg.org&gt;</li> <li>JJ Merelo &lt;jjmerelo@gmail.com&gt;</li> <li>jrubinator &lt;jjrs.pam+github@gmail.com&gt;</li> <li>mohawk2 &lt;mohawk2@users.noreply.github.com&gt;</li> <li>Samuel Kaufman &lt;samuel.c.kaufman@gmail.com&gt;</li> <li>Tim Bunce &lt;Tim.Bunce@pobox.com&gt;</li>
</ul> <h2>COPYRIGHT AND LICENSE</h2>
<p>This software is copyright (c) 2013 by George Hartzell.</p>
<p>This is free software; you can redistribute it and/or modify it under the same terms as the Perl 5 programming language system itself.</p>
