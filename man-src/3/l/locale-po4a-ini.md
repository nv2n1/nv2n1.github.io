---
title: "Locale::Po4a::Ini(3)"
name: "locale-po4a-ini"
section: "3"
letter: "l"
url: "/docs/linux/man/3-locale-po4a-ini/"
description: "Locale::Po4a::Ini – convert INI files from/to PO files"
---

<p>Locale::Po4a::Ini – convert INI files from/to PO files</p> <h2>DESCRIPTION</h2>
<p>Locale::Po4a::Ini is a module to help the translation of INI files into other [human] languages.</p>
<p>The module searches for lines of the following format and extracts the quoted text:</p>
<p>identificator=&quot;text than can be translated&quot;</p>
<p>NOTE: If the text is not quoted, it will be ignored.</p> <h2>SEE ALSO</h2>
<p><b>Locale::Po4a::TransTractor</b>(3pm), <b><a href="/docs/linux/man/7-po4a/">po4a</a></b>(7)</p> <h2>AUTHORS</h2>
<pre> Razvan Rusu &lt;rrusu@bitdefender.com&gt;
 Costin Stroie &lt;cstroie@bitdefender.com&gt;
</pre> <h2>COPYRIGHT AND LICENSE</h2>
<p>Copyright © 2006 BitDefender</p>
<p>This program is free software; you may redistribute it and/or modify it under the terms of GPL v2.0 or later (see the COPYING file).</p>
