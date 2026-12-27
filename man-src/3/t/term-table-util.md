---
title: "Term::Table::Util(3)"
name: "term-table-util"
section: "3"
letter: "t"
url: "/docs/linux/man/3-term-table-util/"
description: "Term::Table::Util – Utilities for Term::Table."
---

<p>Term::Table::Util – Utilities for Term::Table.</p> <h2>DESCRIPTION</h2>
<p>This package exports some tools used by Term::Table.</p> <h2>EXPORTS</h2> <h3>CONSTANTS</h3>
<dl> 
<dt>$bool = USE_GCS</dt> 
<dd>True if Unicode::GCString is installed.</dd> 
<dt>$bool = USE_TERM_READKEY</dt> 
<dd>True if Term::ReadKey is installed.</dd>
</dl> <h3>UTILITIES</h3>
<dl> 
<dt>$width = <b>term_size()</b></dt> 
<dd>Get the width of the terminal. <p>If the $TABLE_TERM_SIZE environment variable is set then that value will be returned.</p> <p>This will default to 80 if there is no good way to get the size, or if the size is unreasonably small.</p> <p>If Term::ReadKey is installed it will be used.</p> </dd> 
<dt>$width = uni_length($string)</dt> 
<dd>Get the width (in columns) of the specified string. When Unicode::GCString is installed this will work on unicode strings, otherwise it will just use length($string).</dd>
</dl> <h2>SOURCE</h2>
<p>The source code repository for Term-Table can be found at <i>http://github.com/exodist/Term-Table/</i>.</p> <h2>MAINTAINERS</h2>
<dl> 
<dt>Chad Granum &lt;exodist@cpan.org&gt;</dt> 

</dl> <h2>AUTHORS</h2>
<dl> 
<dt>Chad Granum &lt;exodist@cpan.org&gt;</dt> 

</dl> <h2>COPYRIGHT</h2>
<p>Copyright 2016 Chad Granum &lt;exodist@cpan.org&gt;.</p>
<p>This program is free software; you can redistribute it and/or modify it under the same terms as Perl itself.</p>
<p>See <i>http://dev.perl.org/licenses/</i></p>
