---
title: "Debian::Control::Stanza::Source(3)"
name: "debian-control-stanza-source"
section: "3"
letter: "d"
url: "/docs/linux/man/3-debian-control-stanza-source/"
description: "Debian::Control::Stanza::Source – source stanza of Debian source package control file"
---

<p>Debian::Control::Stanza::Source – source stanza of Debian source package control file</p> <h2>SYNOPSIS</h2>
<pre><code>    my $src = Debian::Control::Stanza::Source-&gt;new(\%data);
    print $src;                         # auto-stringification
    print $src-&gt;Build_Depends;          # Debian::Dependencies object</code></pre><h2>DESCRIPTION</h2>
<p>Debian::Control::Stanza::Source can be used for representation and manipulation of &quot;Source:&quot; stanza of Debian source package control files in an object-oriented way. Converts itself to a textual representation in string context.</p> <h2>FIELDS</h2>
<p>The supported fields for source stanzas are listed below. For more information about each field's meaning, consult the section named &quot;Source package control files -- debian/control&quot; of the Debian Policy Manual at &lt;https://www.debian.org/doc/debian-policy/&gt;</p>
<p>Note that real control fields may contain dashes in their names. These are replaced with underscores.</p>
<dl> 
<dt>Source</dt> 
 
<dt>Section</dt> 
 
<dt>Priority</dt> 
 
<dt>Maintainer</dt> 
 
<dt>Uploaders</dt> 
 
<dt>DM_Upload_Allowed</dt> 
 
<dt>Build_Conflicts</dt> 
 
<dt>Build_Conflicts_Indep</dt> 
 
<dt>Build_Conflicts_Arch</dt> 
 
<dt>Build_Depends</dt> 
 
<dt>Build_Depends_Indep</dt> 
 
<dt>Build_Depends_Arch</dt> 
 
<dt>Standards_Version</dt> 
 
<dt>Vcs_Browser</dt> 
 
<dt>Vcs_Arch</dt> 
 
<dt>Vcs_Bzr</dt> 
 
<dt>Vcs_Cvs</dt> 
 
<dt>Vcs_Darcs</dt> 
 
<dt>Vcs_Git</dt> 
 
<dt>Vcs_Hg</dt> 
 
<dt>Vcs_Mtn</dt> 
 
<dt>Vcs_Svn</dt> 
 
<dt>Homepage</dt> 
 
<dt>Testsuite</dt> 
 
<dt>Rules_Requires_Root</dt> 

</dl>
<p>All Build_... fields are converted into objects of Debian::Dependencies class upon construction.</p> <h2>CONSTRUCTOR</h2>
<dl> 
<dt>new</dt> 
 
<dt>new( { field =&gt; value, ... } )</dt> 
<dd>Creates a new Debian::Control::Stanza::Source object and optionally initializes it with the supplied data.</dd>
</dl> <h2>SEE ALSO</h2>
<p>Debian::Control::Stanza::Source inherits most of its functionality from Debian::Control::Stanza</p> <h2>COPYRIGHT &amp; LICENSE</h2>
<p>Copyright (C) 2009 Damyan Ivanov dmn@debian.org</p>
<p>This program is free software; you can redistribute it and/or modify it under the terms of the GNU General Public License version 2 as published by the Free Software Foundation.</p>
<p>This program is distributed in the hope that it will be useful, but WITHOUT ANY WARRANTY; without even the implied warranty of MERCHANTABILITY or FITNESS FOR A PARTICULAR PURPOSE.</p>
