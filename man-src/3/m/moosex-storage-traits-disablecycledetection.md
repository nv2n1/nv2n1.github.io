---
title: "MooseX::Storage::Traits::DisableCycleDetection(3)"
name: "moosex-storage-traits-disablecycledetection"
section: "3"
letter: "m"
url: "/docs/linux/man/3-moosex-storage-traits-disablecycledetection/"
description: "MooseX::Storage::Traits::DisableCycleDetection – A custom trait to bypass cycle detection"
---

<p>MooseX::Storage::Traits::DisableCycleDetection – A custom trait to bypass cycle detection</p> <h2>VERSION</h2>
<p>version 0.53</p> <h2>SYNOPSIS</h2>
<pre><code>    package Double;
    use Moose;
    use MooseX::Storage;
    with Storage( traits =&gt; ['DisableCycleDetection'] );
    has 'x' =&gt; ( is =&gt; 'rw', isa =&gt; 'HashRef' );
    has 'y' =&gt; ( is =&gt; 'rw', isa =&gt; 'HashRef' );
    my $ref = {};
    my $double = Double-&gt;new( 'x' =&gt; $ref, 'y' =&gt; $ref );
    $double-&gt;pack;</code></pre><h2>DESCRIPTION</h2>
<p>&quot;MooseX::Storage&quot; implements a primitive check for circular references. This check also triggers on simple cases as shown in the Synopsis. Providing the &quot;DisableCycleDetection&quot; traits disables checks for any cyclical references, so if you know what you are doing, you can bypass this check.</p>
<p>This trait is applied to all objects that inherit from it. To use this on a per-case basis, see &quot;disable_cycle_check&quot; in MooseX::Storage::Basic.</p>
<p>See the SYNOPSIS for a nice example that can be easily cargo-culted.</p> <h2>SUPPORT</h2>
<p>Bugs may be submitted through the RT bug tracker &lt;https://rt.cpan.org/Public/Dist/Display.html?Name=MooseX-Storage&gt; (or bug-MooseX-Storage@rt.cpan.org &lt;mailto:bug-MooseX-Storage@rt.cpan.org&gt;).</p>
<p>There is also a mailing list available for users of this distribution, at &lt;http://lists.perl.org/list/moose.html&gt;.</p>
<p>There is also an irc channel available for users of this distribution, at &quot;#moose&quot; on &quot;irc.perl.org&quot; &lt;irc://irc.perl.org/#moose&gt;.</p> <h2>AUTHORS</h2>
<ul> <li>Chris Prather &lt;chris.prather@iinteractive.com&gt;</li> <li>Stevan Little &lt;stevan.little@iinteractive.com&gt;</li> <li>יובל קוג'מן (Yuval Kogman) &lt;nothingmuch@woobling.org&gt;</li>
</ul> <h2>COPYRIGHT AND LICENSE</h2>
<p>This software is copyright (c) 2007 by Infinity Interactive, Inc.</p>
<p>This is free software; you can redistribute it and/or modify it under the same terms as the Perl 5 programming language system itself.</p>
