---
title: "Debian::Control::Stanza::Binary(3)"
name: "debian-control-stanza-binary"
section: "3"
letter: "d"
url: "/docs/linux/man/3-debian-control-stanza-binary/"
description: "Debian::Control::Stanza::Binary – binary stanza of Debian source package control file"
---

<p>Debian::Control::Stanza::Binary – binary stanza of Debian source package control file</p> <h2>SYNOPSIS</h2>
<pre><code>    my $bin = Debian::Control::Stanza::Binary-&gt;new(\%data);
    print $bin;                         # auto-stringification
    print $bin-&gt;Depends;                # Debian::Dependencies object</code></pre><h2>DESCRIPTION</h2>
<p>Debian::Control::Stanza::Binary can be used for representation and manipulation of &quot;Package:&quot; stanza of Debian source package control files in an object-oriented way. Converts itself to a textual representation in string context.</p> <h2>FIELDS</h2>
<p>The supported fields for binary stanzas are listed below. For more information about each field's meaning, consult the section named &quot;Source package control files -- debian/control&quot; of the Debian Policy Manual at &lt;https://www.debian.org/doc/debian-policy/&gt;</p>
<p>Note that real control fields may contain dashes in their names. These are replaced with underscores.</p>
<dl> 
<dt>Package</dt> 
 
<dt>Architecture</dt> 
 
<dt>Section</dt> 
 
<dt>Priority</dt> 
 
<dt>Essential</dt> 
 
<dt>Depends</dt> 
 
<dt>Recommends</dt> 
 
<dt>Suggests</dt> 
 
<dt>Enhances</dt> 
 
<dt>Replaces</dt> 
 
<dt>Pre_Depends</dt> 
 
<dt>Conflicts</dt> 
 
<dt>Breaks</dt> 
 
<dt>Provides</dt> 
 
<dt>Built_Using</dt> 
 
<dt>Multi_Arch</dt> 
 
<dt>Description</dt> 
 
<dt>Package_Type</dt> 
 
<dt>Build_Profiles</dt> 

</dl>
<p>&quot;Depends&quot;, &quot;Conflicts&quot; &quot;Breaks&quot;, &quot;Recommends&quot;, &quot;Suggests&quot;, &quot;Enhances&quot;, &quot;Replaces&quot;, and &quot;Pre_Depends&quot; fields are converted to objects of Debian::Dependencies class upon construction.</p>
<p>Two more accessor methods are provided for easier handling of package's short and long description.</p>
<dl> 
<dt>short_description</dt> 
 
<dt>long_description</dt> 

</dl>
<p>Setting them transparently modifies <i>Description</i>. Note that the value of <i>long_description</i> is &quot;unmangled&quot;, that is without leading spaces, and empty lines are empty. <i>Description</i> on the other hand is just as it looks in a regular debian/control file - the long part is indented with a single space and empty lines are replaced with dots.</p> <h2>CONSTRUCTOR</h2>
<dl> 
<dt>new</dt> 
 
<dt>new( { field =&gt; value, ... } )</dt> 
<dd>Creates a new Debian::Control::Stanza::Binary object and optionally initializes it with the supplied data.</dd>
</dl> <h2>SEE ALSO</h2>
<p>Debian::Control::Stanza::Source inherits most of its functionality from Debian::Control::Stanza</p> <h2>COPYRIGHT &amp; LICENSE</h2>
<p>Copyright (C) 2009, 2010 Damyan Ivanov dmn@debian.org</p>
<p>This program is free software; you can redistribute it and/or modify it under the terms of the GNU General Public License version 2 as published by the Free Software Foundation.</p>
<p>This program is distributed in the hope that it will be useful, but WITHOUT ANY WARRANTY; without even the implied warranty of MERCHANTABILITY or FITNESS FOR A PARTICULAR PURPOSE.</p>
