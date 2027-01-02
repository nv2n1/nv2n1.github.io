---
title: "MouseX::StrictConstructor(3)"
name: "mousex-strictconstructor"
section: "3"
letter: "m"
url: "/docs/linux/man/3-mousex-strictconstructor/"
description: "MouseX::StrictConstructor – Make your object constructors blow up on unknown attributes"
---

<p>MouseX::StrictConstructor – Make your object constructors blow up on unknown attributes</p> <h2>SYNOPSIS</h2>
<pre><code>  use Mouse;
  use MouseX::StrictConstructor;</code></pre><h2>DESCRIPTION</h2>
<p>Simply loading this module makes your constructors &quot;strict&quot;. If your constructor is called with an attribute argument that your class does not declare, then it dies. This is a great way to catch small typos.</p> <h2>BUGS</h2>
<p>All complex software has bugs lurking in it, and this module is no exception. If you find a bug please either email me, or add the bug to cpan-RT.</p> <h2>SEE ALSO</h2>
<p>Mouse</p>
<p>Moose</p>
<p>MooseX::StrictConstructor</p> <h2>AUTHOR</h2>
<p>Fuji, Goro (gfx) &lt;gfuji(at)cpan.org&gt;</p> <h2>COPYRIGHT AND LICENSE</h2>
<p>Copyright (c) 2010, Fuji, Goro (gfx). All rights reserved.</p>
<p>This library is free software; you can redistribute it and/or modify it under the same terms as Perl itself.</p>
