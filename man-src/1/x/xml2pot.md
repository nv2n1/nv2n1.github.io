---

title: "xml2pot(1)"
name: "xml2pot"
section: "1"
letter: "x"
url: "/docs/linux/man/1-xml2pot/"
description: "xml2pot – Creates a PO template file from a DocBook XML file."
---

<p>xml2pot – Creates a PO template file from a DocBook XML file.</p> <h2>SYNOPSIS</h2>
<pre><code>xml2pot [original-XML]</code></pre><h2>DESCRIPTION</h2>
<p><b>xml2pot</b> is a command-line tool that produces a gettext message template file from the DocBook XML file original-XML. The template file is sent to standard output.</p>
<p>The resulting template file can be used to create gettext message files (PO-files) for a variety of languages. These can then be used in conjunction with <b><a href="/docs/linux/man/1-po2xml/">po2xml</a></b>(1) to translate the original XML file into these other languages.</p>
<p>This utility is part of the KDE Software Development Kit.</p> <h2>SEE ALSO</h2>
<p><a href="/docs/linux/man/1-po2xml/">po2xml</a>(1), <a href="/docs/linux/man/1-split2po/">split2po</a>(1), <a href="/docs/linux/man/1-swappo/">swappo</a>(1)</p> <h2>AUTHORS</h2>
<p>The PO XML tools were written by Stephan Kulow &lt;coolo@kde.org&gt;</p>
<p>This manual page was prepared by Ben Burton&lt;bab@debian.org&gt;</p> <h2>AUTHOR</h2>
<p><b>Ben Burton</b> &lt;bab@debian.org&gt;</p>
<p>Author.</p>
