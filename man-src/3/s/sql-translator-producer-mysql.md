---
title: "SQL::Translator::Producer::MySQL(3)"
name: "sql-translator-producer-mysql"
section: "3"
letter: "s"
url: "/docs/linux/man/3-sql-translator-producer-mysql/"
description: "SQL::Translator::Producer::MySQL – MySQL-specific producer for SQL::Translator"
---

<p>SQL::Translator::Producer::MySQL – MySQL-specific producer for SQL::Translator</p> <h2>SYNOPSIS</h2>
<p>Use via SQL::Translator:</p><pre><code>  use SQL::Translator;
  my $t = SQL::Translator-&gt;new( parser =&gt; '...', producer =&gt; 'MySQL', '...' );
  $t-&gt;translate;</code></pre><h2>DESCRIPTION</h2>
<p>This module will produce text output of the schema suitable for MySQL. There are still some issues to be worked out with syntax differences between MySQL versions 3 and 4 (&quot;SET foreign_key_checks,&quot; character sets for fields, etc.).</p> <h2>ARGUMENTS</h2>
<p>This producer takes a single optional producer_arg &quot;mysql_version&quot;, which provides the desired version for the target database. By default MySQL v3 is assumed, and statements pertaining to any features introduced in later versions (e.g. CREATE VIEW) are not produced.</p>
<p>Valid version specifiers for &quot;mysql_version&quot; are listed here</p> <h3>Table Types</h3>
<p>Normally the tables will be created without any explicit table type given and so will use the MySQL default.</p>
<p>Any tables involved in foreign key constraints automatically get a table type of InnoDB, unless this is overridden by setting the &quot;mysql_table_type&quot; extra attribute explicitly on the table.</p> <h3>Extra attributes.</h3>
<p>The producer recognises the following extra attributes on the Schema objects.</p>
<dl> 
<dt><b>field.list</b></dt> 
<dd>Set the list of allowed values for Enum fields.</dd> 
<dt><b>field.binary</b>, <b>field.unsigned</b>, <b>field.zerofill</b></dt> 
<dd>Set the MySQL field options of the same name.</dd> 
<dt><b>field.renamed_from</b>, <b>table.renamed_from</b></dt> 
<dd>Use when producing diffs to indicate that the current table/field has been renamed from the old name as given in the attribute value.</dd> 
<dt><b>table.mysql_table_type</b></dt> 
<dd>Set the type of the table e.g. 'InnoDB', 'MyISAM'. This will be automatically set for tables involved in foreign key constraints if it is not already set explicitly. See &quot;Table Types&quot;. <p>Please note that the &quot;ENGINE&quot; option is the preferred method of specifying the MySQL storage engine to use, but this method still works for backwards compatibility.</p> </dd> 
<dt><b>table.mysql_charset</b>, <b>table.mysql_collate</b></dt> 
<dd>Set the tables default character set and collation order.</dd> 
<dt><b>field.mysql_charset</b>, <b>field.mysql_collate</b></dt> 
<dd>Set the fields character set and collation order.</dd>
</dl> <h2>SEE ALSO</h2>
<p>SQL::Translator, http://www.mysql.com/.</p> <h2>AUTHORS</h2>
<p>darren chamberlain &lt;darren@cpan.org&gt;, Ken Youens-Clark &lt;kclark@cpan.org&gt;.</p>
