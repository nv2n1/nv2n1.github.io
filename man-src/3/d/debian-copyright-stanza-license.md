---
title: "Debian::Copyright::Stanza::License(3)"
name: "debian-copyright-stanza-license"
section: "3"
letter: "d"
url: "/docs/linux/man/3-debian-copyright-stanza-license/"
description: "Debian::Copyright::Stanza::License – License stanza of Debian copyright file"
---

<p>Debian::Copyright::Stanza::License – License stanza of Debian copyright file</p> <h2>VERSION</h2>
<p>This document describes Debian::Copyright::Stanza::License version 0.2 .</p> <h2>SYNOPSIS</h2>
<pre><code>    my $copy = Debian::Copyright::Stanza::License-&gt;new(\%data);
    print $copy;                         # auto-stringification</code></pre><h2>DESCRIPTION</h2>
<p>Debian::Copyright::Stanza::License can be used for representation and manipulation of a &quot;License:&quot; stanza of Debian copyright files in an object-oriented way. Converts itself to a textual representation in string context.</p> <h2>FIELDS</h2>
<p>The supported fields for License stanzas are listed below.</p>
<p>Note that real copyright fields may contain dashes in their names. These are replaced with underscores.</p>
<dl> 
<dt>License</dt> 
 
<dt>Comment</dt> 

</dl> <h2>CONSTRUCTOR</h2>
<dl> 
<dt>new</dt> 
 
<dt>new( { field =&gt; value, ... } )</dt> 
<dd>Creates a new Debian::Copyright::Stanza::License object and optionally initialises it with the supplied data.</dd>
</dl> <h2>SEE ALSO</h2>
<p>Debian::Copyright::Stanza::License inherits most of its functionality from Debian::Copyright::Stanza</p> <h2>COPYRIGHT &amp; LICENSE</h2>
<p>Copyright (C) 2011-12 Nicholas Bamber nicholas@periapt.co.uk</p>
<p>This module is substantially based upon Debian::Control::Stanza::Source. Copyright (C) 2009 Damyan Ivanov dmn@debian.org</p>
<p>This program is free software; you can redistribute it and/or modify it under the terms of the GNU General Public License version 2 as published by the Free Software Foundation.</p>
<p>This program is distributed in the hope that it will be useful, but WITHOUT ANY WARRANTY; without even the implied warranty of MERCHANTABILITY or FITNESS FOR A PARTICULAR PURPOSE.</p>
