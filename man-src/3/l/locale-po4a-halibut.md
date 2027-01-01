---
title: "Locale::Po4a::Halibut(3)"
name: "locale-po4a-halibut"
section: "3"
letter: "l"
url: "/docs/linux/man/3-locale-po4a-halibut/"
description: "Locale::Po4a::Halibut – convert Halibut documents and derivates from/to PO files"
---

<p>Locale::Po4a::Halibut – convert Halibut documents and derivates from/to PO files</p> <h2>DESCRIPTION</h2>
<p>The po4a (PO for anything) project goal is to ease translations (and more interestingly, the maintenance of translations) using gettext tools on areas where they were not expected like documentation.</p>
<p>Locale::Po4a::Halibut is a module to help the translation of Halibut documents into other [human] languages.</p>
<p>This module contains the definitions of common Halibut commands and environments.</p> <h2>STATUS OF THIS MODULE</h2>
<p>This module is still beta. Please send feedback and feature requests.</p> <h2>CAVEAT</h2>
<p>Some constructs are badly supported. The known ones are documented below.</p> <h3>Verbatim blocks</h3>
<pre>  \c foo
  \c bar
</pre>
<p>The verbatim block is not considered as a whole. Each line will be translated separately.</p> <h2>SEE ALSO</h2>
<p><b>Locale::Po4a::TeX</b>(3pm), <b>Locale::Po4a::TransTractor</b>(3pm), <b><a href="/docs/linux/man/7-po4a/">po4a</a></b>(7)</p> <h2>AUTHORS</h2>
<pre> Nicolas François &lt;nicolas.francois@centraliens.net&gt;
</pre> <h2>COPYRIGHT AND LICENSE</h2>
<p>Copyright © 2004-2008 Nicolas FRANÇOIS &lt;nicolas.francois@centraliens.net&gt;.</p>
<p>This program is free software; you may redistribute it and/or modify it under the terms of GPL v2.0 or later (see the COPYING file).</p>
