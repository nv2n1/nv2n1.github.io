---
title: "Locale::Po4a::Guide(3)"
name: "locale-po4a-guide"
section: "3"
letter: "l"
url: "/docs/linux/man/3-locale-po4a-guide/"
description: "Locale::Po4a::Guide – convert Guide XML documents from/to PO files"
---

<p>Locale::Po4a::Guide – convert Guide XML documents from/to PO files</p> <h2>DESCRIPTION</h2>
<p>The po4a (PO for anything) project goal is to ease translations (and more interestingly, the maintenance of translations) using gettext tools on areas where they were not expected like documentation.</p>
<p>Locale::Po4a::Guide is a module to help in the translation of the Gentoo Linux documentation in the Guide XML format into other [human] languages.</p>
<p>This format is documented here: http://www.gentoo.org/doc/en/xml-guide.xml</p> <h2>STATUS OF THIS MODULE</h2>
<p>This module is fully functional, as it relies in the Locale::Po4a::Xml module. This only defines the translatable tags and attributes.</p>
<p>The only known issue is that it doesn't include files with the &lt;include href=&quot;...&quot;&gt; tag, but you can translate all those files alone, and it's usually better to have them separated.</p> <h2>SEE ALSO</h2>
<p><b>Locale::Po4a::TransTractor</b>(3pm), <b>Locale::Po4a::Xml</b>(3pm), <b><a href="/docs/linux/man/7-po4a/">po4a</a></b>(7)</p> <h2>AUTHORS</h2>
<pre> Jordi Vilalta &lt;jvprat@gmail.com&gt;
</pre> <h2>COPYRIGHT AND LICENSE</h2>
<p>Copyright © 2004 Jordi Vilalta &lt;jvprat@gmail.com&gt;</p>
<p>This program is free software; you may redistribute it and/or modify it under the terms of GPL v2.0 or later (see the COPYING file).</p>
