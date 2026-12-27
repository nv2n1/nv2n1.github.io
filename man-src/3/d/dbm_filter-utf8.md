---
title: "DBM_Filter::utf8(3)"
name: "dbm_filter-utf8"
section: "3"
letter: "d"
url: "/docs/linux/man/3-dbm_filter-utf8/"
description: "DBM_Filter::utf8 – filter for DBM_Filter"
---

<p>DBM_Filter::utf8 – filter for DBM_Filter</p> <h2>SYNOPSIS</h2>
<pre><code>    use SDBM_File; # or DB_File, GDBM_File, NDBM_File, or ODBM_File
    use DBM_Filter;
    $db = tie %hash, ...
    $db-&gt;Filter_Push('utf8');</code></pre><h2>DESCRIPTION</h2>
<p>This Filter will ensure that all data written to the DBM will be encoded in UTF-8.</p>
<p>This module uses the Encode module.</p> <h2>SEE ALSO</h2>
<p>DBM_Filter, perldbmfilter, Encode</p> <h2>AUTHOR</h2>
<p>Paul Marquess pmqs@cpan.org</p>
