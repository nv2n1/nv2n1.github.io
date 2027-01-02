---
title: "MooseX::Types::DateTime::MoreCoercions(3)"
name: "moosex-types-datetime-morecoercions"
section: "3"
letter: "m"
url: "/docs/linux/man/3-moosex-types-datetime-morecoercions/"
description: "MooseX::Types::DateTime::MoreCoercions – Extensions to MooseX::Types::DateTime"
---

<p>MooseX::Types::DateTime::MoreCoercions – Extensions to MooseX::Types::DateTime</p> <h2>VERSION</h2>
<p>version 0.15</p> <h2>SYNOPSIS</h2>
<pre><code>    package MyApp::MyClass;
    use MooseX::Types::DateTime::MoreCoercions qw( DateTime );
    has created =&gt; (
        isa =&gt; DateTime,
        is =&gt; "rw",
        coerce =&gt; 1,
    );
    my $instance = MyApp::MyClass-&gt;new(created=&gt;'January 1, 1980');
    print $instance-&gt;created-&gt;year; # is 1980
    ## Coercions from the base type continue to work as normal.
    my $instance = MyApp::MyClass-&gt;new(created=&gt;{year=&gt;2000,month=&gt;1,day=&gt;10});</code></pre><p>Please see the test case for more example usage.</p><h2>DESCRIPTION</h2>
<p>This module builds on MooseX::Types::DateTime to add additional custom types and coercions. Since it builds on an existing type, all coercions and constraints are inherited.</p> <h2>SUBTYPES</h2>
<p>This module defines the following additional subtypes.</p> <h3>DateTime</h3>
<p>Subtype of &quot;DateTime&quot; in MooseX::Types::DateTime. Adds an additional coercion from strings.</p>
<p>Uses DateTimeX::Easy to try and convert strings, like &quot;yesterday&quot; into a valid DateTime object. Please note that due to ambiguity with how different systems might localize their timezone, string parsing may not always return the most expected value. IN general we try to localize to UTC whenever possible. Feedback welcomed!</p> <h3>Duration</h3>
<p>Subtype of &quot;Duration&quot; in MooseX::Types::DateTime that coerces from a string. We use the module Time::Duration::Parse to attempt this.</p> <h2>CAVEATS</h2>
<p>Firstly, this module uses DateTimeX::Easy which is way more DWIM than any sane person would desire. DateTimeX::Easy works by falling back until something makes sense, this is variable. Furthermore, all the modules that DateTimeX::Easy *can* use aren't required for &quot;proper&quot; function of DateTimeX::Easy. What does this mean? Simple, your mileage may vary in your coercions because DateTimeX::Easy is installation specific.</p> <h2>SEE ALSO</h2>
<ul> <li>MooseX::Types::DateTime Replacement for this module -- coercions with less voodoo</li> <li>DateTimeX::Easy Backend of this module</li> <li>Time::Duration::Parse Duration parsing backend for this module</li>
</ul> <h2>AUTHOR</h2>
<p>John Napiorkowski &lt;jjn1056 at yahoo.com&gt;</p>
<p>Broken into a separate package from MooseX::Types::DateTime by Evan Carroll.</p>
<p>Forked from MooseX::Types::DateTimeX and ported back to use MooseX::Types::DateTime by Dagfinn Ilmari Mannsaaker &lt;ilmari@ilmari.org&gt;.</p> <h2>AUTHORS</h2>
<ul> <li>John Napiorkowski &lt;jjn1056@yahoo.com&gt;</li> <li>Dagfinn Ilmari Mannsaaker &lt;ilmari@ilmari.org&gt;</li>
</ul> <h2>CONTRIBUTORS</h2>
<ul> <li>Karen Etheridge &lt;ether@cpan.org&gt;</li> <li>Evan Carroll &lt;me+cpan@evancarroll.com&gt;</li> <li>gregor herrmann &lt;gregoa@debian.org&gt;</li>
</ul> <h2>COPYRIGHT AND LICENSE</h2>
<p>This software is copyright (c) 2008 by John Napiorkowski.</p>
<p>This is free software; you can redistribute it and/or modify it under the same terms as the Perl 5 programming language system itself.</p>
