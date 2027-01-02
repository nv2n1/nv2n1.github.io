---
title: "AnyData::Format::Ini(3)"
name: "anydata-format-ini"
section: "3"
letter: "a"
url: "/docs/linux/man/3-anydata-format-ini/"
description: "AnyData::Format::Ini – This is a parser for simple name=value style Ini files."
---

<pre> AnyData::Format::Ini - tiedhash &amp; DBI/SQL access to ini files
</pre> <h2>SYNOPSIS</h2>
<pre><code> use AnyData;
 my $table = adHash( 'Ini', $filename,'r',$flags );
 while (my $row = each %$table) {
     print $row-&gt;{name},"\n" if $row-&gt;{country} =~ /us|mx|ca/;
 }
 # ... other tied hash operations
 OR
 use DBI
 my $dbh = DBI-&gt;connect('dbi:AnyData:');
 $dbh-&gt;func('table1','Init', $filename,$flags,'ad_catalog');
 my $hits = $dbh-&gt;selectall_arrayref( qq{
     SELECT name FROM table1 WHERE country = 'us'
 });
 # ... other DBI/SQL operations</code></pre><h2>DESCRIPTION</h2>
<p>This is a parser for simple name=value style Ini files. Soon it will also handle files with sections.</p>
<p>Please refer to the documentation for AnyData.pm and DBD::AnyData.pm for further details.</p> <h2>AUTHOR &amp; COPYRIGHT</h2>
<p>copyright 2000, Jeff Zucker &lt;jeff@vpservices.com&gt; all rights reserved</p>
