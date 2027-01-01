---
title: "dbf_dump(1)"
name: "dbf_dump"
section: "1"
letter: "d"
url: "/docs/linux/man/1-dbf_dump/"
description: "dbf_dump – Dump the record of the dbf file"
---

<p>dbf_dump – Dump the record of the dbf file</p> <h2>FORMAT</h2>
<pre>        dbf_dump [options] files
</pre>
<p>where options are</p>

<pre>        --rs            output record separator (default newline)
        --fs            output field separator (default colon)
        --fields        comma separated list of fields to print (default all)
        --undef         string to print for NULL values (default empty)
        --memofile      specifies unstandard name of attached memo file
        --memosep       separator for dBase III dbt's (default \x1a\x1a)
        --nomemo        do not try to read the memo (dbt/fpt) file
        --info          print info about the file and fields
                with additional --SQL parameter, outputs the SQL create table
        --version       print version of the XBase library
        --table         output in nice table format (only available when
                Data::ShowTable is installed, overrides rs and fs)
</pre> <h2>SYNOPSIS</h2>
<pre><code>        dbf_dump -fields id,msg table.dbf
        dbf_dump -fs=' : ' table
        dbf_dump --nomemo file.dbf
        ssh user@host 'cat file.dbf.gz' | gunzip - | dbf_dump -</code></pre><h2>DESCRIPTION</h2>
<p>Dbf_dump prints to standard output the content of dbf files listed. By default, it prints all fields, separated by colons, one record on a line. The output record and column separators can be changed by switches on the command line. You can also ask only for some fields to be printed.</p>
<p>The content of associated memo files (dbf, fpt) is printed for memo fields, unless you use the &quot;--nomemo&quot; option.</p>
<p>You can specify reading the standard input by putting dash (-) instead of file name.</p> <h2>AVAILABLE FROM</h2>
<p>http://www.adelton.com/perl/DBD-XBase/</p> <h2>AUTHOR</h2>
<p>(c) 1998--2011 Jan Pazdziora.</p> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/1-perl/">perl</a></b>(1); <b>XBase</b>(3pm); <b>index_dump</b>(1p)</p>
