---
title: "Aspect::Hook(3)"
name: "aspect-hook"
section: "3"
letter: "a"
url: "/docs/linux/man/3-aspect-hook/"
description: "Aspect::Hook – Holding area for internal generated code"
---

<p>Aspect::Hook – Holding area for internal generated code</p> <h2>DESCRIPTION</h2>
<p>During the weaving process Aspect needs do a large amount of code generation and it is important that this generated code is kept away from the target packages to prevent accidental collisions and other pollution.</p>
<p>To prevent this, all of the generated code is produced in a dedicated and isolated namespace.</p>
<p><b>Aspect::Hook</b> is the namespace in which this happens. Beyond this purpose, this class services no other purpose.</p> <h2>AUTHORS</h2>
<p>Adam Kennedy &lt;adamk@cpan.org&gt;</p>
<p>Marcel Grünauer &lt;marcel@cpan.org&gt;</p>
<p>Ran Eilam &lt;eilara@cpan.org&gt;</p> <h2>COPYRIGHT</h2>
<p>Copyright 2001 by Marcel Grünauer</p>
<p>Some parts copyright 2009 - 2013 Adam Kennedy.</p>
<p>This library is free software; you can redistribute it and/or modify it under the same terms as Perl itself.</p>
