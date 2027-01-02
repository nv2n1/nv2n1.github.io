---
title: "Biber::Entries(3)"
name: "biber-entries"
section: "3"
letter: "b"
url: "/docs/linux/man/3-biber-entries/"
description: "Biber::Entries – Biber::Entries objects"
---

<p>Biber::Entries – Biber::Entries objects</p> <h3>new</h3>
<pre>    Initialize a Biber::Entries object
</pre> <h3>notnull</h3>
<pre>    Test for an empty object
</pre> <h3>entry_exists</h3>
<pre>    Boolean values sub to tell if there is an entry
    for the passed citation key.
</pre> <h3>entry</h3>
<pre>    Returns a Biber::Entry object for a given
    citekey
</pre> <h3>entries</h3>
<pre>    Returns an array of all Biber::Entry objects
</pre> <h3>del_entries</h3>
<pre>  Deletes all Biber::Entry objects
</pre> <h3>add_entry</h3>
<pre>    Adds a Biber::Entry to the Biber::Entries object
</pre> <h3>del_entry</h3>
<pre>  Deletes a Biber::Entry object for a given
  citekey. Only used in tests in order to reset
  data before regeneration with different options.
</pre> <h2>AUTHORS</h2>
<p>Philip Kime &quot;&lt;philip at kime.org.uk&gt;&quot;</p> <h2>BUGS</h2>
<p>Please report any bugs or feature requests on our Github tracker at &lt;https://github.com/plk/biber/issues&gt;.</p> <h2>COPYRIGHT &amp; LICENSE</h2>
<p>Copyright 2009-2012 François Charette and Philip Kime, all rights reserved. Copyright 2012-2026 Philip Kime, all rights reserved.</p>
<p>This module is free software. You can redistribute it and/or modify it under the terms of the Artistic License 2.0.</p>
<p>This program is distributed in the hope that it will be useful, but without any warranty; without even the implied warranty of merchantability or fitness for a particular purpose.</p>
