---
title: "AnyData::Format::HTMLtable(3)"
name: "anydata-format-htmltable"
section: "3"
letter: "a"
url: "/docs/linux/man/3-anydata-format-htmltable/"
description: "HTMLtable – tied hash and DBI/SQL access to HTML tables"
---

<p>HTMLtable – tied hash and DBI/SQL access to HTML tables</p> <h2>SYNOPSIS</h2>
<pre><code> use AnyData;
 my $table = adHash( 'HTMLtable', $filename );
 while (my $row = each %$table) {
    print $row-&gt;{name},"\n" if $row-&gt;{country} =~ /us|mx|ca/;
 }
 # ... other tied hash operations
 OR
 use DBI
 my $dbh = DBI-&gt;connect('dbi:AnyData:');
 $dbh-&gt;func('table1','HTMLtable', $filename,'ad_catalog');
 my $hits = $dbh-&gt;selectall_arrayref( qq{
     SELECT name FROM table1 WHERE country = 'us'
 });
 # ... other DBI/SQL operations</code></pre><h2>DESCRIPTION</h2>
<p>This module allows one to treat the data contained in an HTML table as a tied hash (using AnyData.pm) or as a DBI/SQL accessible database (using DBD::AnyData.pm). Both the tiedhash and DBI interfaces allow one to read, modify, and create HTML tables from perl data or from local or remote files.</p>
<p>The module requires that CGI, HTML::Parser and HTML::TableExtract are installed.</p>
<p>When reading the HTML table, this module is essentially just a pass through to Matt Sisk's excellent HTML::TableExtract module.</p>
<p>If no flags are specified in the <b>adTie()</b> or <b>ad_catalog()</b> calls, then TableExtract is called with depth=0 and count=0, in other words it finds the first row of the first table and treats that as the column names for the entire table. If a flag for 'cols' (column names) is specified in the <b>adTie()</b> or <b>ad_catalog()</b> calls, that list of column names is passed to TableExtract as a headers parameter. If the user specifies flags for headers, depth, or count, those are passed directly to TableExtract.</p>
<p>When exporting to an HTMLtable, you may pass flags to specify properties <br/> of the whole table (table_flags), the top row containing the column names <br/> (top_row_flags), and the data rows (data_row_flags). These flags follow <br/> the syntax of CGI.pm table constructors, e.g.:</p>

<pre> print adExport( $table, 'HTMLtable', {
     table_flags    =&gt; {Border=&gt;3,bgColor=&gt;'blue'};
     top_row_flags  =&gt; {bgColor=&gt;'red'};
     data_row_flags =&gt; {valign='top'};
 });
 The table_flags will default to {Border=&gt;1,bgColor=&gt;'white'} if none
 are specified.
 The top_row_flags will default to {bgColor=&gt;'#c0c0c0'} if none are 
 specified;
 The data_row_flags will be empty if none are specified.
 In other words, if no flags are specified the table will print out with
 a border of 1, the column headings in gray, and the data rows in white.
 CAUTION: This module will *not* preserve anything in the html file except
 the selected table so if your file contains more than the selected table,
 you will want to use adTie() or $dbh-&gt;func(...,'ad_import') to read the 
table and then adExport() or $dbh-&gt;func(...,'ad_export') to write
 the table to a different file.  When using the HTMLtable format, this is the
 only way to preserve changes to the data, the adTie() command will *not*
 write to a file.
</pre> <h2>AUTHOR &amp; COPYRIGHT</h2>
<p>copyright 2000, Jeff Zucker &lt;jeff@vpservices.com&gt; all rights reserved</p>
