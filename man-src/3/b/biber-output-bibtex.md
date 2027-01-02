---
title: "Biber::Output::bibtex(3)"
name: "biber-output-bibtex"
section: "3"
letter: "b"
url: "/docs/linux/man/3-biber-output-bibtex/"
description: "Biber::Output::bibtex – class for bibtex output"
---

<p>Biber::Output::bibtex – class for bibtex output</p> <h3>set_output_target_file</h3>
<pre>    Set the output target file of a Biber::Output::bibtex object
    A convenience around set_output_target so we can keep track of the
    filename
</pre> <h3>set_output_comment</h3>
<pre>  Set the output for a comment
</pre> <h3>set_output_macro</h3>
<pre>  Set the output for a macro
</pre> <h3>set_output_entry</h3>
<pre>  Set the output for an entry
</pre> <h3>output</h3>
<pre>    output method
</pre> <h3>create_output_section</h3>
<pre>    Create the output from the sections data and push it into the
    output object.
</pre> <h3>bibfield</h3>
<pre>  Format a single field
</pre> <h3>construct_annotation</h3>
<pre>  Construct a field annotation
</pre> <h3>construct_range</h3>
<pre>  Construct a range field from its components
  [m, n]      -&gt; m-n
  [m, undef]  -&gt; m
  [m, '']     -&gt; m-
  ['', n]     -&gt; -n
  ['', undef] -&gt; ignore
</pre> <h3>construct_datetime</h3>
<pre>  Construct a datetime from its components
</pre> <h2>AUTHORS</h2>
<p>Philip Kime &quot;&lt;philip at kime.org.uk&gt;&quot;</p> <h2>BUGS</h2>
<p>Please report any bugs or feature requests on our Github tracker at &lt;https://github.com/plk/biber/issues&gt;.</p> <h2>COPYRIGHT &amp; LICENSE</h2>
<p>Copyright 2009-2012 François Charette and Philip Kime, all rights reserved. Copyright 2012-2026 Philip Kime, all rights reserved.</p>
<p>This module is free software. You can redistribute it and/or modify it under the terms of the Artistic License 2.0.</p>
<p>This program is distributed in the hope that it will be useful, but without any warranty; without even the implied warranty of merchantability or fitness for a particular purpose.</p>
