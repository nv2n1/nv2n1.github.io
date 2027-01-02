---
title: "Parse::Dia::SQL(3)"
name: "parse-dia-sql"
section: "3"
letter: "p"
url: "/docs/linux/man/3-parse-dia-sql/"
description: "Parse::Dia::SQL – Convert Dia class diagrams into SQL."
---

<p>Parse::Dia::SQL – Convert Dia class diagrams into SQL.</p> <h2>SYNOPSIS</h2>
<pre><code>    use Parse::Dia::SQL;
    my $dia = Parse::Dia::SQL-&gt;new(
      file =&gt; 't/data/TestERD.dia',
      db   =&gt; 'db2'
    );
    print $dia-&gt;get_sql();
    # or command-line version
    perl parsediasql --file t/data/TestERD.dia --db db2</code></pre><h2>DESCRIPTION</h2>
<p>Dia is a diagram creation program for Linux, Unix and Windows released under the <i>GNU General Public License</i>.</p>
<p>Parse::Dia::SQL converts Dia class diagrams into SQL.</p>
<p>Parse::Dia::SQL is the parser that interprets the .dia file(s) into an internal datastructure.</p>
<p>Parse::Dia::SQL::Output (or one of its sub classes) can take the datastructure and generate the SQL statements it represents.</p> <h2>MODELLING HOWTO</h2>
<p>See &lt;http://tedia2sql.tigris.org/usingtedia2sql.html&gt;</p> <h3>Modelling differences from tedia2sql</h3>
<ul> <li>Index options are supported. Text is taken from the <i>comments</i> field of the <i>operation</i>, i.e. the index. A database specific default value is used if the <i>comments</i> field is left blank. Consult the Output sub class' constructor.</li> <li>Type mapping is supported. A type mapping is a user-defined column name replacement. Unlike <i>tedia2sql</i> the type mapping is non-recursive. Consult &quot;t/data/typemap.dia&quot; for an example.</li> <li>Preliminary support for Dia's <i>database</i> shapes is added.</li> <li>Table comments are used as <i>table postfix options</i>. This means per-table options (e.g. partitioning options) are supported on a per-database level.</li> <li><i>backticks</i> notation is supported for MySQL-InnoDB.</li>
</ul> <h2>DIA VERSIONS</h2>
<p>Parse::Dia::SQL has been tested with Dia versions 0.93 - 0.97.</p>
<p>Parse::Dia::SQL uses the XML &quot;version&quot; tag information in the <i>.dia</i> input file to determine how each XML construct is formatted. Future versions of Dia may change the internal format, and XML &quot;version&quot; tag is used to detect such changes.</p> <h2>DATABASE SUPPORT</h2>
<p>The following databases are supported:</p>
<dl> 
<dt>DB2</dt> 
 
<dt>Informix</dt> 
 
<dt>Ingres</dt> 
 
<dt>Oracle</dt> 
 
<dt>Postgres</dt> 
 
<dt>Sas</dt> 
 
<dt>SQLite3</dt> 
 
<dt>SQLite3fk (with foreign key support)</dt> 
 
<dt>Sybase</dt> 
 
<dt>MySQL InnoDB</dt> 
 
<dt>MySQL MyISAM</dt> 

</dl>
<p>Adding support for additional databases means to create a subclass of Parse::Dia::SQL::Output.</p>
<p>Patches are welcome.</p> <h2>AUTHOR</h2>
<p>Parse::Dia::SQL is based on <i>tedia2sql</i> by Tim Ellis and others. See the <i>AUTHORS</i> file for details.</p>
<p>Modified by Andreas Faafeng, &quot;&lt;aff at cpan.org&gt;&quot; for release on CPAN.</p> <h2>BUGS</h2>
<p>Please report any bugs or feature requests to &quot;bug-parse-dia-sql at rt.cpan.org&quot;, or through the web interface at &lt;http://rt.cpan.org/NoAuth/ReportBug.html?Queue=Parse-Dia-SQL&gt;. I will be notified, and then you'll automatically be notified of progress on your bug as I make changes.</p> <h2>SUPPORT</h2>
<p>You can find documentation for this module with the perldoc command.</p>

<pre>    perldoc Parse::Dia::SQL
</pre>
<p>You can also look for information at:</p>
<ul> <li>Project home <p>Documentation and public source code repository:</p> <p>&lt;http://tedia2sql.tigris.org/&gt;</p> </li> <li>RT: CPAN's request tracker <p>&lt;http://rt.cpan.org/NoAuth/Bugs.html?Dist=Parse-Dia-SQL&gt;</p> </li> <li>AnnoCPAN: Annotated CPAN documentation <p>&lt;http://annocpan.org/dist/Parse-Dia-SQL&gt;</p> </li> <li>CPAN Ratings <p>&lt;http://cpanratings.perl.org/d/Parse-Dia-SQL&gt;</p> </li> <li>Search CPAN <p>&lt;http://search.cpan.org/dist/Parse-Dia-SQL&gt;</p> </li>
</ul> <h2>SEE ALSO</h2>
<ul> <li>&lt;http://tedia2sql.tigris.org/&gt;</li> <li>&lt;http://live.gnome.org/Dia&gt;</li>
</ul> <h2>ACKNOWLEDGEMENTS</h2>
<p>See the AUTHORS file.</p> <h2>LICENSE</h2>
<p>This program is released under the GNU General Public License.</p> <h2>TERMINOLOGY</h2>
<p>By <i>database</i> we mean relational database management system (RDBMS).</p> <h2>METHODS</h2>
<dl> 
<dt><b>new()</b></dt> 
<dd>The constructor. Mandatory arguments:  <pre>  file  - The .dia file to parse
  db    - The target database type
    </pre> <p>Dies if target database is unknown or unsupported.</p> </dd> 
<dt><b>get_sql()</b></dt> 
<dd>Return sql for given db. Calls underlying methods that performs parsing and sql generation.</dd>
</dl>
