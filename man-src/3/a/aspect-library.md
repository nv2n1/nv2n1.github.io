---
title: "Aspect::Library(3)"
name: "aspect-library"
section: "3"
letter: "a"
url: "/docs/linux/man/3-aspect-library/"
description: "Aspect::Library – Base class for all reusable aspects"
---

<p>Aspect::Library – Base class for all reusable aspects</p> <h2>DESCRIPTION</h2>
<p><b>Aspect::Library</b> provides a base class for all reusable aspects, regardless of implementation.</p>
<p>It was created as part of the Aspect namespace reorganisation. It provides no functionality, and only acts as a method for identifying Aspect libraries.</p>
<p>The original first generation of libraries are implemented via the Aspect::Modular class and are deeply tied to it. For the second generation API this lower level base class is provided to provide a mechanism for identifying all reusable library aspects, from either the Aspect::Modular API or independently.</p> <h2>AUTHORS</h2>
<p>Adam Kennedy &lt;adamk@cpan.org&gt;</p> <h2>COPYRIGHT</h2>
<p>Copyright 2009 - 2013 Adam Kennedy.</p>
<p>This library is free software; you can redistribute it and/or modify it under the same terms as Perl itself.</p>
