---
title: "Debian::Copyright::Stanza::Files(3)"
name: "debian-copyright-stanza-files"
section: "3"
letter: "d"
url: "/docs/linux/man/3-debian-copyright-stanza-files/"
description: "Debian::Copyright::Stanza::Files – Files stanza of Debian copyright file"
---

<p>Debian::Copyright::Stanza::Files – Files stanza of Debian copyright file</p> <h2>VERSION</h2>
<p>This document describes Debian::Copyright::Stanza::Files version 0.2 .</p> <h2>SYNOPSIS</h2>
<pre><code>    my $copy = Debian::Copyright::Stanza::Files-&gt;new(\%data);
    print $copy;                         # auto-stringification</code></pre><h2>DESCRIPTION</h2>
<p>Debian::Copyright::Stanza::Files can be used for representation and manipulation of a &quot;Files:&quot; stanza of Debian copyright files in an object-oriented way. Converts itself to a textual representation in string context.</p> <h2>FIELDS</h2>
<p>The supported fields for Files stanzas are listed below.</p>
<p>Note that real copyright fields may contain dashes in their names. These are replaced with underscores.</p>
<dl> 
<dt>Files</dt> 
 
<dt>License</dt> 
 
<dt>Copyright</dt> 
 
<dt>Comment</dt> 

</dl> <h2>CONSTRUCTOR</h2> <h3>new( { field =&gt; value, ... } )</h3>
<p>Creates a new Debian::Copyright::Stanza::Files object and optionally initialises it with the supplied data.</p> <h2>METHODS</h2> <h3>is_or_separated($field)</h3>
<p>Returns true for the &quot;License&quot; field.</p> <h2>SEE ALSO</h2>
<p>Debian::Copyright::Stanza::Files inherits most of its functionality from Debian::Copyright::Stanza</p> <h2>COPYRIGHT &amp; LICENSE</h2>
<p>Copyright (C) 2011-12 Nicholas Bamber nicholas@periapt.co.uk</p>
<p>This module is substantially based upon Debian::Control::Stanza::Source. Copyright (C) 2009 Damyan Ivanov dmn@debian.org</p>
<p>This program is free software; you can redistribute it and/or modify it under the terms of the GNU General Public License version 2 as published by the Free Software Foundation.</p>
<p>This program is distributed in the hope that it will be useful, but WITHOUT ANY WARRANTY; without even the implied warranty of MERCHANTABILITY or FITNESS FOR A PARTICULAR PURPOSE.</p>
