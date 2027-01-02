---
title: "Graphics::Primitive::Aligned(3)"
name: "graphics-primitive-aligned"
section: "3"
letter: "g"
url: "/docs/linux/man/3-graphics-primitive-aligned/"
description: "Graphics::Primitive::Aligned – Role for components that care about alignment."
---

<p>Graphics::Primitive::Aligned – Role for components that care about alignment.</p> <h2>SYNOPSIS</h2>
<p>Some components (or things that use components) require a bit more information than origin and width/height. The alignment role allows a component to specify it's horizontal and vertical alignment.</p><pre><code>    package My::Component;
    
    extends 'Graphics::Primitive::Component';
    
    with 'Graphics::Primitive::Aligned';
    
    1;</code></pre><h2>METHODS</h2> <h3>horizontal_alignment</h3>
<p>Horizontal alignment value. Valid values are 'center', 'left' and 'right'.</p> <h3>vertical_alignment</h3>
<p>Vertical alignment value. Valid values are 'bottom', 'center' and 'top'.</p> <h2>AUTHOR</h2>
<p>Cory Watson, &quot;&lt;gphat@cpan.org&gt;&quot;</p> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/1-perl/">perl</a></b>(1)</p> <h2>COPYRIGHT &amp; LICENSE</h2>
<p>Copyright 2008-2010 by Cory G Watson.</p>
<p>This program is free software; you can redistribute it and/or modify it under the same terms as Perl itself.</p>
