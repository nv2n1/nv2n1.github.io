---
title: "Locale::Po4a::Dia(3)"
name: "locale-po4a-dia"
section: "3"
letter: "l"
url: "/docs/linux/man/3-locale-po4a-dia/"
description: "Locale::Po4a::Dia – convert uncompressed Dia diagrams from/to PO files"
---

<p>Locale::Po4a::Dia – convert uncompressed Dia diagrams from/to PO files</p> <h2>DESCRIPTION</h2>
<p>The po4a (PO for anything) project goal is to ease translations (and more interestingly, the maintenance of translations) using gettext tools on areas where they were not expected like documentation.</p>
<p>Locale::Po4a::Dia is a module to help the translation of diagrams in the uncompressed Dia format into other [human] languages.</p>
<p>You can get Dia (the graphical editor for these diagrams) from: <br/> http://www.gnome.org/projects/dia/</p> <h2>TRANSLATING WITH PO4A::DIA</h2>
<p>This module only translates uncompressed Dia diagrams. You can save your uncompressed diagrams with Dia itself, unchecking the &quot;Compress diagram files&quot; at the &quot;Save Diagram&quot; dialog.</p>
<p>Another way is to uncompress the dia files from command line with: <br/> gunzip &lt; original.dia &gt; uncompressed.dia</p> <h2>STATUS OF THIS MODULE</h2>
<p>This module is fully functional, as it relies in the Locale::Po4a::Xml module. This only defines the translatable tags (&lt;dia:string&gt;), and filters the internal strings (the content of the &lt;dia:diagramdata&gt; tag), not interesting for translation.</p> <h2>SEE ALSO</h2>
<p><b>Locale::Po4a::TransTractor</b>(3pm), <b>Locale::Po4a::Xml</b>(3pm), <b><a href="/docs/linux/man/7-po4a/">po4a</a></b>(7)</p> <h2>AUTHORS</h2>
<pre> Jordi Vilalta &lt;jvprat@gmail.com&gt;
</pre> <h2>COPYRIGHT AND LICENSE</h2>
<p>Copyright © 2004 Jordi Vilalta &lt;jvprat@gmail.com&gt;</p>
<p>This program is free software; you may redistribute it and/or modify it under the terms of GPL v2.0 or later (see the COPYING file).</p>
