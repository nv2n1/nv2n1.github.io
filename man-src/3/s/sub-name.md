---
title: "Sub::Name(3)"
name: "sub-name"
section: "3"
letter: "s"
url: "/docs/linux/man/3-sub-name/"
description: "Sub::Name – (Re)name a sub"
---

<p>Sub::Name – (Re)name a sub</p> <h2>VERSION</h2>
<p>version 0.28</p> <h2>SYNOPSIS</h2>
<pre><code>    use Sub::Name;
    subname $name, $subref;
    $subref = subname foo =&gt; sub { ... };</code></pre><h2>DESCRIPTION</h2>
<p>This module has only one function, which is also exported by default:</p> <h3>subname NAME, CODEREF</h3>
<p>Assigns a new name to referenced sub. If package specification is omitted in the name, then the current package is used. The return value is the sub.</p>
<p>The name is only used for informative routines (caller, Carp, etc). You won't be able to actually invoke the sub by the given name. To allow that, you need to do glob-assignment yourself.</p>
<p>Note that for anonymous closures (subs that reference lexicals declared outside the sub itself) you can name each instance of the closure differently, which can be very useful for debugging.</p> <h2>SEE ALSO</h2>
<ul> <li>Sub::Identify - for getting information about subs</li> <li>Sub::Util - set_subname is another implementation of &quot;subname&quot;</li>
</ul> <h2>SUPPORT</h2>
<p>Bugs may be submitted through the RT bug tracker &lt;https://rt.cpan.org/Public/Dist/Display.html?Name=Sub-Name&gt; (or bug-Sub-Name@rt.cpan.org &lt;mailto:bug-Sub-Name@rt.cpan.org&gt;).</p>
<p>There is also an irc channel available for users of this distribution, at &quot;#toolchain&quot; on &quot;irc.perl.org&quot; &lt;irc://irc.perl.org/#toolchain&gt;.</p> <h2>AUTHOR</h2>
<p>Matthijs van Duin &lt;xmath@cpan.org&gt;</p> <h2>CONTRIBUTORS</h2>
<ul> <li>Karen Etheridge &lt;ether@cpan.org&gt;</li> <li>Graham Knop &lt;haarg@haarg.org&gt;</li> <li>Leon Timmermans &lt;fawaka@gmail.com&gt;</li> <li>Florian Ragwitz &lt;rafl@debian.org&gt;</li> <li>Reini Urban &lt;rurban@cpan.org&gt;</li> <li>Matthijs van Duin &lt;xmath-no-spam@nospam.cpan.org&gt;</li> <li>Dagfinn Ilmari Mannsåker &lt;ilmari@ilmari.org&gt;</li> <li>gfx &lt;gfuji@cpan.org&gt;</li> <li>Aristotle Pagaltzis &lt;pagaltzis@gmx.de&gt;</li> <li>Alexander Bluhm &lt;alexander.bluhm@gmx.net&gt;</li> <li>J.R. Mash &lt;jmash.code@gmail.com&gt;</li>
</ul> <h2>COPYRIGHT AND LICENSE</h2>
<p>This software is copyright (c) 2004, 2008 by Matthijs van Duin, all rights reserved; copyright (c) 2014 cPanel Inc., all rights reserved.</p>
<p>This program is free software; you can redistribute it and/or modify it under the same terms as Perl itself.</p>
