---
title: "Locale::Po4a::NewsDebian(3)"
name: "locale-po4a-newsdebian"
section: "3"
letter: "l"
url: "/docs/linux/man/3-locale-po4a-newsdebian/"
description: "Locale::Po4a::NewsDebian – convert NEWS.Debian documents from/to PO files"
---

<p>Locale::Po4a::NewsDebian – convert NEWS.Debian documents from/to PO files</p> <h2>DESCRIPTION</h2>
<p>The po4a (PO for anything) project goal is to ease translations (and more interestingly, the maintenance of translations) using gettext tools on areas where they were not expected like documentation.</p>
<p>Locale::Po4a::NewsDebian is a module to help the translation of the NEWS.Debian files into other [human] languages. Those files are where maintainer are supposed to write the important news about their package.</p> <h2>OPTIONS ACCEPTED BY THIS MODULE</h2>
<p>NONE.</p> <h2>STATUS OF THIS MODULE</h2>
<p>Not tested.</p>
<p>A finer split of the entries may be preferable (search for /^ */, for example), but this version is more robust and NEWS.Debian entries are not supposed to change that often.</p> <h2>AUTHORS</h2>
<p>This module is loosely inspired from /usr/lib/dpkg/parsechangelog/debian, which is:</p>

<pre> Copyright © 1996 Ian Jackson.  This is free software; see the GNU
 General Public License version 2 or later for copying conditions.  There
 is NO warranty.
</pre>
<p>The adaptation for po4a was done by:</p>

<pre> Martin Quinson (mquinson#debian.org)
</pre> <h2>COPYRIGHT AND LICENSE</h2>
<pre> Copyright © 1996 Ian Jackson.
 Copyright © 2005 SPI, Inc.
</pre>
<p>This program is free software; you may redistribute it and/or modify it under the terms of GPL v2.0 or later (see the COPYING file).</p>
