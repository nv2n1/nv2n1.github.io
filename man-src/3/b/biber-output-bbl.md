---
title: "Biber::Output::bbl(3)"
name: "biber-output-bbl"
section: "3"
letter: "b"
url: "/docs/linux/man/3-biber-output-bbl/"
description: "Biber::Output::bbl – class for Biber output of .bbl"
---

<p>Biber::Output::bbl – class for Biber output of .bbl</p> <h3>new</h3>
<pre>    Initialize a Biber::Output::bbl object
</pre> <h3>create_output_misc</h3>
<pre>    Create the output for misc bits and pieces like preamble and closing
    macro call and add to output object.
</pre> <h3>_printfield</h3>
<pre>  Add the .bbl for a text field to the output accumulator.
</pre> <h3>set_output_keyalias</h3>
<pre>  Set the output for a key which is an alias to another key
</pre> <h3>set_output_undefkey</h3>
<pre>  Set the .bbl output for an undefined key
</pre> <h3>set_output_entry</h3>
<pre>  Set the .bbl output for an entry. This is the meat of
  the .bbl output
</pre> <h3>output</h3>
<pre>    BBL output method - this takes care to output entries in the explicit order
    derived from the virtual order of the citekeys after sortkey sorting.
</pre> <h2>AUTHORS</h2>
<p>Philip Kime &quot;&lt;philip at kime.org.uk&gt;&quot;</p> <h2>BUGS</h2>
<p>Please report any bugs or feature requests on our Github tracker at &lt;https://github.com/plk/biber/issues&gt;.</p> <h2>COPYRIGHT &amp; LICENSE</h2>
<p>Copyright 2009-2012 François Charette and Philip Kime, all rights reserved. Copyright 2012-2026 Philip Kime, all rights reserved.</p>
<p>This module is free software. You can redistribute it and/or modify it under the terms of the Artistic License 2.0.</p>
<p>This program is distributed in the hope that it will be useful, but without any warranty; without even the implied warranty of merchantability or fitness for a particular purpose.</p>
