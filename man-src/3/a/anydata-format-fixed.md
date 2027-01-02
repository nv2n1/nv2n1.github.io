---
title: "AnyData::Format::Fixed(3)"
name: "anydata-format-fixed"
section: "3"
letter: "a"
url: "/docs/linux/man/3-anydata-format-fixed/"
description: "AnyData::Format::Fixed – This is a parser for fixed length record files."
---

<pre> AnyData::Format::Fixed - tiedhash &amp; DBI/SQL access to Fixed length data
</pre> <h2>SYNOPSIS</h2>
<pre><code> use AnyData;
 my $table = adHash( 'Fixed', $filename,'r',{pattern=&gt;'A20 A2'} );
 while (my $row = each %$table) {
     print $row-&gt;{name},"\n" if $row-&gt;{country} =~ /us|mx|ca/;
 }
 # ... other tied hash operations
 OR
 use DBI
 my $dbh = DBI-&gt;connect('dbi:AnyData:');
 $dbh-&gt;func('table1','Fixed', $filename, {pattern=&gt;'A20 A2'},'ad_catalog');
 my $hits = $dbh-&gt;selectall_arrayref( qq{
     SELECT name FROM table1 WHERE country = 'us'
 });
 # ... other DBI/SQL operations</code></pre><h2>DESCRIPTION</h2>
<p>This is a parser for fixed length record files. You must specify an unpack pattern listing the widths of the fields e.g. {pattern=&gt;'A3 A7 A20'}. You can either supply the column names or let the module get them for you from the first line of the file. In either case, they should be a comma separated string.</p>
<p>Refer to &lt;http://perldoc.perl.org/functions/pack.html&gt; for the formatting of the pattern.</p>
<p>Please refer to the documentation for AnyData.pm and DBD::AnyData.pm for further details.</p> <h2>AUTHOR &amp; COPYRIGHT</h2>
<p>copyright 2000, Jeff Zucker &lt;jeff@vpservices.com&gt; all rights reserved</p>
