---
title: "Biber::Output::bblxml(3)"
name: "biber-output-bblxml"
section: "3"
letter: "b"
url: "/docs/linux/man/3-biber-output-bblxml/"
description: "Biber::Output::bblxml – class for Biber output of .bbl in XML format"
---

<p>Biber::Output::bblxml – class for Biber output of .bbl in XML format</p> <h3>new</h3>
<pre>    Initialize a Biber::Output::bbxml object
</pre> <h3>set_output_target_file</h3>
<pre>    Set the output target file of a Biber::Output::bblxml object
    A convenience around set_output_target so we can keep track of the
    filename
</pre> <h3>set_output_entry</h3>
<pre>  Set the .bblxml output for an entry. This is the meat of
  the .bbl output
</pre> <h3>output</h3>
<pre>    BBL output method - this takes care to output entries in the explicit order
    derived from the virtual order of the citekeys after sortkey sorting.
</pre> <h3>create_output_section</h3>
<pre>    Create the output from the sections data and push it into the
    output object.
</pre> <h2>AUTHORS</h2>
<p>Philip Kime &quot;&lt;philip at kime.org.uk&gt;&quot;</p> <h2>BUGS</h2>
<p>Please report any bugs or feature requests on our Github tracker at &lt;https://github.com/plk/biber/issues&gt;.</p> <h2>COPYRIGHT &amp; LICENSE</h2>
<p>Copyright 2012-2026 Philip Kime, all rights reserved.</p>
<p>This module is free software. You can redistribute it and/or modify it under the terms of the Artistic License 2.0.</p>
<p>This program is distributed in the hope that it will be useful, but without any warranty; without even the implied warranty of merchantability or fitness for a particular purpose.</p>
