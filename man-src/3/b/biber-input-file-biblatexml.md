---
title: "Biber::Input::file::biblatexml(3)"
name: "biber-input-file-biblatexml"
section: "3"
letter: "b"
url: "/docs/linux/man/3-biber-input-file-biblatexml/"
description: "Biber::Input::file::biblatexml – look in a BibLaTeXML file for an entry and create it if found"
---

<h3>extract_entries</h3>
<pre>   Main data extraction routine.
   Accepts a data source identifier (filename in this case),
   preprocesses the file and then looks for the passed keys,
   creating entries when it finds them and passes out an
   array of keys it didn't find.
</pre> <h3>create_entry</h3>
<pre>   Create a Biber::Entry object from an entry found in a biblatexml data source
</pre> <h3>parsename</h3>
<pre>    Given a name node, this function returns a Biber::Entry::Name object
    Returns an object which internally looks a bit like this:
    { given             =&gt; {string =&gt; 'John', initial =&gt; ['J']},
      family            =&gt; {string =&gt; 'Doe', initial =&gt; ['D']},
      middle            =&gt; {string =&gt; 'Fred', initial =&gt; ['F']},
      prefix            =&gt; {string =&gt; undef, initial =&gt; undef},
      suffix            =&gt; {string =&gt; undef, initial =&gt; undef},
      basenamestring    =&gt; 'Doe',
      namestring        =&gt; 'Doe, John Fred',
      nameinitstring    =&gt; 'Doe_JF',
      gender            =&gt; sm,
      useprefix         =&gt; 1,
      hashid            =&gt; 'someid',
      sortingnamekeytemplatename =&gt; 'templatename'
    }
</pre> <h2>NAME</h2>
<p>Biber::Input::file::biblatexml - look in a BibLaTeXML file for an entry and create it if found</p> <h2>DESCRIPTION</h2>
<p>Provides the <b>extract_entries()</b> method to get entries from a biblatexml data source and instantiate Biber::Entry objects for what it finds</p> <h2>AUTHOR</h2>
<p>Philip Kime &quot;&lt;philip at kime.org.uk&gt;&quot;</p> <h2>BUGS</h2>
<p>Please report any bugs or feature requests on our Github tracker at &lt;https://github.com/plk/biber/issues&gt;.</p> <h2>COPYRIGHT &amp; LICENSE</h2>
<p>Copyright 2009-2012 François Charette and Philip Kime, all rights reserved. Copyright 2012-2026 Philip Kime, all rights reserved.</p>
<p>This module is free software. You can redistribute it and/or modify it under the terms of the Artistic License 2.0.</p>
<p>This program is distributed in the hope that it will be useful, but without any warranty; without even the implied warranty of merchantability or fitness for a particular purpose.</p>
