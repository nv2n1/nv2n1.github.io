---
title: "Debian::Control(3)"
name: "debian-control"
section: "3"
letter: "d"
url: "/docs/linux/man/3-debian-control/"
description: "Debian::Control – manage Debian source package control files"
---

<p>Debian::Control – manage Debian source package control files</p> <h2>SYNOPSIS</h2>
<pre><code>    my $c = Debian::Control-&gt;new();         # construct a new
    $c-&gt;read($file);                        # parse debian/control file
    $c-&gt;write($file);                       # write to file
    print $c-&gt;source-&gt;Source;
    print $c-&gt;source-&gt;Build_Depends;        # Debian::Dependencies object
    $c-&gt;binary-&gt;{'libfoo-perl'}-&gt;Description(
        "Foo Perl module\n" .
        " Foo makes this and that"
    );</code></pre><h2>DESCRIPTION</h2>
<p>Debian::Control can be used for representation and manipulation of Debian source package control files in an object-oriented way. It provides easy reading and writing of the <i>debian/control</i> file found in Debian source packages.</p> <h2>FIELDS</h2>
<dl> 
<dt>source</dt> 
<dd>An instance of Debian::Control::Stanza::Source class. Contains the source stanza of the Debian source package control file.</dd> 
<dt>binary</dt> 
<dd>A hash reference with keys being binary package names and values instances of Debian::Control::Stanza::Binary class. Contains the information of the binary package stanzas of Debian source package control file.</dd> 
<dt>binary_tie</dt> 
<dd>A Tie::IxHash object tied to the <b>binary</b> hash.</dd>
</dl> <h2>CONSTRUCTOR</h2>
<dl> 
<dt>new</dt> 
<dd>Constructs a new Debian::Control instance. <p>The &quot;source&quot; field is initialized with an empty instance of Debian::Control::Stanza::Source and &quot;binary&quot; field is initialized with an empty instance of Tie::IxHash.</p> </dd>
</dl> <h2>METHODS</h2>
<dl> 
<dt>read <i>file</i></dt> 
<dd>Parse &quot;control&quot; in debian and populate &quot;source&quot; and &quot;binary&quot; accessors. <p><i>file</i> can be either a file name or a string scalar reference.</p> </dd> 
<dt>write <i>file</i></dt> 
<dd>Writes a debian/control-like file in <i>file</i> with the contents defined in the &quot;source&quot; and &quot;binary&quot; fields. <p><i>file</i> can be either a file name, an opened file handle or a string scalar reference.</p> <p>All dependency lists are sorted before writing.</p> </dd> 
<dt>is_arch_dep</dt> 
<dd>Returns true if the package is architecture-dependent. This is determined by the &quot;Architecture&quot; field of the first binary package. If it equals to &quot;all&quot;, then the package is architecture-independent; otherwise it is architecture-dependent. <p>Returns <i>undef</i> if it is not possible to determine whether the package is architecture-dependent or not. This is the case when there are no binary package stanzas present or the first has no &quot;Archiitecture&quot; field.</p> </dd>
</dl> <h2>SEE ALSO</h2>
<p>Debian::Control::Stanza::Source, Debian::Control::Stanza::Binary, Debian::Control::FromCPAN</p> <h2>COPYRIGHT &amp; LICENSE</h2>
<p>Copyright (C) 2009 Damyan Ivanov dmn@debian.org</p>
<p>This program is free software; you can redistribute it and/or modify it under the terms of the GNU General Public License version 2 as published by the Free Software Foundation.</p>
<p>This program is distributed in the hope that it will be useful, but WITHOUT ANY WARRANTY; without even the implied warranty of MERCHANTABILITY or FITNESS FOR A PARTICULAR PURPOSE.</p>
