---
title: "Test::Database::Util(3)"
name: "test-database-util"
section: "3"
letter: "t"
url: "/docs/linux/man/3-test-database-util/"
description: "Test::Database::Util – Utility functions for Test::Database modules"
---

<p>Test::Database::Util – Utility functions for Test::Database modules</p> <h2>SYNOPSIS</h2>
<pre><code>    use Test::Database::Util;
    # exports a collection of underscore functions</code></pre><h2>DESCRIPTION</h2>
<p>Test::Database::Util exports a collection of functions used by several modules in the &quot;Test-Database&quot; distribution.</p> <h2>EXPORTED FUNCTIONS</h2>
<p>All functions provided by Test::Database::Util are exported in the calling package.</p>
<p>The following functions are provided:</p> <h3>_read_file</h3>
<pre>    _read_file( $file )
</pre>
<p>Return a list of hash references, read in the given $file file.</p> <h2>AUTHOR</h2>
<p>Philippe Bruhat (BooK), &quot;&lt;book@cpan.org&gt;&quot;</p> <h2>COPYRIGHT</h2>
<p>Copyright 2008-2010 Philippe Bruhat (BooK), all rights reserved.</p> <h2>LICENSE</h2>
<p>This module is free software; you can redistribute it and/or modify it under the same terms as Perl itself.</p>
