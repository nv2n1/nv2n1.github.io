---
title: "Locale::Po4a::Docbook(3)"
name: "locale-po4a-docbook"
section: "3"
letter: "l"
url: "/docs/linux/man/3-locale-po4a-docbook/"
description: "Locale::Po4a::Docbook – convert DocBook XML documents from/to PO files"
---

<p>Locale::Po4a::Docbook – convert DocBook XML documents from/to PO files</p> <h2>DESCRIPTION</h2>
<p>The po4a (PO for anything) project goal is to ease translations (and more interestingly, the maintenance of translations) using gettext tools on areas where they were not expected like documentation.</p>
<p>Locale::Po4a::Docbook is a module to help the translation of DocBook XML documents into other [human] languages.</p> <h2>STATUS OF THIS MODULE</h2>
<p>This module is fully functional, as it relies in the Locale::Po4a::Xml module. This only defines the translatable tags and attributes.</p>
<p>The only known issue is that it doesn't handle entities yet, and this includes the file inclusion entities, but you can translate most of those files alone (except the typical entities files), and it's usually better to maintain them separated.</p> <h2>OVERRIDE THE DEFAULT BEHAVIOR WITH COMMAND LINE OPTIONS</h2>
<p>The default behavior of system provided modules is set to be on the safe side.</p>
<p>For example, the default of <b>&lt;author&gt;</b> tag is aiming it to appear under <b>&lt;para&gt;</b>. But you may be using it only under <b>&lt;bookinfo&gt;</b>. For this case, you may want to translate it independently for each author.</p>
<p>If you don't like the default behavior of the xml module and its derivative modules, you can provide command line options to change their behavior. For example, you can add the following to the po4a configuration file:</p>

<pre>  opt:&quot;-k 0 -o nodefault=\&quot;&lt;bookinfo&gt; &lt;author&gt;\&quot; \
            -o break=\&quot;&lt;bookinfo&gt; &lt;author&gt;\&quot; \
            -o untranslated=\&quot;&lt;bookinfo&gt;\&quot; \
            -o translated=\&quot;&lt;author&gt;\&quot;&quot;
</pre>
<p>This overrides the default behavior for <b>&lt;bookinfo&gt;</b> and <b>&lt;author&gt;</b>, set <b>&lt;bookinfo&gt;</b> and <b>&lt;author&gt;</b> to break input data stream on these tags, set <b>&lt;bookinfo&gt;</b> not to translate its tagged content, and set <b>&lt;author&gt;</b> to translate its tagged content.</p> <h2>SEE ALSO</h2>
<p><b>Locale::Po4a::TransTractor</b>(3pm), <b>Locale::Po4a::Xml</b>(3pm), <b><a href="/docs/linux/man/7-po4a/">po4a</a></b>(7)</p> <h2>AUTHORS</h2>
<pre> Jordi Vilalta &lt;jvprat@gmail.com&gt;
</pre> <h2>COPYRIGHT AND LICENSE</h2>
<pre> Copyright © 2004 Jordi Vilalta  &lt;jvprat@gmail.com&gt;
 Copyright © 2007-2009 Nicolas François &lt;nicolas.francois@centraliens.net&gt;
</pre>
<p>This program is free software; you may redistribute it and/or modify it under the terms of GPL v2.0 or later (see the COPYING file).</p>
