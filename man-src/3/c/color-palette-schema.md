---
title: "Color::Palette::Schema(3)"
name: "color-palette-schema"
section: "3"
letter: "c"
url: "/docs/linux/man/3-color-palette-schema/"
description: "Color::Palette::Schema – requirements for a palette"
---

<p>Color::Palette::Schema – requirements for a palette</p> <h2>VERSION</h2>
<p>version 0.100004</p> <h2>DESCRIPTION</h2>
<p>Most of this is documented in Color::Palette. Below is just a bit more documentation.</p> <h2>PERL VERSION</h2>
<p>This library should run on perls released even a long time ago. It should work on any version of perl released in the last five years.</p>
<p>Although it may work on older versions of perl, no guarantee is made that the minimum required version will not be increased. The version may be increased for any reason, and there is no promise that patches will be accepted to lower the minimum required perl.</p> <h2>ATTRIBUTES</h2> <h3>required_colors</h3>
<p>This is an arrayref of color names that must be present in any palette checked against this schema.</p> <h2>METHODS</h2> <h3>check</h3>
<pre>  $schema-&gt;check($palette);
</pre>
<p>This method will throw an exception if the given palette doesn't meet the requirements of the schema.</p> <h2>AUTHOR</h2>
<p>Ricardo SIGNES &lt;cpan@semiotic.systems&gt;</p> <h2>COPYRIGHT AND LICENSE</h2>
<p>This software is copyright (c) 2022 by Ricardo SIGNES.</p>
<p>This is free software; you can redistribute it and/or modify it under the same terms as the Perl 5 programming language system itself.</p>
