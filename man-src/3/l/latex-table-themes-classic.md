---
title: "LaTeX::Table::Themes::Classic(3)"
name: "latex-table-themes-classic"
section: "3"
letter: "l"
url: "/docs/linux/man/3-latex-table-themes-classic/"
description: "LaTeX::Table::Themes::Classic – Classic LaTeX table themes."
---

<p>LaTeX::Table::Themes::Classic – Classic LaTeX table themes.</p> <h2>PROVIDES</h2>
<p>This module provides following themes:</p>
<dl> 
<dt>plain</dt> 
<dd> <pre>     Animal    Description    Price  
     Gnu       stuffed        92.59  
     Emu       stuffed        33.33
    </pre> </dd> 
<dt>Miami</dt> 
<dd> <pre>     Animal    Description    Price  
   ----------------------------------
     Gnu       stuffed        92.59  
     Emu       stuffed        33.33
    </pre> </dd> 
<dt>Berlin</dt> 
<dd> <pre>   +--------+-------------+--------+
   | Animal | Description |  Price |
   +========+=============+========+
   | Gnu    | stuffed     |  92.59 |
   | Emu    | stuffed     |  33.33 |
   +--------+-------------+--------+
    </pre> </dd> 
<dt>Dresden</dt> 
<dd> <pre>   +--------++-------------+--------+
   | Animal || Description |  Price |
   +========++=============+========+
   | Gnu    || stuffed     |  92.59 |
   | Emu    || stuffed     |  33.33 |
   +--------++-------------+--------+
    </pre> </dd> 
<dt>Houston</dt> 
<dd> <pre>   +--------++-------------+--------+
   | Animal || Description |  Price |
   +========++=============+========+
   | Gnu    || stuffed     |  92.59 |
   +--------++-------------+--------+
   | Emu    || stuffed     |  33.33 |
   +--------++-------------+--------+
    </pre> </dd>
</dl>
<p>Except for &quot;plain&quot;, headers are printed in bold font.</p> <h2>REQUIRES</h2>
<p>The themes defined in this module require no additional LaTeX packages.</p> <h2>NOTES</h2>
<p>These are the classic themes you know from the famous books and tutorials. However, they have flaws. Read the &quot;booktabs&quot; documentation for a discussion of this.</p>
<p>The &quot;plain&quot; theme might be useful in combination with the <i>ltpretty</i> script.</p> <h2>SEE ALSO</h2>
<p>LaTeX::Table, LaTeX::Table::Themes::ThemeI</p> <h2>LICENSE AND COPYRIGHT</h2>
<p>Copyright (c) 2006-2010 &quot;&lt;limaone@cpan.org&gt;&quot;</p>
<p>This module is free software; you can redistribute it and/or modify it under the same terms as Perl itself. See perlartistic.</p>
