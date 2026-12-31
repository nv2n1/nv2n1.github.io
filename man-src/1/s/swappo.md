---

title: "swappo(1)"
name: "swappo"
section: "1"
letter: "s"
url: "/docs/linux/man/1-swappo/"
description: "swappo – swap msgid and msgstr fields in a PO file"
---

<p>swappo – swap msgid and msgstr fields in a PO file</p> <h2>SYNOPSIS</h2>
<pre><code>swappo [filename.po]</code></pre><h2>DESCRIPTION</h2>
<p><b>swappo</b> reads the given PO-file and swaps the msgid and msgstr fields for every message. The result is a new PO-file that translates in the opposite direction. For example, if PO-file translates from English to French, the new PO-file will translate from French to English.</p>
<p>The new PO-file will be written to standard output. The old PO-file will remain untouched.</p>
<p>This utility is part of the KDE Software Development Kit</p> <h2>SEE ALSO</h2>
<p><a href="/docs/linux/man/1-po2xml/">po2xml</a>(1), <a href="/docs/linux/man/1-split2po/">split2po</a>(1), <a href="/docs/linux/man/1-xml2pot/">xml2pot</a>(1)</p> <h2>AUTHORS</h2>
<p>The PO-XML tools were written by Stephan Kulow &lt;coolo@kde.org&gt;</p>
<p>This manual page was prepared by Ben Burton&lt;bab@debian.org&gt;</p> <h2>AUTHOR</h2>
<p><b>Ben Burton</b> &lt;bab@debian.org&gt;</p>
<p>Author.</p>
