---
title: "SQL::Statement(3)"
name: "sql-statement"
section: "3"
letter: "s"
url: "/docs/linux/man/3-sql-statement/"
description: "SQL::Statement – SQL parsing and processing engine"
---

<p>SQL::Statement – SQL parsing and processing engine</p> <h2>SYNOPSIS</h2>
<pre><code>  # ... depends on what you want to do, see below</code></pre><h2>DESCRIPTION</h2>
<p>The SQL::Statement module implements a pure Perl SQL parsing and execution engine. While it by no means implements full ANSI standard, it does support many features including column and table aliases, built-in and user-defined functions, implicit and explicit joins, complex nested search conditions, and other features.</p>
<p>SQL::Statement is a small embeddable Database Management System (DBMS). This means that it provides all of the services of a simple DBMS except that instead of a persistent storage mechanism, it has two things: 1) an in-memory storage mechanism that allows you to prepare, execute, and fetch from SQL statements using temporary tables and 2) a set of software sockets where any author can plug in any storage mechanism.</p>
<p>There are three main uses for SQL::Statement. One or another (hopefully not all) may be irrelevant for your needs: 1) to access and manipulate data in CSV, XML, and other formats 2) to build your own DBD for a new data source 3) to parse and examine the structure of SQL statements.</p> <h2>INSTALLATION</h2>
<p>There are no prerequisites for using this as a standalone parser. If you want to access persistent stored data, you either need to write a subclass or use one of the DBI DBD drivers. You can install this module using CPAN.pm, CPANPLUS.pm, PPM, apt-get, or other packaging tools or you can download the tar.gz file from CPAN and use the standard perl mantra:</p>

<pre>  perl Makefile.PL
  make
  make test
  make install
</pre>
<p>It works fine on all platforms it has been tested on. On Windows, you can use ppm or with the mantra use nmake, dmake, or make depending on which is available.</p> <h2>USAGE</h2> <h3>How can I use SQL::Statement to access and modify data?</h3>
<p>SQL::Statement provides the SQL engine for a number of existing DBI drivers including DBD::CSV, DBD::DBM, DBD::AnyData, DBD::Excel, DBD::Amazon, and others.</p>
<p>These modules provide access to Comma Separated Values, Fixed Length, XML, HTML and many other kinds of text files, to Excel Spreadsheets, to BerkeleyDB and other DBM formats, and to non-traditional data sources like on-the-fly Amazon searches.</p>
<p>If you are interested in accessing and manipulating persistent data, you may not really want to use SQL::Statement directly, but use DBI along with one of the DBDs mentioned above instead. You will be using SQL::Statement, but under the hood of the DBD. See &lt;http://dbi.perl.org&gt; for help with DBI and see SQL::Statement::Syntax for a description of the SQL syntax that SQL::Statement provides for these modules and see the documentation for whichever DBD you are using for additional details.</p> <h3>How can I use it to parse and examine the structure of SQL statements?</h3>
<p>SQL::Statement can be used stand-alone (without a subclass and without DBI) to parse and examine the structure of SQL statements. See SQL::Statement::Structure for details.</p> <h3>How can I use it to embed a SQL engine in a DBD or other module?</h3>
<p>SQL::Statement is designed to be easily embedded in other modules and is especially suited for developing new DBI drivers (DBDs). See SQL::Statement::Embed.</p> <h3>What SQL Syntax is supported?</h3>
<p>SQL::Statement supports a small but powerful subset of SQL commands. See SQL::Statement::Syntax.</p> <h3>How can I extend the supported SQL syntax?</h3>
<p>You can modify and extend the SQL syntax either by issuing SQL commands or by subclassing SQL::Statement. See SQL::Statement::Syntax.</p> <h2>How can I participate in ongoing development?</h2>
<p>SQL::Statement is a large module with many potential future directions. You are invited to help plan, code, test, document, or kibbitz about these directions. If you want to join the development team, or just hear more about the development, write Jeff (&lt;jzuckerATcpan.org&gt;) or Jens (&lt;rehsackATcpan.org&gt;) a note.</p> <h2>METHODS</h2>
<p>The following methods can or must be overridden by derived classes.</p> <h3>capability</h3>
<pre>  $has_capability = $h-&gt;capability('capability_name');
</pre>
<p>Returns a true value if the specified capability is available.</p>
<p>Currently no capabilities are defined and this is a placeholder for future use. It is envisioned it will be used like &quot;SQL::Eval::Table::capability&quot;.</p> <h3>open_table</h3>
<p>The &quot;open_table&quot; method must be overridden by derived classes to provide the capability of opening data tables. This is a necessity.</p>
<p>Arguments given to open_table call:</p>
<dl> 
<dt>$data</dt> 
<dd>The database memo parameter. See &quot;execute&quot;.</dd> 
<dt>$table</dt> 
<dd>The name of the table to open as parsed from SQL statement.</dd> 
<dt>$createMode</dt> 
<dd>A flag indicating the mode (&quot;CREATE TABLE ...&quot;) the table should be opened with. Set to a true value in create mode.</dd> 
<dt>$lockMode</dt> 
<dd>A flag indicating whether the table should be opened for writing (any other than &quot;SELECT ...&quot;). Set to a true value if the table is to be opened for write access.</dd>
</dl>
<p>The following methods are required to use SQL::Statement in a DBD (for example).</p> <h3>new</h3>
<p>Instantiates a new SQL::Statement object.</p>
<p>Arguments:</p>
<dl> 
<dt>$sql</dt> 
<dd>The SQL statement for later actions.</dd> 
<dt>$parser</dt> 
<dd>An instance of a SQL::Parser object or flags for it's instantiation. If omitted, default flags are used.</dd>
</dl>
<p>When the basic initialization is completed, &quot;$self-&gt;prepare($sql, $parser)&quot; is invoked.</p> <h3>prepare</h3>
<p>Prepares SQL::Statement to execute a SQL statement.</p>
<p>Arguments:</p>
<dl> 
<dt>$sql</dt> 
<dd>The SQL statement to parse and prepare.</dd> 
<dt>$parser</dt> 
<dd>Instance of a SQL::Parser object to parse the provided SQL statement.</dd>
</dl> <h3>execute</h3>
<p>Executes a prepared statement.</p>
<p>Arguments:</p>
<dl> 
<dt>$data</dt> 
<dd>Memo field passed through to calls of the instantiated $table objects or &quot;open_table&quot; calls. In &quot;CREATE&quot; with subquery, &quot;$data-&gt;{Database}&quot; must be a DBI database handle object.</dd> 
<dt>$params</dt> 
<dd>Bound params via DBI ...</dd>
</dl> <h3>errstr</h3>
<p>Gives the error string of the last error, if any.</p> <h3>fetch_row</h3>
<p>Fetches the next row from the result data set (implies removing the fetched row from the result data set).</p> <h3>fetch_rows</h3>
<p>Fetches all (remaining) rows from the result data set.</p> <h2>SUPPORT</h2>
<p>You can find documentation for this module with the perldoc command.</p>

<pre>    perldoc SQL::Statement
</pre>
<p>You can also look for information at:</p>
<ul> <li>RT: CPAN's request tracker <p>&lt;http://rt.cpan.org/NoAuth/Bugs.html?Dist=SQL-Statement&gt;</p> </li> <li>AnnoCPAN: Annotated CPAN documentation <p>&lt;http://annocpan.org/dist/SQL-Statement&gt;</p> </li> <li>CPAN Ratings <p>&lt;http://cpanratings.perl.org/s/SQL-Statement&gt;</p> </li> <li>CPAN Search <p>&lt;http://search.cpan.org/dist/SQL-Statement/&gt;</p> </li>
</ul> <h3>Where can I go for help?</h3>
<p>For questions about installation or usage, please ask on the dbi-users@perl.org mailing list (see http://dbi.perl.org) or post a question on PerlMonks (&lt;http://www.perlmonks.org/&gt;, where Jeff is known as jZed). Jens does not visit PerlMonks on a regular basis.</p>
<p>If you have a bug report, a patch or a suggestion, please open a new report ticket at CPAN (but please check previous reports first in case your issue has already been addressed). You can mail any of the module maintainers, but you are more assured of an answer by posting to the dbi-users list or reporting the issue in RT.</p>
<p>Report tickets should contain a detailed description of the bug or enhancement request and at least an easily verifiable way of reproducing the issue or fix. Patches are always welcome, too.</p> <h3>Where can I go for help with a concrete version?</h3>
<p>Bugs and feature requests are accepted against the latest version only. To get patches for earlier versions, you need to get an agreement with a developer of your choice - who may or not report the issue and a suggested fix upstream (depends on the license you have chosen).</p> <h3>Business support and maintenance</h3>
<p>For business support you can contact Jens via his CPAN email address rehsackATcpan.org. Please keep in mind that business support is neither available for free nor are you eligible to receive any support based on the license distributed with this package.</p> <h2>ACKNOWLEDGEMENTS</h2>
<p>Jochen Wiedmann created the original module as an XS (C) extension in 1998. Jeff Zucker took over the maintenance in 2001 and rewrote all of the C portions in Perl and began extending the SQL support. More recently Ilya Sterin provided help with SQL::Parser, Tim Bunce provided both general and specific support, Dan Wright and Dean Arnold have contributed extensively to the code, and dozens of people from around the world have submitted patches, bug reports, and suggestions.</p>
<p>In 2008 Jens Rehsack took over the maintenance of the extended module from Jeff. Together with H.Merijn Brand (who has taken DBD::CSV), Detlef Wartke and Volker Schubbert (especially between 1.16 developer versions until 1.22) and all submitters of bug reports via RT a lot of issues have been fixed.</p>
<p>Thanks to all!</p>
<p>If you're interested in helping develop SQL::Statement or want to use it with your own modules, feel free to contact Jeff or Jens.</p> <h2>BUGS AND LIMITATIONS</h2>
<ul> <li>Currently we treat NULL and '' as the same in AnyData/CSV mode - eventually fix.</li> <li>No nested C-style comments allowed as SQL99 says.</li> <li>There are some issues regarding combining outer joins with where clauses.</li> <li>Aggregate functions cannot be used in where clause.</li> <li>Some SQL commands/features are not supported (most of them cannot by design), as &quot;LOCK TABLE&quot;, using indices, sub-selects etc. <p>Currently the statement for missing features is: I plan to create a SQL::Statement v2.00 based on a pure Backus-Naur-Form parser and a fully object oriented command pattern based engine implementation. When the time is available, I will do it. Until then bugs will be fixed or other Perl modules under my maintainership will receive my time. Features which can be added without deep design changes might be applied earlier - especially when their addition allows studying effective ways to implement the feature in upcoming 2.00.</p> </li> <li>Some people report that SQL::Statement is slower since the XS parts were implemented in pure Perl. This might be true, but on the other hand a large number of features have been added including support for ANSI SQL 99. <p>For SQL::Statement 1.xx it's not planned to add new XS parts.</p> </li> <li>Wildcards are expanded to lower cased identifiers. This might confuse some people, but it was easier to implement. <p>The warning in DBI to never trust the case of returned column names should be read more often. If you need to rely on identifiers, always use &quot;sth-&gt;{NAME_lc}&quot; or &quot;sth-&gt;{NAME_uc}&quot; - never rely on &quot;sth-&gt;{NAME}&quot;:</p>  <pre>  $dbh-&gt;{FetchHashKeyName} = 'NAME_lc';
  $sth = $dbh-&gt;prepare(&quot;SELECT FOO, BAR, ID, NAME, BAZ FROM TABLE&quot;);
  $sth-&gt;execute;
  $hash_ref = $sth-&gt;fetchall_hashref('id');
  print &quot;Name for id 42 is $hash_ref-&gt;{42}-&gt;{name}\n&quot;;
    </pre> <p>See &quot;FetchHashKeyName&quot; in DBI for more information.</p> </li> <li>Unable to use the same table twice with different aliases. <b>Workaround</b>: Temporary tables: &quot;CREATE TEMP TABLE t_foo AS SELECT * FROM foo&quot;. Than both tables can be used independently.</li>
</ul>
<p>Patches to fix bugs/limitations (or a grant to do it) would be very welcome. Please note, that any patches <b>must</b> successfully pass all the &quot;SQL::Statement&quot;, DBD::File and DBD::CSV tests and must be a general improvement.</p> <h2>AUTHOR AND COPYRIGHT</h2>
<p>Jochen Wiedmann created the original module as an XS (C) extension in 1998. Jeff Zucker took over the maintenance in 2001 and rewrote all of the C portions in perl and began extending the SQL support. Since 2008, Jens Rehsack is the maintainer.</p>
<p>Copyright (c) 2001,2005 by Jeff Zucker: jzuckerATcpan.org Copyright (c) 2007-2020 by Jens Rehsack: rehsackATcpan.org</p>
<p>Portions Copyright (C) 1998 by Jochen Wiedmann: jwiedATcpan.org</p>
<p>All rights reserved.</p> <h2>LICENSE</h2>
<p>You may distribute this module under the terms of either the GNU General Public License or the Artistic License, as specified in the Perl README file.</p>
