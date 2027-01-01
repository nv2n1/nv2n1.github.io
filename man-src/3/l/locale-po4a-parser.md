---
title: "Locale::Po4a::Parser(3)"
name: "locale-po4a-parser"
section: "3"
letter: "l"
url: "/docs/linux/man/3-locale-po4a-parser/"
description: "Locale::Po4a::SimplePod::Parser – helper module to parse POD"
---

<p>Locale::Po4a::SimplePod::Parser – helper module to parse POD</p> <h2>DESCRIPTION</h2>
<p>This module serves as a helper for Locale::Po4a::SimplePod and is not meant to be used directly by end users, such as translators.</p> <h2>TODO</h2>
<p>Stripping indentation from verbatim blocks could be useful. I'm considering using the &quot;strip_verbatim_indent&quot; function to control this behavior.</p> <h2>SEE ALSO</h2>
<p>This module is based on Pod::Simple::JustPod, which performs an identity transformation from POD <i>to POD</i>. That module is particularly useful for understanding how to serialize parsed POD document events into the POD file format.</p>
<p>For a foundational overview of the library, see Pod::Simple. Additionally, Locale::Po4a::SimplePod utilizes this module within po4a.</p> <h2>AUTHORS</h2>
<pre>  gemmaro &lt;gemmaro.dev@gmail.com&gt;
</pre> <h2>COPYRIGHT AND LICENSE</h2>
<pre>  Copyright (C) 2025 gemmaro &lt;gemmaro.dev@gmail.com&gt;.
</pre>
<p>This program is free software; you may redistribute it and/or modify it under the terms of GPL v2.0 or later (see the COPYING file).</p>
