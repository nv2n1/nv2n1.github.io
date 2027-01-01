---
title: "MooseX::Aliases(3)"
name: "moosex-aliases"
section: "3"
letter: "m"
url: "/docs/linux/man/3-moosex-aliases/"
description: "MooseX::Aliases – easy aliasing of methods and attributes in Moose"
---

<p>MooseX::Aliases – easy aliasing of methods and attributes in Moose</p> <h2>VERSION</h2>
<p>version 0.11</p> <h2>SYNOPSIS</h2>
<pre><code>    package MyApp;
    use Moose;
    use MooseX::Aliases;
    has this =&gt; (
        isa   =&gt; 'Str',
        is    =&gt; 'rw',
        alias =&gt; 'that',
    );
    sub foo { my $self = shift; print $self-&gt;that }
    alias bar =&gt; 'foo';
    my $o = MyApp-&gt;new();
    $o-&gt;this('Hello World');
    $o-&gt;bar; # prints 'Hello World'</code></pre><p>or</p><pre><code>    package MyApp::Role;
    use Moose::Role;
    use MooseX::Aliases;
    has this =&gt; (
        isa   =&gt; 'Str',
        is    =&gt; 'rw',
        alias =&gt; 'that',
    );
    sub foo { my $self = shift; print $self-&gt;that }
    alias bar =&gt; 'foo';</code></pre><h2>DESCRIPTION</h2>
<p>The MooseX::Aliases module will allow you to quickly alias methods in Moose. It provides an alias parameter for &quot;has()&quot; to generate aliased accessors as well as the standard ones. Attributes can also be initialized in the constructor via their aliased names.</p>
<p>You can create more than one alias at once by passing a arrayref:</p>

<pre>    has ip_addr =&gt; (
        alias =&gt; [ qw(ipAddr ip) ],
    );
</pre> <h2>FUNCTIONS</h2> <h3>alias ALIAS METHODNAME</h3>
<p>Installs ALIAS as a method that is aliased to the method METHODNAME.</p> <h2>ALIASING VERSUS OTHER MOOSE FEATURES</h2> <h3>Aliasing versus inheritance</h3>
<pre>    {
        package Parent;
        use Moose;
        use MooseX::Aliases;
        sub method1 { &quot;A&quot; }
        alias method2 =&gt; &quot;method1&quot;;
    }
    {
        package Child1;
        use Moose;
        extends &quot;Parent&quot;;
        sub method1 { &quot;B&quot; }
    }
    {
        package Child2;
        use Moose;
        extends &quot;Parent&quot;;
        sub method2 { &quot;C&quot; }
    }
</pre>
<p>In the example above, Child1 overrides the method using its original name (&quot;method1&quot;). As a result, calling &quot;method1&quot; or &quot;method2&quot; returns &quot;B&quot;. Child2 overrides the method using its alias (&quot;method2&quot;). As a result, calling &quot;method2&quot; returns &quot;C&quot;, but calling &quot;method1&quot; falls through to the parent class, so returns &quot;A&quot;.</p> <h3>Aliasing versus method modifiers</h3>
<pre>    {
        package Class1;
        use Moose;
        use MooseX::Aliases;
        sub method1 { &quot;A&quot; }
        alias method2 =&gt; &quot;method1&quot;;
        around method1 =&gt; sub { &quot;B&quot; };
    }
    {
        package Class2;
        use Moose;
        use MooseX::Aliases;
        sub method1 { &quot;A&quot; }
        alias method2 =&gt; &quot;method1&quot;;
        around method2 =&gt; sub { &quot;B&quot; };
    }
</pre>
<p>In the example above, Class1's around modifier modifies the method using its original name. As a result, both &quot;method1&quot; and &quot;method2&quot; return &quot;B&quot;. Class2's around modifier modifies the alias, so &quot;method2&quot; returns &quot;B&quot;, but &quot;method1&quot; continues to return &quot;A&quot;.</p> <h2>BUGS</h2>
<p>No known bugs.</p>
<p>Please report any bugs to GitHub Issues at &lt;https://github.com/doy/moosex-aliases/issues&gt;.</p> <h2>SEE ALSO</h2>
<p>Method::Alias</p> <h2>SUPPORT</h2>
<p>You can find this documentation for this module with the perldoc command.</p>

<pre>    perldoc MooseX::Aliases
</pre>
<p>You can also look for information at:</p>
<ul> <li>MetaCPAN <p>&lt;https://metacpan.org/release/MooseX-Aliases&gt;</p> </li> <li>Github <p>&lt;https://github.com/doy/moosex-aliases&gt;</p> </li> <li>RT: CPAN's request tracker <p>&lt;http://rt.cpan.org/NoAuth/Bugs.html?Dist=MooseX-Aliases&gt;</p> </li> <li>CPAN Ratings <p>&lt;http://cpanratings.perl.org/d/MooseX-Aliases&gt;</p> </li>
</ul> <h2>AUTHORS</h2>
<ul> <li>Jesse Luehrs &lt;doy@tozt.net&gt;</li> <li>Chris Prather &lt;chris@prather.org&gt;</li> <li>Justin Hunter &lt;justin.d.hunter@gmail.com&gt;</li>
</ul> <h2>COPYRIGHT AND LICENSE</h2>
<p>This software is copyright (c) 2013 by Jesse Luehrs.</p>
<p>This is free software; you can redistribute it and/or modify it under the same terms as the Perl 5 programming language system itself.</p>
