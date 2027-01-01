---
title: "MooseX::Types::Combine(3)"
name: "moosex-types-combine"
section: "3"
letter: "m"
url: "/docs/linux/man/3-moosex-types-combine/"
description: "MooseX::Types::Combine – Combine type libraries for exporting"
---

<p>MooseX::Types::Combine – Combine type libraries for exporting</p> <h2>VERSION</h2>
<p>version 0.51</p> <h2>SYNOPSIS</h2>
<pre><code>    package CombinedTypeLib;
    use base 'MooseX::Types::Combine';
    __PACKAGE__-&gt;provide_types_from(qw/TypeLib1 TypeLib2/);
    package UserClass;
    use CombinedTypeLib qw/Type1 Type2 ... /;</code></pre><h2>DESCRIPTION</h2>
<p>Allows you to create a single class that will allow you to export types from multiple type libraries:</p>

<pre>    package TransportTypes;
    use base 'MooseX::Types::Combine';
    __PACKAGE__-&gt;provide_types_from(qw/ MotorizedTypes UnmotorizedTypes /);
    1;
</pre>
<p>In this example all types defined in &quot;MotorizedTypes&quot; and &quot;UnmotorizedTypes&quot; are available through the &quot;TransportTypes&quot; combined type library.</p>

<pre>    package SkiingTrip;
    use Moose;
    use TransportTypes qw( CarType SkisType );
    has car =&gt; ( is =&gt; 'ro', isa =&gt; CarType, required =&gt; 1 );
    has ski_rack =&gt; ( is =&gt; 'ro', isa =&gt; ArrayRef[SkisType], required =&gt; 1 );
    ...
</pre>
<p>Libraries on the right end of the list passed to &quot;provide_types_from&quot; take precedence over those on the left in case of conflicts. So, in the above example if both the &quot;MotorizedTypes&quot; and &quot;UnmotorizedTypes&quot; libraries provided a &quot;Bike&quot; type, you'd get the bicycle from &quot;UnmotorizedTypes&quot; not the motorbike from &quot;MorotizedTypes&quot;.</p>
<p>You can also further combine combined type libraries with additional type libraries or other combined type libraries in the same way to provide even larger type libraries:</p>

<pre>    package MeetingTransportTypes;
    use base 'MooseX::Types::Combine';
    __PACKAGE__-&gt;provide_types_from(qw/ TransportTypes TelepresenceTypes /);
    1;
</pre> <h2>CLASS METHODS</h2> <h3>provide_types_from</h3>
<p>Sets or returns a list of type libraries (or combined type libraries) to re-export from.</p> <h3>type_names</h3>
<p>Returns a list of all known types by their name.</p> <h2>SEE ALSO</h2>
<p>MooseX::Types</p> <h2>SUPPORT</h2>
<p>Bugs may be submitted through the RT bug tracker &lt;https://rt.cpan.org/Public/Dist/Display.html?Name=MooseX-Types&gt; (or bug-MooseX-Types@rt.cpan.org &lt;mailto:bug-MooseX-Types@rt.cpan.org&gt;).</p>
<p>There is also a mailing list available for users of this distribution, at &lt;http://lists.perl.org/list/moose.html&gt;.</p>
<p>There is also an irc channel available for users of this distribution, at &quot;#moose&quot; on &quot;irc.perl.org&quot; &lt;irc://irc.perl.org/#moose&gt;.</p> <h2>AUTHOR</h2>
<p>Robert &quot;phaylon&quot; Sedlacek &lt;rs@474.at&gt;</p> <h2>COPYRIGHT AND LICENCE</h2>
<p>This software is copyright (c) 2007 by Robert &quot;phaylon&quot; Sedlacek.</p>
<p>This is free software; you can redistribute it and/or modify it under the same terms as the Perl 5 programming language system itself.</p>
