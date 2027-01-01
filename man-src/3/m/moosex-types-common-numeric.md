---
title: "MooseX::Types::Common::Numeric(3)"
name: "moosex-types-common-numeric"
section: "3"
letter: "m"
url: "/docs/linux/man/3-moosex-types-common-numeric/"
description: "MooseX::Types::Common::Numeric – Commonly used numeric types"
---

<p>MooseX::Types::Common::Numeric – Commonly used numeric types</p> <h2>VERSION</h2>
<p>version 0.001015</p> <h2>SYNOPSIS</h2>
<pre><code>    use MooseX::Types::Common::Numeric qw/PositiveInt/;
    has count =&gt; (is =&gt; 'rw', isa =&gt; PositiveInt);
    ...
    #this will fail
    $object-&gt;count(-33);</code></pre><h2>DESCRIPTION</h2>
<p>A set of commonly-used numeric type constraints that do not ship with Moose by default.</p>
<ul> <li>&quot;PositiveNum&quot;</li> <li>&quot;PositiveOrZeroNum&quot;</li> <li>&quot;PositiveInt&quot;</li> <li>&quot;PositiveOrZeroInt&quot;</li> <li>&quot;NegativeNum&quot;</li> <li>&quot;NegativeOrZeroNum&quot;</li> <li>&quot;NegativeInt&quot;</li> <li>&quot;NegativeOrZeroInt&quot;</li> <li>&quot;SingleDigit&quot;</li>
</ul> <h2>SEE ALSO</h2>
<dl> 
<dt>•</dt> 
<dd>MooseX::Types::Common::String</dd>
</dl> <h2>SUPPORT</h2>
<p>Bugs may be submitted through the RT bug tracker &lt;https://rt.cpan.org/Public/Dist/Display.html?Name=MooseX-Types-Common&gt; (or bug-MooseX-Types-Common@rt.cpan.org &lt;mailto:bug-MooseX-Types-Common@rt.cpan.org&gt;).</p>
<p>There is also a mailing list available for users of this distribution, at &lt;http://lists.perl.org/list/moose.html&gt;.</p>
<p>There is also an irc channel available for users of this distribution, at &quot;#moose&quot; on &quot;irc.perl.org&quot; &lt;irc://irc.perl.org/#moose&gt;.</p> <h2>AUTHORS</h2>
<ul> <li>Matt S Trout - mst (at) shadowcat.co.uk (&lt;https://www.shadowcat.co.uk/&gt;)</li> <li>K. James Cheetham &lt;jamie@shadowcat.co.uk&gt;</li> <li>Guillermo Roditi &lt;groditi@gmail.com&gt;</li>
</ul> <h2>COPYRIGHT AND LICENSE</h2>
<p>This software is copyright (c) 2009 by Matt S Trout - mst (at) shadowcat.co.uk (&lt;https://www.shadowcat.co.uk/&gt;).</p>
<p>This is free software; you can redistribute it and/or modify it under the same terms as the Perl 5 programming language system itself.</p>
