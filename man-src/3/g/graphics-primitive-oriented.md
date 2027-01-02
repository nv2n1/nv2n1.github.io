---
title: "Graphics::Primitive::Oriented(3)"
name: "graphics-primitive-oriented"
section: "3"
letter: "g"
url: "/docs/linux/man/3-graphics-primitive-oriented/"
description: "Graphics::Primitive::Oriented – Role for components that care about orientation."
---

<p>Graphics::Primitive::Oriented – Role for components that care about orientation.</p> <h2>SYNOPSIS</h2>
<p>Some components (or things that use components) require a bit more information than origin and width/height. The orientation role allows a component to specify whether is vertically or horizontally oriented.</p><pre><code>    package My::Component;
    
    extends 'Graphics::Primitive::Component';
    
    with 'Graphics::Primitive::Oriented';
    
    1;</code></pre><h2>METHODS</h2>
<dl> 
<dt><i>is_vertical</i></dt> 
<dd>Returns true if the component is vertically oriented.</dd> 
<dt><i>is_horizontal</i></dt> 
<dd>Returns true if the component is not vertically oriented.</dd> 
<dt><i>orientation</i></dt> 
<dd>The way a component is oriented. Values allowed are 'horizontal' or 'vertical'.</dd>
</dl> <h2>AUTHOR</h2>
<p>Cory Watson, &quot;&lt;gphat@cpan.org&gt;&quot;</p> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/1-perl/">perl</a></b>(1)</p> <h2>COPYRIGHT &amp; LICENSE</h2>
<p>Copyright 2008-2010 by Cory G Watson.</p>
<p>This program is free software; you can redistribute it and/or modify it under the same terms as Perl itself.</p>
