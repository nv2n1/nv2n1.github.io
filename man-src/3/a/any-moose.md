---
title: "Any::Moose(3)"
name: "any-moose"
section: "3"
letter: "a"
url: "/docs/linux/man/3-any-moose/"
description: "Any::Moose – (DEPRECATED) use Moo instead!"
---

<p>Any::Moose – (DEPRECATED) use Moo instead!</p> <h2>VERSION</h2>
<p>version 0.27</p> <h2>DEPRECATION</h2>
<p>日本語翻訳: http://blog.64p.org/entry/2013/02/06/094906</p>
<p>Please use Moo instead of Any::Moose for new code.</p>
<p>Moo classes and roles will transparently and correctly upgrade to Moose when needed. This is a fundamentally better design than what Any::Moose offers. Mouse metaclasses do not interact with Moose metaclasses which leaks abstractions all over the place.</p>
<p>Any::Moose had a good run. It was a simplistic but expedient answer for getting Moose syntax on the cheap but with the transparent upgrade path to Moose when you needed it. But really, please don't use it any more. :)</p>
<p>You may find MooX::late useful for porting your code from Any::Moose to Moo.</p>
<p>For the sparse documentation Any::Moose used to include, see &lt;https://metacpan.org/module/SARTAK/Any-Moose-0.18/lib/Any/Moose.pm&gt;</p> <h2>SUPPORT</h2>
<p>Bugs may be submitted through the RT bug tracker &lt;https://rt.cpan.org/Public/Dist/Display.html?Name=Any-Moose&gt; (or bug-Any-Moose@rt.cpan.org &lt;mailto:bug-Any-Moose@rt.cpan.org&gt;).</p>
<p>There is also a mailing list available for users of this distribution, at &lt;http://lists.perl.org/list/moose.html&gt;.</p>
<p>There is also an irc channel available for users of this distribution, at &quot;#moose&quot; on &quot;irc.perl.org&quot; &lt;irc://irc.perl.org/#moose&gt;.</p> <h2>AUTHORS</h2>
<ul> <li>Shawn M Moore &lt;code@sartak.org&gt;</li> <li>Florian Ragwitz &lt;rafl@debian.org&gt;</li> <li>Stevan Little &lt;stevan@iinteractive.com&gt;</li> <li>藤 吾郎 (Fuji Goro) &lt;gfuji@cpan.org&gt;</li>
</ul> <h2>CONTRIBUTORS</h2>
<ul> <li>Karen Etheridge &lt;ether@cpan.org&gt;</li> <li>Tokuhiro Matsuno &lt;tokuhirom@gmail.com&gt;</li> <li>Ricardo Signes &lt;rjbs@cpan.org&gt;</li> <li>Graham Knop &lt;haarg@haarg.org&gt;</li> <li>Stevan Little &lt;stevan.little@iinteractive.com&gt;</li> <li>Chris 'BinGOs' Williams &lt;chris@bingosnet.co.uk&gt;</li>
</ul> <h2>COPYRIGHT AND LICENSE</h2>
<p>This software is copyright (c) 2009 by Best Practical Solutions.</p>
<p>This is free software; you can redistribute it and/or modify it under the same terms as the Perl 5 programming language system itself.</p>
