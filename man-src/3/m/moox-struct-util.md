---
title: "MooX::Struct::Util(3)"
name: "moox-struct-util"
section: "3"
letter: "m"
url: "/docs/linux/man/3-moox-struct-util/"
description: "MooX::Struct::Util – extensions for MooX::Struct that would have been overkill to include"
---

<p>MooX::Struct::Util – extensions for MooX::Struct that would have been overkill to include</p> <h2>LAZY DEFAULTS</h2>
<p>Sugar for lazily defaulted attributes. The following two are effectively the same.</p>

<pre> use MooX::Struct WebPage1 =&gt; [
    user_agent =&gt; [
       lazy     =&gt; 1,
       default  =&gt; sub { LWP::UserAgent-&gt;new },
    ],
 ];
 
 use MooX::Struct::Util qw(lazy_default);
 use MooX::Struct WebPage2 =&gt; [
    user_agent =&gt; lazy_default { LWP::UserAgent-&gt;new },
 ];
</pre> <h2>BUGS</h2>
<p>Please report any bugs to &lt;http://rt.cpan.org/Dist/Display.html?Queue=MooX-Struct&gt;.</p> <h2>SEE ALSO</h2>
<p>MooX::Struct.</p> <h2>AUTHOR</h2>
<p>Toby Inkster &lt;tobyink@cpan.org&gt;.</p> <h2>COPYRIGHT AND LICENCE</h2>
<p>This software is copyright (c) 2012-2013, 2017-2018 by Toby Inkster.</p>
<p>This is free software; you can redistribute it and/or modify it under the same terms as the Perl 5 programming language system itself.</p> <h2>DISCLAIMER OF WARRANTIES</h2>
<p>THIS PACKAGE IS PROVIDED &quot;AS IS&quot; AND WITHOUT ANY EXPRESS OR IMPLIED WARRANTIES, INCLUDING, WITHOUT LIMITATION, THE IMPLIED WARRANTIES OF MERCHANTIBILITY AND FITNESS FOR A PARTICULAR PURPOSE.</p>
