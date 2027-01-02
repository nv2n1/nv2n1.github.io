---
title: "Text::Bidi::Constants(3)"
name: "text-bidi-constants"
section: "3"
letter: "t"
url: "/docs/linux/man/3-text-bidi-constants/"
description: "Text::Bidi::Constants – Constants for Text::Bidi"
---

<p>Text::Bidi::Constants – Constants for Text::Bidi</p> <h2>VERSION</h2>
<p>version 2.18</p> <h2>DESCRIPTION</h2>
<p>This module provides various constants defined by the fribidi library. They can be used with some of the low-level functions in Text::Bidi, such as &quot;get_bidi_types&quot; in Text::Bidi, but are of little interest as far as standard usage is concerned.</p>
<p>Note that, though these are variables, they are read-only.</p>
<ul> <li>Constants of the form <b>FRIBIDI_TYPE_FOO</b> are available as $Text::Bidi::Type::FOO. See <b><a href="/docs/linux/man/3-fribidi_get_bidi_type/">fribidi_get_bidi_type</a></b>(3) for possible constants.</li> <li>Constants of the form <b>FRIBIDI_MASK_FOO</b> are converted to $Text::Bidi::Mask::FOO. See <i>fribidi-bidi-types.h</i> for possible masks and how to use them.</li> <li>Constants of the form <b>FRIBIDI_PAR_FOO</b> are converted to $Text::Bidi::Par::FOO. See <b><a href="/docs/linux/man/3-fribidi_get_par_embedding_levels/">fribidi_get_par_embedding_levels</a></b>(3) for possible constants.</li> <li>Constants of the form <b>FRIBIDI_FLAG_FOO</b> or <b>FRIBIDI_FLAGS_FOO</b> are converted to $Text::Bidi::Flag::FOO or $Text::Bidi::Flag::FOO. See <b><a href="/docs/linux/man/3-fribidi_reorder_line/">fribidi_reorder_line</a></b>(3) and <b><a href="/docs/linux/man/3-fribidi_shape/">fribidi_shape</a></b>(3) for possible constants. As a special case, <b>FRIBIDI_FLAGS_ARABIC</b> is also available as $Text::Bidi::Flag::ARABIC</li> <li>Constants of the form <b>FRIBIDI_JOINING_TYPE_FOO</b> are converted to $Text::Bidi::Joining::FOO. See <b><a href="/docs/linux/man/3-fribidi_get_joining_type/">fribidi_get_joining_type</a></b>(3) for possible constants.</li> <li>Constants of the form <b>FRIBIDI_CHAR_FOO</b> are converted to the character they represent, and assigned to $Text::Bidi::Char::FOO. See <i>fribidi-unicode.h</i> for possible constants.</li>
</ul> <h2>SEE ALSO</h2>
<p>Text::Bidi</p> <h2>AUTHOR</h2>
<p>Moshe Kamensky &lt;kamensky@cpan.org&gt;</p> <h2>COPYRIGHT AND LICENSE</h2>
<p>This software is copyright (c) 2015 by Moshe Kamensky.</p>
<p>This is free software; you can redistribute it and/or modify it under the same terms as the Perl 5 programming language system itself.</p>
