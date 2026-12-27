---
title: "DBM_Filter::compress(3)"
name: "dbm_filter-compress"
section: "3"
letter: "d"
url: "/docs/linux/man/3-dbm_filter-compress/"
description: "DBM_Filter::compress – filter for DBM_Filter"
---

<p>DBM_Filter::compress – filter for DBM_Filter</p> <h2>SYNOPSIS</h2>
<pre><code>    use SDBM_File; # or DB_File, GDBM_File, NDBM_File, ODBM_File
    use DBM_Filter ;
    $db = tie %hash, ...
    $db-&gt;Filter_Push('compress');</code></pre><h2>DESCRIPTION</h2>
<p>This DBM filter will compress all data before it is written to the database and uncompressed it on reading.</p>
<p>A fatal error will be thrown if the Compress::Zlib module is not available.</p> <h2>SEE ALSO</h2>
<p>DBM_Filter, perldbmfilter, Compress::Zlib</p> <h2>AUTHOR</h2>
<p>Paul Marquess pmqs@cpan.org</p>
