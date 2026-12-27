---
title: "DBM_Filter::int32(3)"
name: "dbm_filter-int32"
section: "3"
letter: "d"
url: "/docs/linux/man/3-dbm_filter-int32/"
description: "DBM_Filter::int32 – filter for DBM_Filter"
---

<p>DBM_Filter::int32 – filter for DBM_Filter</p> <h2>SYNOPSIS</h2>
<pre><code>    use SDBM_File; # or DB_File, GDBM_File, NDBM_File, or ODBM_File
    use DBM_Filter ;
    $db = tie %hash, ...
    $db-&gt;Filter_Push('int32');</code></pre><h2>DESCRIPTION</h2>
<p>This DBM filter is used when interoperating with a C/C++ application that uses a C int as either the key and/or value in the DBM file.</p> <h2>SEE ALSO</h2>
<p>DBM_Filter, perldbmfilter</p> <h2>AUTHOR</h2>
<p>Paul Marquess pmqs@cpan.org</p>
