---
title: "DBM_Filter::null(3)"
name: "dbm_filter-null"
section: "3"
letter: "d"
url: "/docs/linux/man/3-dbm_filter-null/"
description: "DBM_Filter::null – filter for DBM_Filter"
---

<p>DBM_Filter::null – filter for DBM_Filter</p> <h2>SYNOPSIS</h2>
<pre><code>    use SDBM_File; # or DB_File, GDBM_File, NDBM_File, or ODBM_File
    use DBM_Filter ;
    $db = tie %hash, ...
    $db-&gt;Filter_Push('null');</code></pre><h2>DESCRIPTION</h2>
<p>This filter ensures that all data written to the DBM file is null terminated. This is useful when you have a perl script that needs to interoperate with a DBM file that a C program also uses. A fairly common issue is for the C application to include the terminating null in a string when it writes to the DBM file. This filter will ensure that all data written to the DBM file can be read by the C application.</p> <h2>SEE ALSO</h2>
<p>DBM_Filter, perldbmfilter</p> <h2>AUTHOR</h2>
<p>Paul Marquess pmqs@cpan.org</p>
