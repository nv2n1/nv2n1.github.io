---
title: "Graphics::Primitive::Border(3)"
name: "graphics-primitive-border"
section: "3"
letter: "g"
url: "/docs/linux/man/3-graphics-primitive-border/"
description: "Graphics::Primitive::Border – Line around components"
---

<p>Graphics::Primitive::Border – Line around components</p> <h2>DESCRIPTION</h2>
<p>Graphics::Primitive::Border describes the border to be rendered around a component.</p> <h2>SYNOPSIS</h2>
<pre><code>  use Graphics::Primitive::Border;
  my $border = Graphics::Primitive::Border-&gt;new;</code></pre><h2>METHODS</h2> <h3>new</h3>
<p>Creates a new Graphics::Primitiver::Border. Borders are composed of 4 brushes, one for each of the 4 sides. See the documentation for Graphics::Primitive::Brush for more information. Note that you can provide a &quot;width&quot; and &quot;color&quot; argument to the constructor and it will create brushes of that width for each side.</p> <h3>bottom</h3>
<p>The brush representing the bottom border.</p> <h3>clone</h3>
<p>Close this border.</p> <h3>color</h3>
<p>Set the Color on all 4 borders to the one supplied. Shortcut for setting it with each side.</p> <h3>dash_pattern</h3>
<p>Set the dash pattern on all 4 borders to the one supplied. Shortcut for setting it with each side.</p> <h3>equal_to ($other)</h3>
<p>Returns 1 if this border is equal to the one provided, else returns 0.</p> <h3>homogeneous</h3>
<p>Returns 1 if all of this border's sides are the same. Allows for driver optimizations.</p> <h3>left</h3>
<p>The brush representing the left border.</p> <h3>not_equal_to</h3>
<p>Opposite of &quot;equal_to&quot;.</p> <h3>right</h3>
<p>The brush representing the right border.</p> <h3>top</h3>
<p>The brush representing the top border.</p> <h3>width</h3>
<p>Set the width on all 4 borders to the one supplied. Shortcut for setting it with each side.</p> <h2>AUTHOR</h2>
<p>Cory Watson, &quot;&lt;gphat@cpan.org&gt;&quot;</p> <h2>COPYRIGHT &amp; LICENSE</h2>
<p>Copyright 2008-2010 by Cory G Watson.</p>
<p>This program is free software; you can redistribute it and/or modify it under the same terms as Perl itself.</p>
