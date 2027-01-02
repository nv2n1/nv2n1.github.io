---
title: "AnyData::Format::CSV(3)"
name: "anydata-format-csv"
section: "3"
letter: "a"
url: "/docs/linux/man/3-anydata-format-csv/"
description: "AnyData::Format::CSV – This is a plug-in format parser for the AnyData and DBD::AnyData modules."
---

<pre> AnyData::Format::CSV - tiedhash &amp; DBI/SQL access to CSV data
</pre> <h2>SYNOPSIS</h2>
<pre><code> use AnyData;
 my $table = adTable( 'CSV', $filename,'r',$flags );
 while (my $row = each %$table) {
    print $row-&gt;{name},"\n" if $row-&gt;{country} =~ /us|mx|ca/;
 }
 # ... other tied hash operations
 OR
 use DBI
 my $dbh = DBI-&gt;connect('dbi:AnyData:');
 $dbh-&gt;func('table1','CSV', $filename,$flags,'ad_catalog');
 my $hits = $dbh-&gt;selectall_arrayref( qq{
     SELECT name FROM table1 WHERE country = 'us'
 });
 # ... other DBI/SQL operations</code></pre><h2>DESCRIPTION</h2>
<p>This is a plug-in format parser for the AnyData and DBD::AnyData modules. It will read column names from the first row of the file, or accept names passed by the user. In addition to column names, the user may set other options as follows:</p>

<pre>  col_names   : a comma separated list of column names
  eol         : the end of record mark, \n by default
  quote_char  : the character used to quote fields &quot; by default
  escape_char : the character used to escape the quote char, &quot; by default
</pre>
<p>If you are using this with DBD::AnyData, put ad_ in front of the flags, e.g. ad_eol.</p>
<p>Please refer to the documentation for AnyData.pm and DBD::AnyData.pm for further details.</p> <h2>AUTHOR &amp; COPYRIGHT</h2>
<p>copyright 2000, Jeff Zucker &lt;jeff@vpservices.com&gt; all rights reserved</p>
