---
title: "Biber::DataLists(3)"
name: "biber-datalists"
section: "3"
letter: "b"
url: "/docs/linux/man/3-biber-datalists/"
description: "Biber::DataLists – Biber::DataLists objects"
---

<p>Biber::DataLists – Biber::DataLists objects</p> <h3>new</h3>
<pre>    Initialize a Biber::DataLists object
</pre> <h3>add_list</h3>
<pre>    Adds a section list to this section
</pre> <h3>get_lists</h3>
<pre>    Returns an array ref of all sort lists
</pre> <h3>get_lists_for_section</h3>
<pre>    Returns an array ref of all sort lists for a given section
    Using numeric equals as section identifiers are numbers
</pre> <h3>get_lists_by_attrs</h3>
<pre>    Returns an array ref of data lists with certain
    attributes
</pre> <h3>get_list</h3>
<pre>    Returns a specific list by list metadata
</pre> <h3>has_lists_of_type_for_section</h3>
<pre>    Returns boolean saying whether there is a sort list for a section of a
    specified type
</pre> <h2>AUTHORS</h2>
<p>Philip Kime &quot;&lt;philip at kime.org.uk&gt;&quot;</p> <h2>BUGS</h2>
<p>Please report any bugs or feature requests on our Github tracker at &lt;https://github.com/plk/biber/issues&gt;.</p> <h2>COPYRIGHT &amp; LICENSE</h2>
<p>Copyright 2012-2026 Philip Kime, all rights reserved.</p>
<p>This module is free software. You can redistribute it and/or modify it under the terms of the Artistic License 2.0.</p>
<p>This program is distributed in the hope that it will be useful, but without any warranty; without even the implied warranty of merchantability or fitness for a particular purpose.</p>
