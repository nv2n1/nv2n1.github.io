---
title: "Test::Database::Driver::Pg(3)"
name: "test-database-driver-pg"
section: "3"
letter: "t"
url: "/docs/linux/man/3-test-database-driver-pg/"
description: "Test::Database::Driver::Pg – A Test::Database driver for Pg"
---

<p>Test::Database::Driver::Pg – A Test::Database driver for Pg</p> <h2>SYNOPSIS</h2>
<pre><code>    use Test::Database;
    my @handles = Test::Database-&gt;handles( 'Pg' );</code></pre><h2>DESCRIPTION</h2>
<p>This module is the Test::Database driver for DBD::Pg.</p> <h2>EXTRA PARAMETERS</h2>
<p>This driver understands the following extra parameters in the configuration file:</p>
<dl> 
<dt>template</dt> 
<dd>The template to use when creating a new database.</dd>
</dl> <h2>SEE ALSO</h2>
<p>Test::Database::Driver</p> <h2>AUTHOR</h2>
<p>Philippe Bruhat (BooK), &quot;&lt;book@cpan.org&gt;&quot;</p> <h2>COPYRIGHT</h2>
<p>Copyright 2008-2010 Philippe Bruhat (BooK), all rights reserved.</p> <h2>LICENSE</h2>
<p>This module is free software; you can redistribute it and/or modify it under the same terms as Perl itself.</p>
