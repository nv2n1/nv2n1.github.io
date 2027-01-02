---
title: "Biber::Output::dot(3)"
name: "biber-output-dot"
section: "3"
letter: "b"
url: "/docs/linux/man/3-biber-output-dot/"
description: "Biber::Output::dot – class for Biber output of GraphViz .dot files"
---

<p>Biber::Output::dot – class for Biber output of GraphViz .dot files</p> <h3>new</h3>
<pre>    Initialize a Biber::Output::dot object
</pre> <h3>set_output_target_file</h3>
<pre>    Set the output target file of a Biber::Output::dot object
    A convenience around set_output_target so we can keep track of the
    filename
</pre> <h3>set_output_entry</h3>
<pre>  We don't use this, we output everything in one go at the end
</pre> <h3>create_output_section</h3>
<pre>  We don't use this, we output everything in one go at the end
</pre> <h3>output</h3>
<pre>  Create a graph of the required things and save to .dot format
</pre> <h2>AUTHORS</h2>
<p>Philip Kime &quot;&lt;philip at kime.org.uk&gt;&quot;</p> <h2>BUGS</h2>
<p>Please report any bugs or feature requests on our Github tracker at &lt;https://github.com/plk/biber/issues&gt;.</p> <h2>COPYRIGHT &amp; LICENSE</h2>
<p>Copyright 2012-2026 Philip Kime, all rights reserved.</p>
<p>This module is free software. You can redistribute it and/or modify it under the terms of the Artistic License 2.0.</p>
<p>This program is distributed in the hope that it will be useful, but without any warranty; without even the implied warranty of merchantability or fitness for a particular purpose.</p>
