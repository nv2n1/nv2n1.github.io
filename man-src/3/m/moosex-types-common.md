---
title: "MooseX::Types::Common(3)"
name: "moosex-types-common"
section: "3"
letter: "m"
url: "/docs/linux/man/3-moosex-types-common/"
description: "MooseX::Types::Common – A library of commonly used type constraints"
---

<p>MooseX::Types::Common – A library of commonly used type constraints</p> <h2>VERSION</h2>
<p>version 0.001015</p> <h2>SYNOPSIS</h2>
<pre><code>    use MooseX::Types::Common::String qw/SimpleStr/;
    has short_str =&gt; (is =&gt; 'rw', isa =&gt; SimpleStr);
    ...
    #this will fail
    $object-&gt;short_str("string\nwith\nbreaks");
    use MooseX::Types::Common::Numeric qw/PositiveInt/;
    has count =&gt; (is =&gt; 'rw', isa =&gt; PositiveInt);
    ...
    #this will fail
    $object-&gt;count(-33);</code></pre><h2>DESCRIPTION</h2>
<p>A set of commonly-used type constraints that do not ship with Moose by default.</p> <h2>SEE ALSO</h2>
<ul> <li>MooseX::Types::Common::String</li> <li>MooseX::Types::Common::Numeric</li> <li>MooseX::Types</li> <li>Moose::Util::TypeConstraints</li>
</ul> <h2>ORIGIN</h2>
<p>This distribution was extracted from the Reaction code base by Guillermo Roditi (groditi).</p> <h2>SUPPORT</h2>
<p>Bugs may be submitted through the RT bug tracker &lt;https://rt.cpan.org/Public/Dist/Display.html?Name=MooseX-Types-Common&gt; (or bug-MooseX-Types-Common@rt.cpan.org &lt;mailto:bug-MooseX-Types-Common@rt.cpan.org&gt;).</p>
<p>There is also a mailing list available for users of this distribution, at &lt;http://lists.perl.org/list/moose.html&gt;.</p>
<p>There is also an irc channel available for users of this distribution, at &quot;#moose&quot; on &quot;irc.perl.org&quot; &lt;irc://irc.perl.org/#moose&gt;.</p> <h2>AUTHORS</h2>
<ul> <li>Matt S Trout - mst (at) shadowcat.co.uk (&lt;https://www.shadowcat.co.uk/&gt;)</li> <li>K. James Cheetham &lt;jamie@shadowcat.co.uk&gt;</li> <li>Guillermo Roditi &lt;groditi@gmail.com&gt;</li>
</ul> <h2>CONTRIBUTORS</h2>
<ul> <li>Karen Etheridge &lt;ether@cpan.org&gt;</li> <li>Justin Hunter &lt;justin.d.hunter@gmail.com&gt;</li> <li>Dave Rolsky &lt;autarch@urth.org&gt;</li> <li>Gregory Oschwald &lt;oschwald@gmail.com&gt;</li> <li>Tomas Doran &lt;bobtfish@bobtfish.net&gt;</li> <li>Caleb Cushing &lt;xenoterracide@gmail.com&gt;</li> <li>Denis Ibaev &lt;dionys@gmail.com&gt;</li> <li>Graham Knop &lt;haarg@haarg.org&gt;</li> <li>Toby Inkster &lt;tobyink@cpan.org&gt;</li>
</ul> <h2>COPYRIGHT AND LICENSE</h2>
<p>This software is copyright (c) 2009 by Matt S Trout - mst (at) shadowcat.co.uk (&lt;https://www.shadowcat.co.uk/&gt;).</p>
<p>This is free software; you can redistribute it and/or modify it under the same terms as the Perl 5 programming language system itself.</p>
