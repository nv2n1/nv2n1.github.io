---
title: "Color::Palette::Types(3)"
name: "color-palette-types"
section: "3"
letter: "c"
url: "/docs/linux/man/3-color-palette-types/"
description: "Color::Palette::Types – type constraints for use with Color::Palette"
---

<p>Color::Palette::Types – type constraints for use with Color::Palette</p> <h2>VERSION</h2>
<p>version 0.100004</p> <h2>PERL VERSION</h2>
<p>This library should run on perls released even a long time ago. It should work on any version of perl released in the last five years.</p>
<p>Although it may work on older versions of perl, no guarantee is made that the minimum required version will not be increased. The version may be increased for any reason, and there is no promise that patches will be accepted to lower the minimum required perl.</p> <h2>BEAR WITH ME</h2>
<p>I'm not yet sure how best to document a type library.</p> <h2>TYPES</h2>
<p>The following types are defined:</p>

<pre>  Color     - a Graphics::Color object
  Palette   - a Color::Palette::Color object
  ColorName - a valid color name: /\A[a-z][-a-z0-9]*\z/i
  ColorDict - a hash mapping ColorName to Color
  RecursiveColorDict - a hash mapping ColorName to (Color | ColorName)
  HexColorStr - a string like #000 or #ababab
  ArrayRGB    - an ArrayRef of three Bytes
  Byte        - and Int from 0 to 255
</pre>
<p>Colors can be coerced from ArrayRGB or HexColorStr, and dicts of colors try to coerce, too.</p> <h2>AUTHOR</h2>
<p>Ricardo SIGNES &lt;cpan@semiotic.systems&gt;</p> <h2>COPYRIGHT AND LICENSE</h2>
<p>This software is copyright (c) 2022 by Ricardo SIGNES.</p>
<p>This is free software; you can redistribute it and/or modify it under the same terms as the Perl 5 programming language system itself.</p>
