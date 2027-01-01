---
title: "Locale::Po4a::Xhtml(3)"
name: "locale-po4a-xhtml"
section: "3"
letter: "l"
url: "/docs/linux/man/3-locale-po4a-xhtml/"
description: "Locale::Po4a::Xhtml – convert XHTML documents from/to PO files"
---

<p>Locale::Po4a::Xhtml – convert XHTML documents from/to PO files</p> <h2>DESCRIPTION</h2>
<p>The po4a (PO for anything) project goal is to ease translations (and more interestingly, the maintenance of translations) using gettext tools on areas where they were not expected like documentation.</p>
<p>Locale::Po4a::Xhtml is a module to help the translation of XHTML documents into other [human] languages.</p> <h2>OPTIONS ACCEPTED BY THIS MODULE</h2>
<p>These are this module's particular options:</p>
<dl> 
<dt><b>includessi</b>[<b>=</b><i>rootpath</i>]</dt> 
<dd>Include files specified by an include SSI (Server Side Includes) element (e.g. &lt;!--#include virtual=&quot;/foo/bar.html&quot; --&gt;). <p><b>Note:</b> You should use it only for static files.</p> <p>An additional <i>rootpath</i> parameter can be specified. It specifies the root path to find files included by a <b>virtual</b> attribute.</p> </dd>
</dl> <h2>STATUS OF THIS MODULE</h2>
<p>This module is fully functional, as it relies in the Locale::Po4a::Xml module. This only defines the translatable tags and attributes.</p>
<p>&quot;It works for me&quot;, which means I use it successfully on my personal Web site. However, YMMV: please let me know if something doesn't work for you.</p> <h2>SEE ALSO</h2>
<p><b>Locale::Po4a::TransTractor</b>(3pm), <b>Locale::Po4a::Xml</b>(3pm), <b><a href="/docs/linux/man/7-po4a/">po4a</a></b>(7)</p> <h2>AUTHORS</h2>
<pre> Yves Rütschlé &lt;po4a@rutschle.net&gt;
 Nicolas François &lt;nicolas.francois@centraliens.net&gt;
</pre> <h2>COPYRIGHT AND LICENSE</h2>
<pre> Copyright © 2004 Yves Rütschlé &lt;po4a@rutschle.net&gt;
 Copyright © 2007-2008 Nicolas François &lt;nicolas.francois@centraliens.net&gt;
</pre>
<p>This program is free software; you may redistribute it and/or modify it under the terms of GPL v2.0 or later (see the COPYING file).</p>
