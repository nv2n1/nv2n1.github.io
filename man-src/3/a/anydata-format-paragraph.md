---
title: "AnyData::Format::Paragraph(3)"
name: "anydata-format-paragraph"
section: "3"
letter: "a"
url: "/docs/linux/man/3-anydata-format-paragraph/"
description: "AnyData::Format::Paragraph – tiedhash & DBI/SQL access to vertical files"
---

<p>AnyData::Format::Paragraph – tiedhash &amp; DBI/SQL access to vertical files</p> <h2>SYNOPSIS</h2>
<pre><code> use AnyData;
 my $table = adHash( 'Paragraph', $filename,'r',$flags );
 while (my $row = each %$table) {
    print $row-&gt;{name},"\n" if $row-&gt;{country} =~ /us|mx|ca/;
 }
 # ... other tied hash operations
 OR
 use DBI
 my $dbh = DBI-&gt;connect('dbi:AnyData:');
 $dbh-&gt;func('table1','Paragraph', $filename,$flags,'ad_catalog');
 my $hits = $dbh-&gt;selectall_arrayref( qq{
     SELECT name FROM table1 WHERE country = 'us'
 });
 # ... other DBI/SQL operations</code></pre><h2>DESCRIPTION</h2>
<p>This is a plug-in format parser for the AnyData and DBD::AnyData modules.</p>
<p>It handles &quot;vertical&quot; files in which the record name occurs on a line by itself followed by records on lines by themselves, e.g.</p>

<pre> Photoslop
 /My Photos/
 .jpg, .gif, .psd
 Nutscrape
 /htdocs/
 .html, .htm
</pre>
<p>Please refer to the documentation for AnyData.pm and DBD::AnyData.pm for further details.</p> <h2>AUTHOR &amp; COPYRIGHT</h2>
<p>copyright 2000, Jeff Zucker &lt;jeff@vpservices.com&gt; all rights reserved</p>
