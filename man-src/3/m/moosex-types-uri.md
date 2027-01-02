---
title: "MooseX::Types::URI(3)"
name: "moosex-types-uri"
section: "3"
letter: "m"
url: "/docs/linux/man/3-moosex-types-uri/"
description: "MooseX::Types::URI – URI related types and coercions for Moose"
---

<p>MooseX::Types::URI – URI related types and coercions for Moose</p> <h2>VERSION</h2>
<p>version 0.10</p> <h2>SYNOPSIS</h2>
<pre><code>        use MooseX::Types::URI qw(Uri FileUri DataUri);</code></pre><h2>DESCRIPTION</h2>
<p>This package provides Moose types for fun with URIs.</p> <h2>TYPES</h2>
<p>The types are with &quot;ucfirst&quot; naming convention so that they don't mask the URI class.</p> <h3>&quot;Uri&quot;</h3>
<p>Either URI or URI::WithBase</p>
<p>Coerces from &quot;Str&quot; via &quot;new&quot; in URI.</p>
<p>Coerces from Path::Class::File and Path::Class::Dir via &quot;new&quot; in URI::file (but only if MooseX::Types::Path::Class is installed)</p>
<p>Coerces from &quot;ScalarRef&quot; via &quot;new&quot; in URI::data.</p>
<p>Coerces from &quot;HashRef&quot; using URI::FromHash.</p> <h3>&quot;DataUri&quot;</h3>
<p>A URI whose scheme is &quot;data&quot;.</p>
<p>Coerces from &quot;Str&quot; and &quot;ScalarRef&quot; via &quot;new&quot; in URI::data.</p> <h3>&quot;FileUri&quot;</h3>
<p>A URI::file class type.</p>
<p>Has coercions from &quot;Str&quot; (and optionally Path::Class::File and Path::Class::Dir) via &quot;new&quot; in URI::file</p>
<p>It has slightly DWIMier types than the URI classes have due to implementation details, so the types should be more forgiving when ducktyping will work anyway (e.g. URI::WithBase does not inherit URI).</p> <h2>TODO</h2>
<p>Think about Path::Resource integration of some sort</p> <h2>SUPPORT</h2>
<p>Bugs may be submitted through the RT bug tracker &lt;https://rt.cpan.org/Public/Dist/Display.html?Name=MooseX-Types-URI&gt; (or bug-MooseX-Types-URI@rt.cpan.org &lt;mailto:bug-MooseX-Types-URI@rt.cpan.org&gt;).</p>
<p>There is also a mailing list available for users of this distribution, at &lt;http://lists.perl.org/list/moose.html&gt;.</p>
<p>There is also an irc channel available for users of this distribution, at &quot;#moose&quot; on &quot;irc.perl.org&quot; &lt;irc://irc.perl.org/#moose&gt;.</p> <h2>AUTHOR</h2>
<p>יובל קוג'מן (Yuval Kogman) &lt;nothingmuch@woobling.org&gt;</p> <h2>CONTRIBUTORS</h2>
<ul> <li>Karen Etheridge &lt;ether@cpan.org&gt;</li> <li>Florian Ragwitz &lt;rafl@debian.org&gt;</li> <li>Olivier Mengué &lt;dolmen@cpan.org&gt;</li> <li>Daniel Pittman &lt;daniel@rimspace.net&gt;</li> <li>MORIYA Masaki (gardejo) &lt;moriya@ermitejo.com&gt;</li> <li>Shawn M Moore &lt;sartak@gmail.com&gt;</li>
</ul> <h2>COPYRIGHT AND LICENCE</h2>
<p>This software is copyright (c) 2008 by יובל קוג'מן (Yuval Kogman).</p>
<p>This is free software; you can redistribute it and/or modify it under the same terms as the Perl 5 programming language system itself.</p>
