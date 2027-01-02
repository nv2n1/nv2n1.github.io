---
title: "Mason::Plugin::TidyObjectFiles(3)"
name: "mason-plugin-tidyobjectfiles"
section: "3"
letter: "m"
url: "/docs/linux/man/3-mason-plugin-tidyobjectfiles/"
description: "Mason::Plugin::TidyObjectFiles – Tidy object files"
---

<p>Mason::Plugin::TidyObjectFiles – Tidy object files</p> <h2>DESCRIPTION</h2>
<p>Uses perltidy to tidy object files (the compiled form of Mason components).</p> <h2>ADDITIONAL PARAMETERS</h2>
<dl> 
<dt>tidy_options</dt> 
<dd>A string of perltidy options. e.g.  <pre>    tidy_options =&gt; '-noll -l=72'
    tidy_options =&gt; '--pro=/path/to/.perltidyrc'
    </pre> <p>May include --pro/--profile to point to a .perltidyrc file. If omitted, will use default perltidy settings.</p> </dd>
</dl> <h2>SEE ALSO</h2>
<p>Mason</p> <h2>AUTHOR</h2>
<p>Jonathan Swartz &lt;swartz@pobox.com&gt;</p> <h2>COPYRIGHT AND LICENSE</h2>
<p>This software is copyright (c) 2012 by Jonathan Swartz.</p>
<p>This is free software; you can redistribute it and/or modify it under the same terms as the Perl 5 programming language system itself.</p>
