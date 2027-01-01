---
title: "index_dump(1)"
name: "index_dump"
section: "1"
letter: "i"
url: "/docs/linux/man/1-index_dump/"
description: "index_dump – Show the content of the index file"
---

<p>index_dump – Show the content of the index file</p> <h2>FORMAT</h2>
<pre>        index_dump [options] file [ tag ]
</pre>
<p>where options are</p>

<pre>        --debug         set debug level
        --type          specifies the num/date/char type of the index
        --start         defines the value to start dump from
        --n             prints also the total number of records
                        in the file
</pre> <h2>SYNOPSIS</h2>
<pre><code>        index_dump rooms.cdx FACILITY
        index_dump --debug=14 --start=Dub rooms.cdx ROOMNAME</code></pre><h2>DESCRIPTION</h2>
<p>Index_dump prints to standard output the content of the index file. The type of the index is one of those supported by the XBase::Index Perl module (cdx, idx, ntx, ndx, mdx).</p>
<p>The output contains the index key and the value, which is the record number in the correcponding dbf file.</p>
<p>For mulitag index files (like cdx), you need to specify the tag name to get the actual data.</p> <h2>AVAILABLE FROM</h2>
<p>http://www.adelton.com/perl/DBD-XBase/</p> <h2>AUTHOR</h2>
<p>(c) 1999--2013 Jan Pazdziora.</p> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/1-perl/">perl</a></b>(1); <b>XBase::Index</b>(3pm); <b>dbf_dump</b>(1p)</p>
