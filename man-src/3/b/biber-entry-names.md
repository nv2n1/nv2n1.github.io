---
title: "Biber::Entry::Names(3)"
name: "biber-entry-names"
section: "3"
letter: "b"
url: "/docs/linux/man/3-biber-entry-names/"
description: "Biber::Entry::Names – Biber::Entry::Names objects"
---

<p>Biber::Entry::Names – Biber::Entry::Names objects</p> <h3>new</h3>
<pre>    Initialize a Biber::Entry::Names object
</pre> <h3>notnull</h3>
<pre>    Test for an empty object
</pre> <h3>names</h3>
<pre>    Return ref to array of all Biber::Entry::Name objects
    in object
</pre> <h3>add_name</h3>
<pre>    Add a Biber::Entry::Name object to the Biber::Entry::Names
    object
</pre> <h3>replace_name</h3>
<pre>    Replace a Biber::Entry::Name at a position (1-based)
    with a provided one
</pre> <h3>splice</h3>
<pre>    Splice a Biber::Entry::Names object into a Biber::Entry::Names object at a
    position (1-based)
</pre> <h3>set_morenames</h3>
<pre>    Sets a flag to say that we had a &quot;and others&quot; in the data
</pre> <h3>get_morenames</h3>
<pre>    Gets the morenames flag
</pre> <h3>count</h3>
<pre>    Returns the number of Biber::Entry::Name objects in the object
</pre> <h3>is_nth_name</h3>
<pre>    Returns boolean to say of there is an nth name
</pre> <h3>nth_name</h3>
<pre>    Returns the nth Biber::Entry::Name object in the object or the last one
    if n &gt; total names
</pre> <h3>first_n_names</h3>
<pre>    Returns an array ref of Biber::Entry::Name objects containing only
    the first n Biber::Entry::Name objects or all names if n &gt; total names
</pre> <h3>del_last_name</h3>
<pre>    Deletes the last Biber::Entry::Name object in the object
</pre> <h3>last_name</h3>
<pre>    Returns the last Biber::Entry::Name object in the object
</pre> <h3>get_xdata</h3>
<pre>    Get any xdata reference information for a namelist
</pre> <h3>dump</h3>
<pre>    Dump a Biber::Entry::Names object for debugging purposes
</pre> <h2>AUTHORS</h2>
<p>Philip Kime &quot;&lt;philip at kime.org.uk&gt;&quot;</p> <h2>BUGS</h2>
<p>Please report any bugs or feature requests on our Github tracker at &lt;https://github.com/plk/biber/issues&gt;.</p> <h2>COPYRIGHT &amp; LICENSE</h2>
<p>Copyright 2009-2012 François Charette and Philip Kime, all rights reserved. Copyright 2012-2026 Philip Kime, all rights reserved.</p>
<p>This module is free software. You can redistribute it and/or modify it under the terms of the Artistic License 2.0.</p>
<p>This program is distributed in the hope that it will be useful, but without any warranty; without even the implied warranty of merchantability or fitness for a particular purpose.</p>
