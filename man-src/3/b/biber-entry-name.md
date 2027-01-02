---
title: "Biber::Entry::Name(3)"
name: "biber-entry-name"
section: "3"
letter: "b"
url: "/docs/linux/man/3-biber-entry-name/"
description: "Biber::Entry::Name – Biber::Entry::Name objects"
---

<p>Biber::Entry::Name – Biber::Entry::Name objects</p> <h3>new</h3>
<pre>    Initialise a Biber::Entry::Name object, optionally with key=&gt;value arguments.
</pre> <h3>notnull</h3>
<pre>    Test for an empty object
</pre> <h3>was_stripped</h3>
<pre>    Return boolean to tell if the passed field had braces stripped from the original
</pre> <h3>get_xdata</h3>
<pre>    Get any xdata reference information for a name
</pre> <h3>get_nameparts</h3>
<pre>    Get nameparts for a name
</pre> <h3>get_hash_namepart</h3>
<pre>    Get a namepart determined by a namehashtemplate
</pre> <h3>get_hashid</h3>
<pre>    Get a hashid by passed name
</pre> <h3>get_namepart</h3>
<pre>    Get a namepart by passed name
</pre> <h3>set_namepart</h3>
<pre>    Set a namepart by passed name
</pre> <h3>get_namepart_initial</h3>
<pre>    Get a namepart initial by passed name
</pre> <h3>set_namepart_initial</h3>
<pre>    Set a namepart initial by passed name
</pre> <h3>name_to_biblatexml {</h3>
<pre>    Create biblatexml data for a name
</pre> <h3>name_part_to_bltxml</h3>
<pre>    Return BibLaTeXML data for a name
</pre> <h3>name_to_bibjson {</h3>
<pre>    Create bibjson data for a name
</pre> <h3>name_part_to_bibjson</h3>
<pre>    Return bibjson data for a name
</pre> <h3>name_to_bbl</h3>
<pre>    Return bbl data for a name
</pre> <h3>name_to_bblxml</h3>
<pre>    Return bblxml data for a name
</pre> <h3>name_to_bibtex</h3>
<pre>    Return standard bibtex data format for name
</pre> <h3>name_to_xname</h3>
<pre>    Return extended bibtex data format for name
</pre> <h3>dump</h3>
<pre>    Dump Biber::Entry::Name object
</pre> <h2>AUTHORS</h2>
<p>Philip Kime &quot;&lt;philip at kime.org.uk&gt;&quot;</p> <h2>BUGS</h2>
<p>Please report any bugs or feature requests on our Github tracker at &lt;https://github.com/plk/biber/issues&gt;.</p> <h2>COPYRIGHT &amp; LICENSE</h2>
<p>Copyright 2009-2012 François Charette and Philip Kime, all rights reserved. Copyright 2012-2026 Philip Kime, all rights reserved.</p>
<p>This module is free software. You can redistribute it and/or modify it under the terms of the Artistic License 2.0.</p>
<p>This program is distributed in the hope that it will be useful, but without any warranty; without even the implied warranty of merchantability or fitness for a particular purpose.</p>
