---
title: "LaTeX::Table::Themes::Modern(3)"
name: "latex-table-themes-modern"
section: "3"
letter: "l"
url: "/docs/linux/man/3-latex-table-themes-modern/"
description: "LaTeX::Table::Themes::Modern – Modern LaTeX table themes."
---

<p>LaTeX::Table::Themes::Modern – Modern LaTeX table themes.</p> <h2>PROVIDES</h2>
<p>This module provides following themes:</p>

<pre>  Paris
  Muenchen
</pre> <h2>REQUIRES</h2>
<p>The themes defined in this module requires following LaTeX packages:</p>

<pre>  \usepackage{xcolor}
</pre> <h2>NOTES</h2>
<p>You probably want to use a Sans-serif font:</p>

<pre>  $tbl-&gt;set_fontfamily('sf');
</pre> <h2>SEE ALSO</h2>
<p>LaTeX::Table, LaTeX::Table::Themes::ThemeI</p> <h2>LICENSE AND COPYRIGHT</h2>
<p>Copyright (c) 2006-2010 &quot;&lt;limaone@cpan.org&gt;&quot;</p>
<p>This module is free software; you can redistribute it and/or modify it under the same terms as Perl itself. See perlartistic.</p>
