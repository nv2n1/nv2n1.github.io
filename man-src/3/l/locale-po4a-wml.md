---
title: "Locale::Po4a::Wml(3)"
name: "locale-po4a-wml"
section: "3"
letter: "l"
url: "/docs/linux/man/3-locale-po4a-wml/"
description: "Locale::Po4a::Wml – convert WML (web markup language) documents from/to PO files"
---

<p>Locale::Po4a::Wml – convert WML (web markup language) documents from/to PO files</p> <h2>DESCRIPTION</h2>
<p>The po4a (PO for anything) project goal is to ease translations (and more interestingly, the maintenance of translations) using gettext tools on areas where they were not expected like documentation.</p>
<p>Locale::Po4a::Wml is a module to help the translation of WML documents into other [human] languages. Do not mixup the WML we are speaking about here (web markup language) and the WAP crap used on cell phones.</p>
<p>Please note that this module relies upon the Locale::Po4a::Xhtml module, which also relies upon the Locale::Po4a::Xml module. This means that all tags for web page expressions are assumed to be written in the XHTML syntax.</p> <h2>OPTIONS ACCEPTED BY THIS MODULE</h2>
<p>NONE.</p> <h2>STATUS OF THIS MODULE</h2>
<p>This module works for some simple documents, but is still young. Currently, the biggest issue of the module is probably that it cannot handle documents that contain non-XML inline tags such as &lt;email &quot;foo@example.org&quot;&gt;, which are often defined in the WML. Improvements will be added in the future releases.</p> <h2>AUTHORS</h2>
<pre> Martin Quinson (mquinson#debian.org)
 Noriada Kobayashi &lt;nori1@dolphin.c.u-tokyo.ac.jp&gt;
</pre> <h2>COPYRIGHT AND LICENSE</h2>
<pre> Copyright © 2005 SPI, Inc.
</pre>
<p>This program is free software; you may redistribute it and/or modify it under the terms of GPL v2.0 or later (see the COPYING file).</p>
