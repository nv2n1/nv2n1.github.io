---
title: "Memoize::NDBM_File(3)"
name: "memoize-ndbm_file"
section: "3"
letter: "m"
url: "/docs/linux/man/3-memoize-ndbm_file/"
description: "Memoize::NDBM_File – glue to provide EXISTS for NDBM_File for Storable use"
---

<p>Memoize::NDBM_File – glue to provide EXISTS for NDBM_File for Storable use</p> <h2>DESCRIPTION</h2>
<p>This class provides EXISTS support for NDBM_File.</p>
<p>In Perl 5.37.3 &lt;https://github.com/Perl/perl5/commit/c0a1a377c02ed789f5eff667f46a2314a05c5a4c&gt;, support for &quot;EXISTS&quot; was added to NDBM_File itself. Any code which already requires perl &gt;= 5.37.3 should be rewritten to use NDBM_File directly.</p>
