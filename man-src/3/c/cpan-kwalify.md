---
title: "CPAN::Kwalify(3)"
name: "cpan-kwalify"
section: "3"
letter: "c"
url: "/docs/linux/man/3-cpan-kwalify/"
description: "CPAN::Kwalify – Interface between CPAN.pm and Kwalify.pm"
---

<p>CPAN::Kwalify – Interface between CPAN.pm and Kwalify.pm</p> <h2>SYNOPSIS</h2>
<pre><code>  use CPAN::Kwalify;
  validate($schema_name, $data, $file, $doc);</code></pre><h2>DESCRIPTION</h2>
<dl> 
<dt>_validate($schema_name, $data, $file, $doc)</dt> 
<dd>$schema_name is the name of a supported schema. Currently only &quot;distroprefs&quot; is supported. $data is the data to be validated. $file is the absolute path to the file the data are coming from. $doc is the index of the document within $doc that is to be validated. The last two arguments are only there for better error reporting. <p>Relies on being called from within CPAN.pm.</p> <p>Dies if something fails. Does not return anything useful.</p> </dd> 
<dt>yaml($schema_name)</dt> 
<dd>Returns the YAML text of that schema. Dies if something fails.</dd>
</dl> <h2>AUTHOR</h2>
<p>Andreas Koenig &quot;&lt;andk@cpan.org&gt;&quot;</p> <h2>LICENSE</h2>
<p>This program is free software; you can redistribute it and/or modify it under the same terms as Perl itself.</p>
<p>See &lt;http://www.perl.com/perl/misc/Artistic.html&gt;</p>
