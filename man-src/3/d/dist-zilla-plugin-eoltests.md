---
title: "Dist::Zilla::Plugin::EOLTests(3)"
name: "dist-zilla-plugin-eoltests"
section: "3"
letter: "d"
url: "/docs/linux/man/3-dist-zilla-plugin-eoltests/"
description: "Dist::Zilla::Plugin::EOLTests – (DEPRECATED) Release tests making sure correct line endings are used"
---

<p>Dist::Zilla::Plugin::EOLTests – (DEPRECATED) Release tests making sure correct line endings are used</p> <h2>VERSION</h2>
<p>version 0.19</p> <h2>SYNOPSIS</h2>
<p>In your dist.ini:</p><pre><code>    [EOLTests]</code></pre><h2>DESCRIPTION</h2>
<p>This is a plugin that runs at the gather files stage, providing the file <i>xt/release/eol.t</i>, a standard Test::EOL test.</p>
<p>THIS MODULE IS DEPRECATED. Please use Dist::Zilla::Plugin::Test::EOL instead. it may be removed at a later time (but not before April 2015).</p>
<p>In the meantime, it will continue working -- although with a warning. Refer to the replacement for the full documentation.</p> <h2>SUPPORT</h2>
<p>Bugs may be submitted through the RT bug tracker &lt;https://rt.cpan.org/Public/Dist/Display.html?Name=Dist-Zilla-Plugin-Test-EOL&gt; (or bug-Dist-Zilla-Plugin-Test-EOL@rt.cpan.org &lt;mailto:bug-Dist-Zilla-Plugin-Test-EOL@rt.cpan.org&gt;).</p>
<p>There is also a mailing list available for users of this distribution, at &lt;http://dzil.org/#mailing-list&gt;.</p>
<p>There is also an irc channel available for users of this distribution, at &quot;#distzilla&quot; on &quot;irc.perl.org&quot; &lt;irc://irc.perl.org/#distzilla&gt;.</p> <h2>AUTHORS</h2>
<ul> <li>Florian Ragwitz &lt;rafl@debian.org&gt;</li> <li>Caleb Cushing &lt;xenoterracide@gmail.com&gt;</li> <li>Karen Etheridge &lt;ether@cpan.org&gt;</li>
</ul> <h2>COPYRIGHT AND LICENCE</h2>
<p>This software is copyright (c) 2010 by Florian Ragwitz &lt;rafl@debian.org&gt;.</p>
<p>This is free software; you can redistribute it and/or modify it under the same terms as the Perl 5 programming language system itself.</p>
