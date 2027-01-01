---
title: "HTML::FormFu::Constraint::File::Size(3)"
name: "html-formfu-constraint-file-size"
section: "3"
letter: "h"
url: "/docs/linux/man/3-html-formfu-constraint-file-size/"
description: "HTML::FormFu::Constraint::File::Size – File Size Constraint"
---

<p>HTML::FormFu::Constraint::File::Size – File Size Constraint</p> <h2>VERSION</h2>
<p>version 2.07</p> <h2>DESCRIPTION</h2>
<p>Ensure that an uploaded file meets minimum or maximum size constraints.</p> <h2>METHODS</h2> <h3>minimum</h3> <h3>min</h3>
<p>Optional.</p>
<p>The minimum file size in bytes.</p>
<p>&quot;min&quot; is an alias for &quot;minimum&quot;.</p> <h3>maximum</h3> <h3>max</h3>
<p>Optional.</p>
<p>The maximum file size in bytes.</p>
<p>&quot;max&quot; is an alias for &quot;maximum&quot;.</p> <h3>minimum_kilobyte</h3> <h3>min_kilobyte</h3>
<p>Shortcut for &quot;$constraint-&gt;minimum( $value * 1024 )&quot;.</p>
<p>&quot;min_kilobyte&quot; is an alias for &quot;minimum_kilobyte&quot;.</p> <h3>maximum_kilobyte</h3> <h3>max_kilobyte</h3>
<p>Shortcut for &quot;$constraint-&gt;maximum( $value * 1024 )&quot;.</p>
<p>&quot;max_kilobyte&quot; is an alias for &quot;maximum_kilobyte&quot;.</p> <h3>minimum_megabyte</h3> <h3>min_megabyte</h3>
<p>Shortcut for &quot;$constraint-&gt;minimum( $value * 1_048_576 )&quot;.</p>
<p>&quot;min_megabyte&quot; is an alias for &quot;minimum_megabyte&quot;.</p> <h3>maximum_megabyte</h3> <h3>max_megabyte</h3>
<p>Shortcut for &quot;$constraint-&gt;maximum( $value * 1_048_576 )&quot;.</p>
<p>&quot;max_megabyte&quot; is an alias for &quot;maximum_megabyte&quot;.</p> <h2>SEE ALSO</h2>
<p>Is a sub-class of, and inherits methods from HTML::FormFu::Constraint</p>
<p>HTML::FormFu</p> <h2>AUTHOR</h2>
<p>Carl Franks, &quot;cfranks@cpan.org&quot;</p> <h2>LICENSE</h2>
<p>This library is free software, you can redistribute it and/or modify it under the same terms as Perl itself.</p> <h2>AUTHOR</h2>
<p>Carl Franks &lt;cpan@fireartist.com&gt;</p> <h2>COPYRIGHT AND LICENSE</h2>
<p>This software is copyright (c) 2018 by Carl Franks.</p>
<p>This is free software; you can redistribute it and/or modify it under the same terms as the Perl 5 programming language system itself.</p>
