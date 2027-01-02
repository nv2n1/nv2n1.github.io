---
title: "Debian::Copyright(3)"
name: "debian-copyright"
section: "3"
letter: "d"
url: "/docs/linux/man/3-debian-copyright/"
description: "Debian::Copyright – manage Debian copyright files"
---

<p>Debian::Copyright – manage Debian copyright files</p> <h2>VERSION</h2>
<p>This document describes Debian::Copyright version 0.2 .</p> <h2>SYNOPSIS</h2>
<pre><code>    my $c = Debian::Copyright-&gt;new();       # construct a new
    $c-&gt;read($file1);                       # parse debian copyright file
    $c-&gt;read($file2);                       # parse a second
    $c-&gt;write($ofile);                      # write to file</code></pre><h2>DESCRIPTION</h2>
<p>Debian::Copyright can be used for the representation, manipulation and merging of Debian copyright files in an object-oriented way. It provides easy reading and writing of the <i>debian/copyright</i> file found in Debian source packages. Debian has recently started standardising its copyright files around the machine-readable &quot;Format: http://www.debian.org/doc/packaging-manuals/copyright-format/1.0/&quot; in DEP-5 format.</p> <h3>note on terminology</h3>
<p>The term &quot;Stanza&quot; derives from the dh-make-perl &lt;http://packages.debian.org/sid/dh-make-perl&gt; tool. The official term would now be &quot;Paragraph&quot;. For the purposes of discussing the DEP-5 format the terms are used interchangeably in this documentation.</p> <h2>FIELDS</h2> <h3>header</h3>
<p>An instance of Debian::Copyright::Stanza::Header class. Contains the the first stanza of the copyright file. If multiple files were parsed only the first will be retained.</p> <h3>files</h3>
<p>A hash reference (actually Tie::IxHash instance) with keys being the values of the &quot;Files&quot; clause and values instances of Debian::Copyright::Stanza::Files class.</p> <h3>licenses</h3>
<p>A hash reference (actually Tie::IxHash instance) with keys being the values of the &quot;License&quot; clause and values instances of Debian::Copyright::Stanza::License class.</p> <h2>CONSTRUCTOR</h2> <h3>new</h3>
<p>Constructs a new Debian::Copyright instance.</p>
<p>The &quot;header&quot; field is initialised with an empty string. The &quot;files_block&quot; and &quot;license_block&quot; fields are initialised with an empty instance of Tie::IxHash.</p> <h2>METHODS</h2> <h3>read <i>file</i></h3>
<p>Parse &quot;copyright&quot; in debian and accessors.</p>
<p><i>file</i> can be either a file name, an opened file handle or a string scalar reference.</p> <h3>write <i>file</i></h3>
<p>Writes a debian/copyright-like file in <i>file</i> with the contents defined in the accessor fields.</p>
<p><i>file</i> can be either a file name, an opened file handle or a string scalar reference.</p> <h2>LIMITATIONS</h2>
<dl> 
<dt>This module is written with one particular version of DEP-5 &lt;http://www.debian.org/doc/packaging-manuals/copyright-format/1.0/&gt; in mind. Furthermore version 0.1 of this software was for a draft version the standard. The changes in going from draft to standard were such that it was not worth attempting to maintain backwards compatibility.</dt> 
 
<dt>Test coverage is not yet complete.</dt> 

</dl> <h2>INCOMPATIBILITIES</h2>
<p>This version is not backwards compatible with version 0.1.</p> <h2>ACKNOWLEDGEMENTS</h2>
<p>Thanks to Charles Plessy for various comments regarding the documentation.</p> <h2>COPYRIGHT &amp; LICENSE</h2>
<p>Copyright (C) 2011-2012 Nicholas Bamber nicholas@periapt.co.uk</p>
<p>This module was adapted from Debian::Control. Copyright (C) 2009 Damyan Ivanov dmn@debian.org [Portions]</p>
<p>This program is free software; you can redistribute it and/or modify it under the terms of the GNU General Public License version 2 as published by the Free Software Foundation.</p>
<p>This program is distributed in the hope that it will be useful, but WITHOUT ANY WARRANTY; without even the implied warranty of MERCHANTABILITY or FITNESS FOR A PARTICULAR PURPOSE.</p>
