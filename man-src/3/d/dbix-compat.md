---
title: "DBIx::Compat(3)"
name: "dbix-compat"
section: "3"
letter: "d"
url: "/docs/linux/man/3-dbix-compat/"
description: "DBIx::Compat – Perl extension for Compatibility Infos about DBD Drivers"
---

<p>DBIx::Compat – Perl extension for Compatibility Infos about DBD Drivers</p> <h2>SYNOPSIS</h2>
<pre><code>  use DBIx::Compat;
  my $HaveTypes  = DBIx::Compat::GetItem ($drv, 'HaveTypes') ;</code></pre><h2>DESCRIPTION</h2>
<p>DBIx::Compat contains a hash which gives information about DBD drivers, to allow to write driver independent programs.</p>
<p>Currently there are the following attributes defined:</p> <h3><b>ListFields</b></h3>
<p>A function which will return information about all fields of an table. Needs an database handle and a tablename as argument. Must at least return the fieldnames and the fieldtypes.</p>

<pre> Example:
  
  $ListFields = $DBIx::Compat::Compat{$Driver}{ListFields} ;
  $sth = &amp;{$ListFields}($DBHandle, $Table) or die &quot;Cannot list fields&quot; ;
    
  @{ $sth -&gt; {NAME} } ; # array of fieldnames
  @{ $sth -&gt; {TYPE} } ; # array of filedtypes
  $sth -&gt; finish ;
</pre> <h3><b>ListTables</b></h3>
<p>A function which will return an array of all tables of the datasource. Defaults to $dbh -&gt; &quot;tables&quot;.</p> <h3><b>NumericTypes</b></h3>
<p>Hash which contains one entry for all datatypes that are numeric.</p> <h3><b>SupportJoin</b></h3>
<p>Set to true if the DBMS supports joins (select with multiple tables)</p> <h3><b>SupportSQLJoin</b></h3>
<p>Set to 1 if the DBMS supports INNER/LEFT/RIGHT JOIN Syntax in SQL select. Set to 2 if DBMS needs a *= b syntax for inner join (MS-SQL, Sybase). Set to 3 if DBMS needs a = b (+) syntax for inner join (Oracle syntax).</p> <h3><b>SQLJoinOnly2Tabs</b></h3>
<p>Set to true if DBMS can only support two tables in inner joins.</p> <h3><b>HaveTypes</b></h3>
<p>Set to true if DBMS supports datatypes (most DBMS will do)</p> <h3><b>NeedNullInCreate</b></h3>
<p>Set to 'NULL' if DBMS requires the NULL keyword when creating tables where fields should contains nulls.</p> <h3><b>EmptyIsNull</b></h3>
<p>Set to true if an empty string ('') and NULL is the same for the DBMS.</p> <h3><b>LimitOffset</b></h3>
<p>An function which will be used to create a SQL text for limiting the number of fetched rows and selecting the starting row in selects.</p> <h2><b>Keys that aren't needed anymore</b></h2> <h3><b>Placeholders</b></h3>
<p>Gives information if and how placeholders are supported:</p>
<dl> 
<dt><b>0</b> = Not supported</dt> 
 
<dt><b>1</b> = Supported, but not fully, unknown how much</dt> 
 
<dt><b>2</b> = Supported, but perl type must be the same as type in db</dt> 
 
<dt><b>3</b> = Supported, but can not give a string when a numeric type is in the db</dt> 
 
<dt><b>10</b> = Supported under all circumstances</dt> 

</dl> <h3><b>QuoteTypes</b></h3>
<p>Gives information which datatypes must be quoted when passed literal (not via a placeholder). Contains a hash with all type number which need to be quoted.</p>

<pre>  $DBIx::Compat::Compat{$Driver}{QuoteTypes}{$Type}
</pre>
<p>will be true when the type in $Type for the driver $Driver must be quoted.</p> <h2>Supported Drivers</h2>
<p>Currently there are entry for</p>
<dl> 
<dt><b>DBD::mSQL</b></dt> 
 
<dt><b>DBD::mysql</b></dt> 
 
<dt><b>DBD::Pg</b></dt> 
 
<dt><b>DBD::Solid</b></dt> 
 
<dt><b>DBD::ODBC</b></dt> 
 
<dt><b>DBD::CSV</b></dt> 
 
<dt><b>DBD::Oracle</b></dt> 
 
<dt><b>DBD::Sysbase</b></dt> 
 
<dt><b>DBD::Informix</b></dt> 

</dl>
<p>if you detect an error in the definition or add an definition for a new DBD driver, please mail it to the author.</p> <h2>AUTHOR</h2>
<p>G.Richter &lt;richter*dev.ecos.de&gt;</p> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/1-perl/">perl</a></b>(1), <b><a href="/docs/linux/man/3-dbi/">DBI</a></b>(3), <b>DBIx::Recordset</b>(3)</p>
